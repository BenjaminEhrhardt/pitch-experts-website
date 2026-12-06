#!/bin/bash
cd /home/claude/build
if ! curl -s -o /dev/null -m 2 localhost:8765/robots.txt; then python3 -m http.server 8765 -d site >/dev/null 2>&1 & SP=$!; sleep 0.8; fi
"$@"; rc=$?
[ -n "$SP" ] && kill $SP 2>/dev/null
exit $rc
