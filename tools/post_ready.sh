#!/bin/bash
# Posts ready/<date>.json through Make, once. Usage: bash tools/post_ready.sh 2026-12-25   (run from the repo root)
# Prints one of: ALREADY, HELD, NOT_READY, BAD_FILE, PUSH_FAILED, ACCEPTED, UNCLEAR
D=$1; git pull -q --rebase origin main || { echo PUSH_FAILED; exit 1; }
if [ -e queue/$D.json ] || [ -e queue/done/$D.json ] || [ -e results/$D.json ]; then echo ALREADY; cat results/$D.json 2>/dev/null; exit 0; fi
if [ -e held/$D.json ]; then echo HELD; exit 0; fi
if [ ! -e ready/$D.json ]; then echo NOT_READY; exit 0; fi
V=$(python3 -c "import json;print(json.load(open('ready/$D.json'))['video'])"); S=$(stat -c %s "$V" 2>/dev/null || echo 0)
if [ "$S" -lt 1000000 ] || [ "$S" -gt 19000000 ]; then echo "BAD_FILE $V $S"; exit 0; fi
python3 - "$D" <<'P'
import json,sys
d=sys.argv[1]; j=json.load(open(f'ready/{d}.json')); log=j.pop('log',f'- {d} | clay stop motion'); j['instagram']=True; j['tiktok']=False
json.dump(j,open(f'queue/{d}.json','w'),indent=1); open('posts.md','a').write(log.rstrip()+' | posted via Make\n')
P
git rm -q ready/$D.json; git add queue/$D.json posts.md; git commit -qm "Post the clay reel for $D

Co-Authored-By: Claude <noreply@anthropic.com>"; git pull -q --rebase origin main && git push -q origin HEAD:main || { echo PUSH_FAILED; exit 1; }
for i in 1 2 3 4 5 6 7 8; do sleep 40; git pull -q --rebase origin main; [ -e results/$D.json ] && break; done
if grep -q '"http":200' results/$D.json 2>/dev/null; then echo ACCEPTED; else echo UNCLEAR; fi; cat results/$D.json 2>/dev/null
