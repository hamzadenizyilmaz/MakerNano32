# Uretim ciktilari. Bellek icin SIRAYLA calisir. make_outputs.sh [gerber|belge|step|cizim]...
. "$(dirname "$0")/env.sh"; R="$(cd "$(dirname "$0")/.." && pwd -W)"; cd "$R"; B=MakerNano32.kicad_pcb; C=MakerNano32.kicad_sch; M=Manufacturing; export PYTHONUTF8=1; mkdir -p $M/{Gerber,Drill,BOM,CPL,Assembly,Fabrication} Mechanical/{STEP,DXF,Dimensions} Renders/{Front,Back,Isometric,Side,Mounted} Validation/Electrical Documentation
run(){ local s=$(date +%s) l=$(mktemp); "$KC" "$@" >"$l" 2>&1; local r=$?; echo "rc=$r $(( $(date +%s)-s ))s $1 $2 $3 $4"; [ $r -ne 0 ] && tail -3 "$l"; rm -f "$l"; }
X=$(cygpath -m "$(mktemp -d)"); mkdir -p "$X/10.0"; cp "$APPDATA/kicad/10.0/"*.json "$X/10.0/"; sed -i -E 's/("show_footprints_(insert|normal|virtual)": )false/\1true/' "$X/10.0/3d_viewer.json"
O=$("$PY" -c "import pcbnew as K;b=K.LoadBoard('$B').GetBoardEdgesBoundingBox();print('%.3fx%.3fmm'%((b.GetLeft()+b.GetRight())/2e6,(b.GetTop()+b.GetBottom())/2e6))" 2>/dev/null | tail -1); SMD='Q*,U*,D*,F*,C*,R*,L*,SW*,J3'
for a in "${@:-gerber belge step cizim}"; do for a in $a; do case $a in
gerber) run pcb export gerbers --no-protel-ext --subtract-soldermask -l F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Paste,B.Paste,F.SilkS,B.SilkS,Edge.Cuts -o $M/Gerber/ $B
 run pcb export drill --format excellon --drill-origin absolute --excellon-units mm --excellon-separate-th --generate-map --map-format pdf -o $M/Drill/ $B
 run pcb export pos --format csv --units mm --side both --exclude-dnp --smd-only -o $M/CPL/CPL_KiCad_rev1.2.csv $B
 run pcb export ipcd356 -o $M/Fabrication/NETLIST_rev1.2.d356 $B
 run pcb export dxf --output-units mm -l Edge.Cuts,F.Fab,F.Mask --mode-single -o Mechanical/DXF/MakerNano32_rev1.2.dxf $B;;
belge) run sch export pdf -o Documentation/SCHEMATIC.pdf $C; run sch export netlist -o Validation/Electrical/MakerNano32.net $C; "$PY" assembly_pdf.py 2>/dev/null || (cd tools; "$PY" assembly_pdf.py; "$PY" mech_pdf.py);;
step) run pcb export step --subst-models -f --user-origin $O -o Mechanical/STEP/MakerNano32_rev1.2_with_headers.step $B; run pcb export step --subst-models -f --user-origin $O --component-filter "$SMD" -o Mechanical/STEP/MakerNano32_rev1.2_no_headers.step $B;;
cizim) export KICAD_CONFIG_HOME="$X"; r(){ local o=$1; shift; run pcb render --use-board-stackup-colors --quality ${QL:-basic} "$@" -o Renders/$o $B; }
 r Front/front_90.png --side top --zoom 0.80 -w 1300 --height 2200; r Back/back_90.png --side bottom --zoom 0.80 -w 1300 --height 2200
 r Side/right.png --side right -w 2000 --height 700; r Side/left.png --side left -w 2000 --height 700; r Side/usb_side.png --side front -w 1600 --height 900; r Side/antenna_side.png --side back -w 1600 --height 900
 r Isometric/isometric_with_headers.png --rotate "-45,0,35" --perspective --zoom 0.85 -w 1600 --height 1600;;
esac; done; done; rm -rf "$X"
