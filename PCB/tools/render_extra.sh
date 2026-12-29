# Basliksiz ve tasiyiciya monte gorunusler + ayni olcekte rev0.4/rev1.2 karsilastirmasi
. "$(dirname "$0")/env.sh"; R="$(cd "$(dirname "$0")/.." && pwd -W)"; cd "$R"; X=$(cygpath -m "$(mktemp -d)"); mkdir -p "$X/10.0" Renders/{Front,Back,Isometric,Side,Mounted}; cp "$APPDATA/kicad/10.0/"*.json "$X/10.0/"; sed -i -E 's/("show_footprints_(insert|normal|virtual)": )false/\1true/' "$X/10.0/3d_viewer.json"
"$PY" -X utf8 - "$R" <<'P'
import sys; sys.path.insert(0,sys.argv[1]+'/tools'); from sx import *
t=parse(open(sys.argv[1]+'/MakerNano32.kicad_pcb',encoding='utf8').read())
for f in find(t,'footprint'):
    if any(p[1]=='Reference' and p[2] in('J1','J2') for p in find(f,'property')):
        for m in find(f,'model'): f.remove(m)
open(sys.argv[1]+'/_no_headers_tmp.kicad_pcb','w',encoding='utf8').write(dump(t)+'\n')
P
export KICAD_CONFIG_HOME="$X"; r(){ local b=$1 o=$2; shift 2; "$KC" pcb render --use-board-stackup-colors --quality ${QL:-basic} "$@" -o Renders/$o "$b" >/dev/null 2>&1; echo "$? $o"; }
r _no_headers_tmp.kicad_pcb Front/front_90_no_headers.png --side top --zoom 0.80 -w 1300 --height 2200
r _no_headers_tmp.kicad_pcb Back/back_90_no_headers.png --side bottom --zoom 0.80 -w 1300 --height 2200
r _no_headers_tmp.kicad_pcb Isometric/isometric_no_headers.png --rotate "-45,0,35" --perspective --zoom 0.85 -w 1600 --height 1600
r CarrierBoard/Example/MakerNano32_Carrier_Example.kicad_pcb Mounted/carrier_top.png --side top -w 1500 --height 1700
r CarrierBoard/Example/MakerNano32_Carrier_Example.kicad_pcb Mounted/carrier_isometric.png --rotate "-50,0,30" --perspective --zoom 0.8 -w 1600 --height 1400
rm -rf _no_headers_tmp.kicad_p* "$X"
