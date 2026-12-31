#!/bin/bash
# Process video dirs appended to $Q one by one; stop at a line "END".
cd /home/user/youtube-agent-skill; export STUDIO_HOME=${STUDIO_HOME:-/root/.studio}
Q=$1; n=0
while true; do
  line=$(sed -n "$((n+1))p" "$Q")
  if [ -z "$line" ]; then sleep 10; continue; fi
  [ "$line" = END ] && break
  n=$((n+1)); log=$Q.$(basename "$line").log
  python3 studio/engine/make.py all "$line" > "$log" 2>&1
  echo "== $line: $(tail -n 1 "$log")"; grep -c BAD "$log" | sed 's/^/BAD lines: /'
done
