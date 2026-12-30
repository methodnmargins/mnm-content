# worker: renders the reels given as args, one at a time
for n in "$@"; do F=$(python3 -c "import json;print(int(round(json.load(open('times.json'))['$n']['end']*30)))"); PG="r.html?n=$n" python3 render.py v 0 $F seg/$n.mp4 > seg/$n.log 2>&1; done
