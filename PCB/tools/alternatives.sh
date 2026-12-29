# alternatives.sh ad '{"W":..}' : alternatif yerlesimi ayri dizinde kurar, rotalar, DRC calistirir
. "$(dirname "$0")/env.sh"; cd "$(dirname "$0")"; O=$(cd .. && pwd -W); A="$O/alt/$1"; mkdir -p "$A"; export MN_HW="$A" MN_GEO="$2" MN_FREE="$3" PYTHONUTF8=1
"$PY" build_lib.py >/dev/null; cp "$O"/MakerNano32.kicad_{pro,dru} "$A/"
"$PY" build_pcb.py place "$A/MakerNano32.kicad_pcb" "$O/n.net" >/dev/null 2>&1; for i in 1 7 8; do (timeout 50 node route.js "$A/MakerNano32.kicad_pcb.json" "$A/r$i.json" $i 60 | tail -1) & done; wait; "$PY" -c "
import json,shutil
r=[(len(d['vias']),f) for f in [r'$A/r%d.json'%i for i in(1,7,8)] for d in [json.load(open(f))] if d['ok']]
print('secilen',min(r)) if r else print('COZUM YOK'); shutil.copy(min(r)[1] if r else r'$A/r1.json',r'$A/route.json')"
"$PY" build_pcb.py apply "$A/MakerNano32.kicad_pcb" "$O/n.net" "$A/route.json" 2>&1 | tail -2 | head -1
[ -n "$NODRC" ] && exit; "$KC" pcb drc --format json --severity-all --refill-zones --save-board -o "$A/drc.json" "$A/MakerNano32.kicad_pcb" >/dev/null 2>&1; echo "== $1"; "$PY" drc_sum.py "$A/drc.json" 4
