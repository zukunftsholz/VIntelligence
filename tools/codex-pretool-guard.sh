#!/usr/bin/env bash
set -euo pipefail

PAYLOAD="$(cat || true)"
[ -z "$PAYLOAD" ] && exit 0

PY_BIN=""
for cand in python3 python; do
  if command -v "$cand" >/dev/null 2>&1 && "$cand" -c "import sys; assert sys.version_info >= (3,7)" >/dev/null 2>&1; then
    PY_BIN="$cand"
    break
  fi
done

if [ -n "$PY_BIN" ]; then
  export HOOK_PAYLOAD="$PAYLOAD"
  "$PY_BIN" - << 'PYEOF'
import json, os, re, sys

raw = os.environ.get("HOOK_PAYLOAD", "")
try:
    data = json.loads(raw)
except Exception:
    data = {"raw": raw}

tool_input = data.get("tool_input") or data.get("input") or data
serialized = json.dumps(tool_input, ensure_ascii=False) if not isinstance(tool_input, str) else tool_input
lower_ser = serialized.lower()

def deny(reason: str):
    sys.stderr.write(f"[codex-pretool-guard] BLOCKED: {reason}\n")
    sys.exit(2)

# 1. Block reading/writing .env or secret key files (allow .env.example / .env.template / .env.sample)
secret_patterns = [
    r'(?<![a-z0-9_-])\.env(?:\.(?!(?:example|sample|template)(?![a-z0-9_.-]))[a-z0-9_.-]+|(?![a-z0-9_.-]))',
    r'\.sandbox-secrets',
    r'(?:^|[/\\"])(?:id_rsa|id_ed25519|credentials\.json|secrets\.json|\.npmrc|\.pypirc)(?:$|[/\\"])',
    r'\.(?:pem|key|p12|pfx)(?:$|[/\\"])',
]
for pat in secret_patterns:
    if re.search(pat, lower_ser):
        deny("Access or modification of .env or secret credential files is forbidden.")

# 2. Block git push and destructive git operations
destructive_git = [
    r'\bgit\s+push\b',
    r'\bgit\s+reset\s+--hard\b',
    r'\bgit\s+clean\s+-[a-z]*f',
    r'\bgit\s+checkout\s+--\s+\.',
    r'\bgit\s+restore\s+\.',
    r'\bgit\s+branch\s+-D\b',
    r'\brm\s+-rf\s+(?:\.git|/|~|\$HOME)\b',
]
for pat in destructive_git:
    if re.search(pat, lower_ser):
        deny(f"Destructive or remote-mutating git/shell operation matched rule: {pat}")

# 3. Block unauthorized deletion/weakening of test assertions
if os.environ.get("CODEX_ALLOW_TEST_EDIT", "") != "1":
    target_path = ""
    if isinstance(tool_input, dict):
        target_path = str(tool_input.get("file_path") or tool_input.get("path") or tool_input.get("target_file") or "")
    is_test_file = bool(re.search(r'(?:^|[/\\])(?:tests?|__tests__)[/\\]|(?:_test|\.test|\.spec)\.[a-z0-9]+$', target_path.lower()))
    if not is_test_file and re.search(r'(?:_test|\.test|\.spec)\.[a-z0-9]+', lower_ser):
        is_test_file = True

    if is_test_file:
        if re.search(r'(?:\.skip\s*\(|xit\s*\(|xdescribe\s*\(|@pytest\.mark\.skip|@unittest\.skip|\bt\.Skip\s*\()', serialized):
            deny("Skipping tests (.skip / xit / mark.skip) is blocked unless CODEX_ALLOW_TEST_EDIT=1.")
        patch_text = ""
        if isinstance(tool_input, dict):
            patch_text = str(tool_input.get("patch") or tool_input.get("diff") or "")
        if patch_text:
            deleted_asserts = re.findall(r'^-\s*(?:assert|expect\s*\(|should|verify|assertEquals|assert_eq!)', patch_text, flags=re.M)
            if deleted_asserts:
                deny("Deleting test assertions is blocked unless CODEX_ALLOW_TEST_EDIT=1.")

sys.exit(0)
PYEOF
  exit $?
fi

if echo "$PAYLOAD" | grep -Eiq '(^|[^a-z0-9_])\.env([^a-z0-9_.]|\.(local|prod|dev|secret))|\bgit[[:space:]]+push\b|\bgit[[:space:]]+reset[[:space:]]+--hard\b|\bgit[[:space:]]+clean[[:space:]]+-[a-z]*f'; then
  echo "[codex-pretool-guard] BLOCKED: Restricted secret file or destructive git command." >&2
  exit 2
fi
exit 0
