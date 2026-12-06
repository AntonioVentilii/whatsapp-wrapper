#!/usr/bin/env bash
# The file-length part of the quality gate, run by ci.yml and by hand before a pull request.
set -euo pipefail

MAX_LINES=300

# A file over MAX_LINES today has its own cap, its line count today; it only goes down, and the
# line goes once the file is under MAX_LINES.
cap_for() {
  case "$1" in
    whatsapp_wrapper/whatsapp_db.py) echo 356 ;;
    *) echo "$MAX_LINES" ;;
  esac
}

status=0
while IFS= read -r f; do
  lines=$(( $(wc -l < "$f") ))
  cap=$(cap_for "$f")
  if [ "$lines" -gt "$cap" ]; then
    echo "$f has $lines lines, over its limit of $cap"
    status=1
  fi
done < <(git ls-files '*.py')
exit $status
