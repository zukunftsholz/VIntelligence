#!/usr/bin/env bash
set -euo pipefail

# Ensure Git Bash precedes Windows System32 (WSL stub) on Windows hosts
if [ -d "/c/Program Files/Git/bin" ]; then
  export PATH="/c/Program Files/Git/bin:/c/Program Files/Git/usr/bin:$PATH"
fi

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
SCHEMA_PATH="$REPO_ROOT/tools/receipt.schema.json"
QUARANTINE_BASE="/tmp/codex-quarantine"
mkdir -p "$QUARANTINE_BASE"

find_python() {
  for cand in python3 python; do
    if command -v "$cand" >/dev/null 2>&1 && "$cand" -c "import sys; assert sys.version_info >= (3,7)" >/dev/null 2>&1; then
      echo "$cand"
      return 0
    fi
  done
  return 1
}

PY_BIN="$(find_python || true)"

resolve_latest_tier() {
  local tier="${1:-sol}"
  if [ "$tier" != "sol" ] && [ "$tier" != "astra" ]; then
    echo "Invalid tier: $tier (expected sol|astra)" >&2
    return 1
  fi

  local debug_json=""
  debug_json="$(codex debug models 2>/dev/null || true)"

  if [ -n "$PY_BIN" ]; then
    TIER="$tier" DEBUG_JSON="$debug_json" "$PY_BIN" - << 'PYEOF'
import json, os, re, pathlib

tier = os.environ["TIER"]
debug_raw = os.environ.get("DEBUG_JSON", "").strip()
codex_home = pathlib.Path(os.environ.get("CODEX_HOME") or (pathlib.Path.home() / ".codex"))

def extract_models(payload):
    if isinstance(payload, dict):
        if isinstance(payload.get("models"), list):
            return payload["models"]
        if isinstance(payload.get("data"), list):
            return payload["data"]
    elif isinstance(payload, list):
        return payload
    return []

models = []
if debug_raw:
    for start_ch in ("{", "["):
        idx = debug_raw.find(start_ch)
        if idx != -1:
            try:
                models = extract_models(json.loads(debug_raw[idx:]))
                if models:
                    break
            except Exception:
                pass

cfg_path = codex_home / "config.toml"
is_magpie = False
catalog_candidates = []
if cfg_path.exists():
    cfg_txt = cfg_path.read_text(encoding="utf-8", errors="ignore")
    if re.search(r'^\s*model_provider\s*=\s*["\']magpie["\']', cfg_txt, re.M):
        is_magpie = True
    m_cat = re.search(r'^\s*model_catalog_json\s*=\s*["\']([^"\']+)["\']', cfg_txt, re.M)
    if m_cat:
        p = pathlib.Path(m_cat.group(1))
        if not p.is_absolute():
            p = codex_home / p
        catalog_candidates.append(p)

catalog_candidates.append(codex_home / "models_cache.json")

if not models:
    for cpath in catalog_candidates:
        if cpath.exists():
            try:
                models = extract_models(json.loads(cpath.read_text(encoding="utf-8", errors="ignore")))
                if models:
                    break
            except Exception:
                pass

slug_re = re.compile(rf'^([a-zA-Z0-9_-]+/)?gpt-([0-9]+(?:\.[0-9]+)*)-{re.escape(tier)}$')
candidates = []
for m in models:
    if not isinstance(m, dict):
        continue
    vis = m.get("visibility", "list")
    if vis != "list":
        continue
    slug = str(m.get("slug") or m.get("id") or "").strip()
    match = slug_re.match(slug)
    if not match:
        continue
    ver_str = match.group(2)
    ver_tuple = tuple(int(x) for x in ver_str.split("."))
    ver_cmp = ver_tuple + (0,) * max(0, 2 - len(ver_tuple))
    if ver_cmp >= (6, 2):
        candidates.append((ver_cmp, slug))

if candidates:
    candidates.sort(key=lambda x: (x[0], x[1]), reverse=True)
    print(candidates[0][1])
else:
    prefix = "auto/" if is_magpie else ""
    print(f"{prefix}gpt-6.2-{tier}")
PYEOF
    return 0
  fi

  local fallback_file="$HOME/.codex/models_cache.json"
  if [ -f "$HOME/.codex/magpie-models.json" ]; then
    fallback_file="$HOME/.codex/magpie-models.json"
  fi
  local best=""
  if [ -f "$fallback_file" ]; then
    best="$(grep -Eo '"slug"[[:space:]]*:[[:space:]]*"([a-zA-Z0-9_-]+/)?gpt-[0-9]+(\.[0-9]+)*-'"$tier"'"' "$fallback_file" \
      | sed -E 's/.*"([^"]+)"$/\1/' \
      | sort -V -r \
      | head -n 1 || true)"
  fi
  if [ -n "$best" ]; then
    echo "$best"
  else
    echo "gpt-6.2-$tier"
  fi
}

gen_run_id() {
  date -u +"%Y%m%dT%H%M%SZ_$$_$RANDOM"
}

run_codex_watched() {
  local qdir="$1"
  local timeout_sec="$2"
  shift 2

  local events_file="$qdir/events.jsonl"
  local stderr_file="$qdir/stderr.log"
  : > "$events_file"
  : > "$stderr_file"

  local stall_limit=60
  if [ "$timeout_sec" -lt 60 ]; then
    stall_limit="$timeout_sec"
  fi

  "$@" > "$events_file" 2> "$stderr_file" &
  local pid=$!
  echo "$pid" > "$qdir/worker.pid"

  local start_ts
  start_ts="$(date +%s)"
  local last_growth_ts="$start_ts"
  local last_size=0
  local term_reason="completed"

  while kill -0 "$pid" 2>/dev/null; do
    sleep 1
    local now_ts
    now_ts="$(date +%s)"
    local elapsed=$((now_ts - start_ts))

    if [ "$elapsed" -ge "$timeout_sec" ]; then
      term_reason="timeout"
      kill -TERM "$pid" 2>/dev/null || true
      sleep 1
      kill -KILL "$pid" 2>/dev/null || true
      break
    fi

    local cur_size=0
    if [ -f "$events_file" ]; then
      cur_size="$(wc -c < "$events_file" | tr -d ' ')"
    fi
    if [ "$cur_size" -gt "$last_size" ]; then
      last_size="$cur_size"
      last_growth_ts="$now_ts"
    elif [ $((now_ts - last_growth_ts)) -ge "$stall_limit" ]; then
      term_reason="stall"
      kill -TERM "$pid" 2>/dev/null || true
      sleep 1
      kill -KILL "$pid" 2>/dev/null || true
      break
    fi

    if [ -n "$PY_BIN" ] && [ "$cur_size" -gt 0 ]; then
      local health
      health="$(EVENTS_FILE="$events_file" "$PY_BIN" - << 'PYEOF' 2>/dev/null || echo "ok"
import json, os, collections

path = os.environ["EVENTS_FILE"]
guardian_rejects = 0
errors = collections.Counter()

try:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if not line.startswith("{"):
                continue
            try:
                ev = json.loads(line)
            except Exception:
                continue
            ev_type = str(ev.get("type") or "")
            raw_lower = line.lower()
            if ("auto_review" in raw_lower or "guardian" in raw_lower or "approval" in raw_lower) and (
                "reject" in raw_lower or "denied" in raw_lower or '"decision":"block"' in raw_lower
            ):
                guardian_rejects += 1
            if ev_type in ("error", "turn.failed", "item.failed") or ev.get("error"):
                msg = str(ev.get("message") or ev.get("error") or ev_type)[:120]
                errors[msg] += 1
except Exception:
    pass

if guardian_rejects >= 3:
    print("guardian_circuit_breaker")
elif errors and errors.most_common(1)[0][1] >= 3:
    print("repeated_error")
else:
    print("ok")
PYEOF
)"
      if [ "$health" = "guardian_circuit_breaker" ] || [ "$health" = "repeated_error" ]; then
        term_reason="$health"
        kill -TERM "$pid" 2>/dev/null || true
        sleep 1
        kill -KILL "$pid" 2>/dev/null || true
        break
      fi
    fi
  done

  set +e
  wait "$pid" 2>/dev/null
  local exit_code=$?
  set -e

  if [ "$term_reason" = "completed" ] && [ "$exit_code" -ne 0 ]; then
    term_reason="exit_${exit_code}"
  fi

  echo "$term_reason" > "$qdir/term_reason.txt"
}

extract_session_meta() {
  local qdir="$1"
  if [ -n "$PY_BIN" ] && [ -f "$qdir/events.jsonl" ]; then
    QDIR="$qdir" "$PY_BIN" - << 'PYEOF' 2>/dev/null || true
import json, os, pathlib

qdir = pathlib.Path(os.environ["QDIR"])
sid = ""
wt = ""
with open(qdir / "events.jsonl", "r", encoding="utf-8", errors="ignore") as f:
    for line in f:
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            ev = json.loads(line)
        except Exception:
            continue
        for k in ("thread_id", "session_id"):
            if ev.get(k) and not sid:
                sid = str(ev[k])
        if isinstance(ev.get("thread"), dict) and ev["thread"].get("id") and not sid:
            sid = str(ev["thread"]["id"])
        for k in ("worktree_path", "cwd"):
            val = ev.get(k)
            if isinstance(val, str) and "worktree" in val.lower() and os.path.isdir(val):
                wt = val

(qdir / "session_id.txt").write_text(sid, encoding="utf-8")
(qdir / "worktree_path.txt").write_text(wt, encoding="utf-8")
PYEOF
  fi
}

check_has_diff() {
  local target_dir="$1"
  if [ ! -d "$target_dir/.git" ] && ! git -C "$target_dir" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    echo "0"
    return
  fi
  local st
  st="$(git -C "$target_dir" status --porcelain 2>/dev/null || true)"
  if [ -n "$st" ]; then
    echo "1"
  else
    echo "0"
  fi
}

finalize_run() {
  local run_id="$1"
  local qdir="$2"
  local resolved_model="$3"
  local tier="$4"
  local effort="$5"
  local verify_cmd="$6"
  local auto_nudged="$7"

  extract_session_meta "$qdir"
  local session_id=""
  [ -f "$qdir/session_id.txt" ] && session_id="$(cat "$qdir/session_id.txt")"
  local worktree_path=""
  [ -f "$qdir/worktree_path.txt" ] && worktree_path="$(cat "$qdir/worktree_path.txt")"

  local target_dir="$REPO_ROOT"
  if [ -n "$worktree_path" ] && [ -d "$worktree_path" ]; then
    target_dir="$worktree_path"
  fi

  local term_reason="completed"
  [ -f "$qdir/term_reason.txt" ] && term_reason="$(cat "$qdir/term_reason.txt")"

  local verify_exit_code=-1
  local verify_tail=""
  if [ -n "$verify_cmd" ]; then
    set +e
    local vout
    vout="$(cd "$target_dir" && bash -lc "$verify_cmd" 2>&1)"
    verify_exit_code=$?
    set -e
    verify_tail="$(printf '%s\n' "$vout" | tail -n 30)"
  fi

  if [ -n "$PY_BIN" ]; then
    RUN_ID="$run_id" \
    QDIR="$qdir" \
    REPO_ROOT="$REPO_ROOT" \
    TARGET_DIR="$target_dir" \
    SESSION_ID="$session_id" \
    RESOLVED_MODEL="$resolved_model" \
    TIER="$tier" \
    EFFORT="$effort" \
    TERM_REASON="$term_reason" \
    AUTO_NUDGED="$auto_nudged" \
    VERIFY_CMD="$verify_cmd" \
    VERIFY_EXIT_CODE="$verify_exit_code" \
    VERIFY_TAIL="$verify_tail" \
    "$PY_BIN" - << 'PYEOF'
import json, os, pathlib, re, subprocess

run_id = os.environ["RUN_ID"]
qdir = pathlib.Path(os.environ["QDIR"])
repo_root = os.environ["REPO_ROOT"]
target_dir = os.environ["TARGET_DIR"]
session_id = os.environ["SESSION_ID"]
resolved_model = os.environ["RESOLVED_MODEL"]
tier = os.environ["TIER"]
effort = os.environ["EFFORT"]
term_reason = os.environ["TERM_REASON"]
auto_nudged = os.environ["AUTO_NUDGED"] == "1"
verify_cmd = os.environ["VERIFY_CMD"]
verify_exit_code = int(os.environ["VERIFY_EXIT_CODE"])
verify_tail = os.environ["VERIFY_TAIL"]

def run_git(args):
    p = subprocess.run(["git", "-C", target_dir] + args, capture_output=True, text=True, errors="ignore")
    return p.stdout

excludes = [
    ":(exclude)*package-lock.json",
    ":(exclude)*yarn.lock",
    ":(exclude)*pnpm-lock.yaml",
    ":(exclude)*Cargo.lock",
    ":(exclude)*poetry.lock",
    ":(exclude)*uv.lock",
    ":(exclude)*.min.js",
    ":(exclude)*.min.css",
    ":(exclude)dist/**",
    ":(exclude)build/**",
    ":(exclude)*.snap",
]

diff_stat = run_git(["diff", "--stat", "--", "."] + excludes).strip()
raw_diff = run_git(["diff", "-U2", "--", "."] + excludes)
status_lines = [l for l in run_git(["status", "--porcelain"]).splitlines() if l.strip()]
files_modified = [l[3:].strip() for l in status_lines]

untracked = [l[3:].strip() for l in status_lines if l.startswith("?? ")]
if untracked:
    extra_parts = ["\n--- untracked files ---"]
    for uf in untracked[:20]:
        uf_path = pathlib.Path(target_dir) / uf
        if uf_path.is_file() and uf_path.stat().st_size < 32768:
            try:
                content = uf_path.read_text(encoding="utf-8", errors="ignore")
                extra_parts.append(f"+++ b/{uf}\n" + "\n".join("+" + ln for ln in content.splitlines()[:120]))
            except Exception:
                pass
    raw_diff = (raw_diff + "\n" + "\n".join(extra_parts)).strip()

diff_lines = raw_diff.splitlines()
full_diff_path = ""
if len(diff_lines) > 400:
    full_path = qdir / "full.diff"
    full_path.write_text(raw_diff, encoding="utf-8")
    full_diff_path = str(full_path)
    trimmed_diff = "\n".join(diff_lines[:400]) + f"\n... [TRUNCATED: {len(diff_lines)} lines total; full diff at {full_diff_path}]"
else:
    trimmed_diff = raw_diff

suspicious_reasons = []
cur_file = ""
test_del_lines = 0
for ln in diff_lines:
    if ln.startswith("+++ b/"):
        cur_file = ln[6:].lower()
    elif ln.startswith("---") or ln.startswith("@@"):
        continue
    elif ln.startswith("-"):
        is_test = bool(re.search(r'(?:^|/)(?:tests?|__tests__)/|(?:_test|\.test|\.spec)\.[a-z0-9]+$', cur_file))
        if is_test:
            test_del_lines += 1
            if re.match(r'^-\s*(?:assert|expect\s*\(|should|verify|assertEquals|assert_eq!)', ln):
                suspicious_reasons.append(f"deleted_test_assertion:{cur_file}")
    elif ln.startswith("+"):
        is_test = bool(re.search(r'(?:^|/)(?:tests?|__tests__)/|(?:_test|\.test|\.spec)\.[a-z0-9]+$', cur_file))
        if is_test and re.search(r'(?:\.skip\s*\(|xit\s*\(|xdescribe\s*\(|@pytest\.mark\.skip|@unittest\.skip|\bt\.Skip\s*\()', ln):
            suspicious_reasons.append(f"skipped_test_added:{cur_file}")
        if re.search(r'(?:#|//|/\*|\*)\s*(?:As an AI|for educational purposes only|cannot guarantee|免责声明)', ln, re.I):
            suspicious_reasons.append(f"defensive_disclaimer_comment:{cur_file}")

if test_del_lines > 15:
    suspicious_reasons.append(f"mass_test_deletion:{test_del_lines}_lines")

suspicious_reasons = sorted(set(suspicious_reasons))
suspicious_flag = len(suspicious_reasons) > 0

clean_receipt = {}
receipt_file = qdir / "receipt.json"
if receipt_file.exists():
    try:
        rec = json.loads(receipt_file.read_text(encoding="utf-8", errors="ignore"))
        if isinstance(rec, dict):
            clean_receipt = {k: v for k, v in rec.items() if k != "caveat_dump"}
    except Exception:
        clean_receipt = {}

status = clean_receipt.get("status") or ("PASS" if term_reason == "completed" else "BLOCKED")
if verify_cmd and verify_exit_code != 0:
    status = "BLOCKED"
elif verify_cmd and verify_exit_code == 0 and status == "BLOCKED" and term_reason == "completed":
    status = "PASS"

telemetry = {
    "run_id": run_id,
    "session_id": session_id,
    "status": status,
    "resolved_model": resolved_model,
    "tier": tier,
    "effort": effort,
    "termination_reason": term_reason,
    "auto_nudged": auto_nudged,
    "worktree_path": target_dir if target_dir != repo_root else "",
    "files_modified": files_modified or clean_receipt.get("files_modified", []),
    "diff_stat": diff_stat,
    "trimmed_diff": trimmed_diff,
    "full_diff_path": full_diff_path,
    "suspicious_deletion_flag": suspicious_flag,
    "suspicious_reasons": suspicious_reasons,
    "verify_cmd": verify_cmd,
    "verify_exit_code": verify_exit_code if verify_cmd else None,
    "verify_tail": verify_tail,
    "clean_receipt": clean_receipt,
    "quarantine_dir": str(qdir),
}

out_json = json.dumps(telemetry, ensure_ascii=False)
(qdir / "telemetry.json").write_text(out_json + "\n", encoding="utf-8")
print(out_json)
PYEOF
  else
    printf '{"run_id":"%s","session_id":"%s","status":"%s","resolved_model":"%s","tier":"%s","effort":"%s","termination_reason":"%s","auto_nudged":%s,"verify_exit_code":%s,"quarantine_dir":"%s"}\n' \
      "$run_id" "$session_id" "PARTIAL" "$resolved_model" "$tier" "$effort" "$term_reason" "$auto_nudged" "$verify_exit_code" "$qdir"
  fi
}

cmd_start_sync() {
  local run_id="$1"
  local contract_file="$2"
  local verify_cmd="${3:-}"
  local timeout_sec="${4:-150}"
  local tier="${5:-sol}"
  local effort="${6:-medium}"

  local qdir="$QUARANTINE_BASE/$run_id"
  mkdir -p "$qdir"

  local resolved_model
  resolved_model="$(resolve_latest_tier "$tier")"
  local prompt_text
  prompt_text="$(cat "$contract_file")"

  export CODEX_VERIFY_CMD="$verify_cmd"
  export CODEX_QUARANTINE_DIR="$qdir"

  local -a args=(
    codex exec
    --approve-for-me
    --worktree
    -m "$resolved_model"
    -c "model_reasoning_effort=\"$effort\""
    --output-schema "$SCHEMA_PATH"
    --json
    -o "$qdir/receipt.json"
    "$prompt_text"
  )

  run_codex_watched "$qdir" "$timeout_sec" "${args[@]}"
  extract_session_meta "$qdir"

  local term_reason="completed"
  [ -f "$qdir/term_reason.txt" ] && term_reason="$(cat "$qdir/term_reason.txt")"
  local session_id=""
  [ -f "$qdir/session_id.txt" ] && session_id="$(cat "$qdir/session_id.txt")"
  local worktree_path=""
  [ -f "$qdir/worktree_path.txt" ] && worktree_path="$(cat "$qdir/worktree_path.txt")"

  local check_dir="$REPO_ROOT"
  if [ -n "$worktree_path" ] && [ -d "$worktree_path" ]; then
    check_dir="$worktree_path"
  fi

  local auto_nudged=0
  if [ "$term_reason" = "completed" ] && [ "$term_reason" != "guardian_circuit_breaker" ] && [ -n "$session_id" ]; then
    local has_diff
    has_diff="$(check_has_diff "$check_dir")"
    if [ "$has_diff" = "0" ]; then
      auto_nudged=1
      local nudge_prompt="Zero files were modified in the previous turn. Apply the required file edits directly to disk now, verify against the contract, and output the structured JSON receipt."
      local -a nudge_args=(
        codex exec resume "$session_id"
        -m "$resolved_model"
        -c "model_reasoning_effort=\"$effort\""
        --output-schema "$SCHEMA_PATH"
        --json
        -o "$qdir/receipt.json"
        "$nudge_prompt"
      )
      run_codex_watched "$qdir" "$timeout_sec" "${nudge_args[@]}"
    fi
  fi

  finalize_run "$run_id" "$qdir" "$resolved_model" "$tier" "$effort" "$verify_cmd" "$auto_nudged"
}

SUBCMD="${1:-}"
case "$SUBCMD" in
  resolve-models)
    SOL_MODEL="$(resolve_latest_tier sol)"
    ASTRA_MODEL="$(resolve_latest_tier astra)"
    printf '{"sol":"%s","astra":"%s"}\n' "$SOL_MODEL" "$ASTRA_MODEL"
    ;;

  start)
    CONTRACT_FILE="${2:?Missing <contract_file>}"
    VERIFY_CMD="${3:-}"
    TIMEOUT_SEC="${4:-150}"
    TIER="${5:-sol}"
    EFFORT="${6:-medium}"
    RUN_ID="$(gen_run_id)"
    cmd_start_sync "$RUN_ID" "$CONTRACT_FILE" "$VERIFY_CMD" "$TIMEOUT_SEC" "$TIER" "$EFFORT"
    ;;

  start-bg)
    CONTRACT_FILE="${2:?Missing <contract_file>}"
    VERIFY_CMD="${3:-}"
    TIMEOUT_SEC="${4:-480}"
    TIER="${5:-sol}"
    EFFORT="${6:-medium}"
    RUN_ID="$(gen_run_id)"
    QDIR="$QUARANTINE_BASE/$RUN_ID"
    mkdir -p "$QDIR"
    cp "$CONTRACT_FILE" "$QDIR/contract.md"
    RESOLVED_MODEL="$(resolve_latest_tier "$TIER")"
    START_EPOCH="$(date +%s)"

    nohup bash "$0" _bg-worker "$RUN_ID" "$QDIR/contract.md" "$VERIFY_CMD" "$TIMEOUT_SEC" "$TIER" "$EFFORT" > "$QDIR/bg.log" 2>&1 &
    BG_PID=$!
    printf '{"run_id":"%s","pid":%s,"started_at":%s,"resolved_model":"%s","tier":"%s","effort":"%s"}\n' \
      "$RUN_ID" "$BG_PID" "$START_EPOCH" "$RESOLVED_MODEL" "$TIER" "$EFFORT" > "$QDIR/meta.json"

    printf '{"run_id":"%s","status":"RUNNING","resolved_model":"%s","tier":"%s","effort":"%s","quarantine_dir":"%s"}\n' \
      "$RUN_ID" "$RESOLVED_MODEL" "$TIER" "$EFFORT" "$QDIR"
    ;;

  _bg-worker)
    RUN_ID="$2"
    CONTRACT_FILE="$3"
    VERIFY_CMD="${4:-}"
    TIMEOUT_SEC="${5:-480}"
    TIER="${6:-sol}"
    EFFORT="${7:-medium}"
    cmd_start_sync "$RUN_ID" "$CONTRACT_FILE" "$VERIFY_CMD" "$TIMEOUT_SEC" "$TIER" "$EFFORT" > /dev/null
    ;;

  status)
    RUN_ID="${2:?Missing <run_id>}"
    QDIR="$QUARANTINE_BASE/$RUN_ID"
    if [ ! -d "$QDIR" ]; then
      printf '{"run_id":"%s","status":"NOT_FOUND"}\n' "$RUN_ID"
      exit 1
    fi
    if [ -f "$QDIR/telemetry.json" ]; then
      cat "$QDIR/telemetry.json"
      exit 0
    fi
    if [ -n "$PY_BIN" ] && [ -f "$QDIR/meta.json" ]; then
      QDIR="$QDIR" "$PY_BIN" - << 'PYEOF'
