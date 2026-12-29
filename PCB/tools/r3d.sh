# r3d.sh <kart> <cikti oneki> : hizli ust/alt/izometrik cizim (bellek icin sirayla)
. "$(dirname "$0")/env.sh"; X=$(cygpath -m "$(mktemp -d)"); mkdir -p "$X/10.0"; cp "$APPDATA/kicad/10.0/"*.json "$X/10.0/"; sed -i -E 's/("show_footprints_(insert|normal|virtual)": )false/\1true/' "$X/10.0/3d_viewer.json"; export KICAD_CONFIG_HOME="$X"
for v in ${V:-top bottom}; do "$KC" pcb render --use-board-stackup-colors --side $v -w ${PX:-800} --height ${PYX:-1340} --quality ${QL:-basic} -o "$2_$v.png" "$1" >/dev/null; done
