#!/usr/bin/env bash
set -euo pipefail

PAYLOAD="$(cat || true)"

if [ -z "${CODEX_VERIFY_CMD:-}" ]; then
  exit 0
fi

PY_BIN=""
for cand in python3 python; do
  if command -v "$cand" >/dev/null 2>&1 && "$cand" -c "import sys; assert sys.version_info >= (3,7)" >/dev/null 2>&1; then
    PY_BIN="$cand"
    break
  fi
done

SESSION_KEY="default"
if [ -n "$PY_BIN" ] && [ -n "$PAYLOAD" ]; then
  SESSION_KEY="$(HOOK_PAYLOAD="$PAYLOAD" "$PY_BIN" -c '
import json, os, re
try:
    d = json.loads(os.environ.get("HOOK_PAYLOAD", "{}"))
    sid = str(d.get("session_id") or d.get("thread_id") or "default")
    print(re.sub(r"[^a-zA-Z0-9_-]", "_", sid)[:64] or "default")
except Exception:
    print("default")
' 2>/dev/null || echo "default")"
fi

STATE_DIR="${CODEX_QUARANTINE_DIR:-/tmp/codex-quarantine}/stop-gate"
mkdir -p "$STATE_DIR"
COUNT_FILE="$STATE_DIR/${SESSION_KEY}.count"
COUNT=0
if [ -f "$COUNT_FILE" ]; then
  COUNT="$(cat "$COUNT_FILE" 2>/dev/null || echo 0)"
fi

# Prevent infinite loop: allow stop after 2 rejections
if [ "$COUNT" -ge 2 ]; then
  exit 0
fi

set +e
VERIFY_OUT="$(bash -lc "$CODEX_VERIFY_CMD" 2>&1)"
VERIFY_RC=$?
set -e

if [ "$VERIFY_RC" -eq 0 ]; then
  rm -f "$COUNT_FILE"
  exit 0
fi

COUNT=$((COUNT + 1))
echo "$COUNT" > "$COUNT_FILE"

TAIL_OUT="$(printf '%s\n' "$VERIFY_OUT" | tail -n 25)"
if [ -n "$PY_BIN" ]; then
  REASON_TEXT="CODEX_VERIFY_CMD failed (exit ${VERIFY_RC}, block ${COUNT}/2). Fix failures before stopping:\n${TAIL_OUT}"
  REASON_TEXT="$REASON_TEXT" "$PY_BIN" -c '
import json, os
print(json.dumps({"decision": "block", "reason": os.environ["REASON_TEXT"]}, ensure_ascii=False))
'
else
  printf '{"decision":"block","reason":"CODEX_VERIFY_CMD failed (exit %s, block %s/2). Fix before stopping."}\n' "$VERIFY_RC" "$COUNT"
fi
exit 0
