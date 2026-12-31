#!/bin/bash
# proef.sh "zoek" "vervang" : meet het spel met één wijziging, zonder iets te bewaren
T=/tmp/claude-0/s/934987889454/scratchpad/oud/proef.html; python3 - "$1" "$2" "$T" <<'P'
import sys
s=open('/home/user/golf-pro/index.html').read();assert s.count(sys.argv[1])>=1,'niet gevonden';open(sys.argv[3],'w').write(s.replace(sys.argv[1],sys.argv[2]))
P
SPEL=$T timeout 55 node tijd.js 0-0 | tail -1
