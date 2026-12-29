# build.sh sema|yer|rota|uygula|drc : hazirlik dizininde adim adim kurulum
. "$(dirname "$0")/env.sh"; cd "$(dirname "$0")"; O=$(cd .. && pwd -W); export PYTHONUTF8=1
for s in "$@"; do case $s in
sema) "$PY" build_lib.py && "$PY" build_pro.py && "$PY" build_sch.py "$O/MakerNano32.kicad_sch" && "$KC" sch upgrade "$O/MakerNano32.kicad_sch" >/dev/null; "$KC" sch export netlist -o "$O/n.net" "$O/MakerNano32.kicad_sch" >/dev/null;;
yer) "$PY" build_pcb.py place "$O/MakerNano32.kicad_pcb" "$O/n.net" 2>&1 | tail -1;;
rota) rm -f "$O"/r[0-9]*.json "$O/route.json"; for i in ${SEEDS:-1 2 3 4}; do (timeout 55 node route.js "$O/MakerNano32.kicad_pcb.json" "$O/r$i.json" $i ${VC:-150} | tail -1) & done; wait
 "$PY" -c "
import json,shutil,glob;r=[]
for f in glob.glob(r'$O/r[0-9]*.json'):
    d=json.load(open(f))
    if d['ok']: r.append((len(d['vias'])*8+len(d['tracks'])*.6+sum(((t['x1']-t['x2'])**2+(t['y1']-t['y2'])**2)**.5 for t in d['tracks']),len(d['vias']),f))
print('en iyi',min(r)) if r else print('COZUM YOK'); r and shutil.copy(min(r)[2],r'$O/route.json')";;
uygula) "$PY" build_pcb.py apply "$O/MakerNano32.kicad_pcb" "$O/n.net" "$O/route.json" 2>&1 | tail -3;;
drc) "$KC" pcb drc --format json --severity-all --schematic-parity $RZ --save-board -o "$O/drc.json" "$O/MakerNano32.kicad_pcb" >/dev/null 2>&1; "$PY" drc_sum.py "$O/drc.json" ${N:-30};;
gor) "$PY" view_pcb.py "$O/MakerNano32.kicad_pcb" "$O/v_f.png" F.Cu & "$PY" view_pcb.py "$O/MakerNano32.kicad_pcb" "$O/v_b.png" B.Cu & wait;;
esac; done
