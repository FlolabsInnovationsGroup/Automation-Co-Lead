#!/usr/bin/env bash
# Starts a hook with Python 3, on Windows (Git Bash) and on Linux (cloud runs).
# Anything that goes wrong ends with exit code 2, which makes Claude Code block the tool call.
script="$(dirname "$0")/$1"
# Windows Python would otherwise use the local code page and fail on some characters.
export PYTHONUTF8=1 PYTHONIOENCODING=utf-8 PYTHONDONTWRITEBYTECODE=1
for py in python3 python "py -3"; do
  if $py -c 'import sys; sys.exit(sys.version_info < (3, 8))' >/dev/null 2>&1; then
    $py "$script" || exit 2
    exit 0
  fi
done
echo "[co-lead] Python 3.8 or newer was not found, so this is blocked for safety." >&2
exit 2