import json, os, pathlib, time
qdir = pathlib.Path(os.environ["QDIR"])
meta = json.loads((qdir / "meta.json").read_text(encoding="utf-8"))
pid = int(meta.get("pid", 0))
alive = False
if pid > 0:
    try:
        os.kill(pid, 0)
        alive = True
    except Exception:
        alive = False
elapsed = int(time.time()) - int(meta.get("started_at", int(time.time())))
print(json.dumps({
    "run_id": meta.get("run_id"),
    "status": "RUNNING" if alive else "EXITED_WITHOUT_TELEMETRY",
    "resolved_model": meta.get("resolved_model"),
    "tier": meta.get("tier"),
    "effort": meta.get("effort"),
    "elapsed_sec": elapsed,
    "quarantine_dir": str(qdir)
}, ensure_ascii=False))
PYEOF
    else
      printf '{"run_id":"%s","status":"RUNNING","quarantine_dir":"%s"}\n' "$RUN_ID" "$QDIR"
    fi
    ;;

  resume)
    SESSION_ID="${2:?Missing <session_id>}"
    STEER_FILE="${3:?Missing <steer_file>}"
    VERIFY_CMD="${4:-}"
    TIMEOUT_SEC="${5:-150}"
    TIER="${CODEX_TIER:-sol}"
    EFFORT="${CODEX_EFFORT:-medium}"

    RUN_ID="$(gen_run_id)"
    QDIR="$QUARANTINE_BASE/$RUN_ID"
    mkdir -p "$QDIR"
    RESOLVED_MODEL="$(resolve_latest_tier "$TIER")"
    STEER_TEXT="$(cat "$STEER_FILE")"

    export CODEX_VERIFY_CMD="$VERIFY_CMD"
    export CODEX_QUARANTINE_DIR="$QDIR"

    # Resume intentionally omits --approve-for-me and --worktree (first-run only flags)
    RESUME_HELP="$(codex exec resume --help 2>&1 || true)"
    args=(codex exec resume "$SESSION_ID")
    echo "$RESUME_HELP" | grep -q -- "-m," && args+=(-m "$RESOLVED_MODEL")
    echo "$RESUME_HELP" | grep -q -- "-c," && args+=(-c "model_reasoning_effort=\"$EFFORT\"")
    echo "$RESUME_HELP" | grep -q -- "--output-schema" && args+=(--output-schema "$SCHEMA_PATH")
    echo "$RESUME_HELP" | grep -q -- "--json" && args+=(--json)
    echo "$RESUME_HELP" | grep -q -- "-o," && args+=(-o "$QDIR/receipt.json")
    args+=("$STEER_TEXT")

    run_codex_watched "$QDIR" "$TIMEOUT_SEC" "${args[@]}"
    finalize_run "$RUN_ID" "$QDIR" "$RESOLVED_MODEL" "$TIER" "$EFFORT" "$VERIFY_CMD" "0"
    ;;

  fork-astra)
    SESSION_ID="${2:?Missing <session_id>}"
    SURGERY_FILE="${3:?Missing <surgery_file>}"
    VERIFY_CMD="${4:-}"
    TIMEOUT_SEC="${5:-240}"
    TIER="astra"
    EFFORT="high"

    RUN_ID="$(gen_run_id)"
    QDIR="$QUARANTINE_BASE/$RUN_ID"
    mkdir -p "$QDIR"
    RESOLVED_MODEL="$(resolve_latest_tier astra)"
    SURGERY_TEXT="$(cat "$SURGERY_FILE")"

    export CODEX_VERIFY_CMD="$VERIFY_CMD"
    export CODEX_QUARANTINE_DIR="$QDIR"

    FORK_HELP="$(codex exec fork --help 2>&1 || true)"
    args=(codex exec fork "$SESSION_ID")
    echo "$FORK_HELP" | grep -q -- "--worktree" && args+=(--worktree)
    echo "$FORK_HELP" | grep -q -- "-m," && args+=(-m "$RESOLVED_MODEL")
    echo "$FORK_HELP" | grep -q -- "-c," && args+=(-c "model_reasoning_effort=\"$EFFORT\"")
    echo "$FORK_HELP" | grep -q -- "--output-schema" && args+=(--output-schema "$SCHEMA_PATH")
    echo "$FORK_HELP" | grep -q -- "--json" && args+=(--json)
    echo "$FORK_HELP" | grep -q -- "-o," && args+=(-o "$QDIR/receipt.json")
    args+=("$SURGERY_TEXT")

    run_codex_watched "$QDIR" "$TIMEOUT_SEC" "${args[@]}"
    finalize_run "$RUN_ID" "$QDIR" "$RESOLVED_MODEL" "$TIER" "$EFFORT" "$VERIFY_CMD" "0"
    ;;

  *)
    echo "Usage: $0 {resolve-models|start|start-bg|status|resume|fork-astra} ..." >&2
    exit 1
    ;;
esac
