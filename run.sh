#!/usr/bin/env bash
# One command: full unattended run, then the dashboard.
#   ./run.sh            run (skips finished work) and serve on :8765
#   ./run.sh --no-serve run only
# Runs on a Claude Code subscription through `claude -p`. No API key is read or needed.
set -euo pipefail
cd "$(dirname "$0")"
unset ANTHROPIC_API_KEY  # never bill an API key, even if one is in the environment

mkdir -p work/logs out/logs
stamp=$(date +%Y%m%d-%H%M%S)
log="out/logs/claude-run-$stamp.jsonl"
start=$(date +%s)

claude -p "/observe" \
  --model sonnet \
  --setting-sources project,local \
  --strict-mcp-config \
  --output-format stream-json --verbose \
  --disallowedTools "Edit(./corpus/**)" "Write(./corpus/**)" "Edit(./obs/**)" "Write(./obs/**)" WebFetch WebSearch \
  --allowedTools "Bash(python3 -m obs:*)" Read Write Edit Task Glob Grep \
  > "$log"

secs=$(( $(date +%s) - start ))
echo "run finished in ${secs}s, log: $log"
python3 - "$log" <<'EOF'
import json, sys
last = None
for line in open(sys.argv[1]):
    try:
        ev = json.loads(line)
    except ValueError:
        continue
    if ev.get("type") == "result":
        last = ev
if last:
    print(last.get("result", ""))
EOF

if [[ "${1:-}" != "--no-serve" ]]; then
  python3 -m obs serve
fi
