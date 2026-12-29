"""measure.py kart.kicad_pcb cikti.json : PCB dosyasindan olculer (salt okunur)"""
import sys,json,math,collections,pcbnew as K
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
b=K.LoadBoard(sys.argv[1]); m=lambda v:v/1e6
P=K.SHAPE_POLY_SET(); b.GetBoardPolygonOutlines(P,False)
def poly(ps): return unary_union([Polygon([(m(o.CPoint(i).x),m(o.CPoint(i).y)) for i in range(o.PointCount())]).buffer(0) for o in [ps.Outline(k) for k in range(ps.OutlineCount())]])
E=poly(P); x0,y0,x1,y1=E.bounds; cx=(x0+x1)/2
cy=[];R={}
for f in b.GetFootprints():
    c=f.GetCourtyard(K.F_CrtYd); g=poly(c) if c.OutlineCount() else None
    if g is not None: cy.append(g)
sm=[f for f in b.GetFootprints() if f.GetReference()[0]!='J' or f.GetReference()=='J3']
C=unary_union(cy); used=C.intersection(E).area
tr=[t for t in b.GetTracks() if t.Type()!=K.PCB_VIA_T]; vi=[t for t in b.GetTracks() if t.Type()==K.PCB_VIA_T]
L=collections.Counter()
for t in tr: L[t.GetNetname()]+=m(t.GetLength())
refs=[f.GetReference() for f in b.GetFootprints()]
txt=[d for d in b.GetDrawings() if d.GetLayer() in(K.F_SilkS,K.B_SilkS) and hasattr(d,'GetText')]
J={f.GetReference():f for f in b.GetFootprints()}
hx=lambda r:m([p for p in J[r].Pads() if p.GetNumber()=='1' and p.GetProperty()!=K.PAD_PROP_CASTELLATED][0].GetPosition().x)
usb=J['J3'].GetPosition()
R=dict(genislik=round(x1-x0,3),uzunluk=round(y1-y0,3),kalinlik=m(b.GetDesignSettings().GetBoardThickness()),alan=round(E.area,1),courtyard_alani=round(used,1),kullanilmayan=round(E.area-used,1),kullanilmayan_yuzde=round(100*(1-used/E.area),1),
 header_sira_araligi=round(hx('J2')-hx('J1'),3),usb_merkez_kacikligi=round(m(usb.x)-cx,3),komponent=len(refs),smd=len([r for r in refs if r not in('J1','J2')]),pasif=len([r for r in refs if r[0] in'RCLF']),
 via=len(vi),via_gnd=len([v for v in vi if v.GetNetname()=='GND']),iz_mm=round(sum(L.values()),1),usb_iz={n:round(v,2) for n,v in L.items() if 'USB_' in n or 'CONN' in n},serigrafi_yazi=len(txt),serigrafi_on=len([d for d in txt if d.GetLayer()==K.F_SilkS]))
json.dump(R,open(sys.argv[2],'w'),indent=1); print(json.dumps(R,indent=1))
