"""Montaj B: tasiyici footprint + sembol + kucuk dogrulama karti. build_carrier.py <cikti dizini>
Koordinat: MakerNano32 kart merkezi x=0, ust kenar y=0 -> footprint orijini kart merkezinde (0, H/2)."""
import os,sys,csv,pcbnew as K
from sx import *
from build_lib import GEO,SRC,box as symbox
O=sys.argv[1]; FPO=O+'/Footprint/MakerNano32_Carrier.pretty'; SYO=O+'/Symbol'; EXO=O+'/Example'; [os.makedirs(q,exist_ok=True) for q in(FPO,SYO,EXO)]; W,H,Y1,PI=GEO['W'],GEO['H'],GEO['Y1'],GEO['PITCH']; cy=H/2
C=list(csv.DictReader(open(SRC+'/pin_contract_v2.csv',encoding='utf8')))
IN,OUTW,PH=.60,1.40,1.3   # pad: modul altinda 0.60 (header halkasina 0.22 mm kala biter), disarida 1.40 mm, yukseklik 1.3
px=W/2+(OUTW-IN)/2; pw=IN+OUTW
def ln(l,x1,y1,x2,y2,w=.12): return ['fp_line',['start',f'{x1:.3f}',f'{y1:.3f}'],['end',f'{x2:.3f}',f'{y2:.3f}'],['stroke',['width',str(w)],['type','solid']],['layer',Q(l)]]
def zone_(name,pts,cu=True,fp=False):
    return ['zone',['layers',Q('*.Cu')],['name',Q(name)],['hatch','edge','0.5'],['connect_pads',['clearance','0']],['min_thickness','0.25'],['keepout',['tracks','not_allowed'],['vias','not_allowed'],['pads','not_allowed'],['copperpour','not_allowed'],['footprints','not_allowed' if fp else 'allowed']],['fill',['thermal_gap','0.5'],['thermal_bridge_width','0.5']],['polygon',['pts',*[['xy',f'{x:.3f}',f'{y:.3f}'] for x,y in pts]]]]
pr=lambda k,v,y,l:['property',Q(k),Q(v),['at','0',str(y),'0'],['layer',Q(l)],['effects',['font',['size','1','1'],['thickness','0.15']]]]
f=['footprint',Q('MakerNano32_Castellated'),['version','20241229'],['generator',Q('makernano32')],['layer',Q('F.Cu')],['descr',Q('MakerNano32 rev1.2 modulunu yarim deliklerinden lehimlemek icin tasiyici footprint. Pin n = J1.n, pin 18+n = J2.n. Ustten gorunus, anten yukarida.')],['attr','smd'],pr('Reference','REF**',0,'F.SilkS'),pr('Value','MakerNano32_Castellated',2,'F.Fab')]
for i in range(18):
    y=Y1+PI*i-cy
    for k,s in((1,-1),(19,1)): f.append(['pad',Q(str(i+k)),'smd','rect' if i==0 else 'roundrect',['at',f'{s*px:.3f}',f'{y:.3f}'],['size',f'{pw:.2f}',str(PH)],['layers',Q('F.Cu'),Q('F.Paste'),Q('F.Mask')]]+([] if i==0 else [['roundrect_rratio','0.15']]))
f+=[ln('F.Fab',-W/2,-cy,W/2,-cy,.1),ln('F.Fab',W/2,-cy,W/2,cy,.1),ln('F.Fab',W/2,cy,-W/2,cy,.1),ln('F.Fab',-W/2,cy,-W/2,-cy,.1),ln('F.Fab',-9,-cy-6.25,9,-cy-6.25,.1),ln('F.Fab',-9,-cy-6.25,-9,-cy,.1),ln('F.Fab',9,-cy-6.25,9,-cy,.1)]
f+=[ln('F.SilkS',-W/2,-cy-.12,-9.7,-cy-.12),ln('F.SilkS',9.7,-cy-.12,W/2,-cy-.12),ln('F.SilkS',-W/2,cy+.12,W/2,cy+.12),ln('F.SilkS',-W/2-1.9,-cy+Y1-1.2,-W/2-.3,-cy+Y1-1.2,.2)]
xo=W/2+OUTW+.3; f.append(['fp_rect',['start',f'{-xo:.3f}',f'{-cy-.5:.3f}'],['end',f'{xo:.3f}',f'{cy+.5:.3f}'],['stroke',['width','0.05'],['type','solid']],['fill','no'],['layer',Q('F.CrtYd')]])
f.append(zone_('ANTEN_15mm',[(-24,-cy-21.4),(24,-cy-21.4),(24,-cy+.25),(-24,-cy+.25)],fp=True))
ux=0; uy=H-3.675-cy
for sx in(-4.32,4.32):
    for yy in(-3.105,1.075): x,y=ux+sx,uy+yy; f.append(zone_('USB_AYAK',[(x-.9,y-1.4),(x+.9,y-1.4),(x+.9,y+1.4),(x-.9,y+1.4)]))
f.append(zone_('PIL_SOKETI_PADLERI',[(-5.7,31.1-cy),(5.7,31.1-cy),(5.7,42.7-cy),(-5.7,42.7-cy)]))
f.append(['model',Q('${KIPRJMOD}/../../Mechanical/STEP/MakerNano32_rev1.2_no_headers.step'),['offset',['xyz','0','0','0.05']],['scale',['xyz','1','1','1']],['rotate',['xyz','0','0','0']]])
open(FPO+'/MakerNano32_Castellated.kicad_mod','w',encoding='utf8',newline='\n').write(dump(f)+'\n')
P=[(i+1,C[i]['J1_Net'],'passive',-12.7,round(21.59-2.54*i,2),0) for i in range(18)]+[(i+19,C[i]['J2_Net'],'passive',12.7,round(21.59-2.54*i,2),180) for i in range(18)]
s=symbox('MakerNano32_Castellated','A',20.32,P,'MakerNano32 rev1.2 modulu, yuzeyden lehim (montaj B)'); 
for q in find(s,'property'):
    if q[1]=='Footprint': q[2]=Q('MakerNano32_Carrier:MakerNano32_Castellated')
open(SYO+'/MakerNano32_Carrier.kicad_sym','w',encoding='utf8',newline='\n').write(dump(['kicad_symbol_lib',['version','20251024'],['generator',Q('makernano32')],['generator_version',Q('10.0')],s])+'\n')
open(EXO+'/fp-lib-table','w',newline='\n').write('(fp_lib_table\n  (version 7)\n  (lib (name "MakerNano32_Carrier")(type "KiCad")(uri "${KIPRJMOD}/../Footprint/MakerNano32_Carrier.pretty")(options "")(descr ""))\n)\n'); open(EXO+'/sym-lib-table','w',newline='\n').write('(sym_lib_table\n  (version 7)\n  (lib (name "MakerNano32_Carrier")(type "KiCad")(uri "${KIPRJMOD}/../Symbol/MakerNano32_Carrier.kicad_sym")(options "")(descr ""))\n)\n')
# ---- dogrulama karti: her pin -> yanindaki test padi; anten kart disinda; USB fisi icin alt kenar serbest ----
b=K.NewBoard(EXO+'/MakerNano32_Carrier_Example.kicad_pcb'); mm=K.FromMM; OX,OY=148,100; V=lambda x,y:K.VECTOR2I(mm(OX+x),mm(OY+y)); N={}
def net(n):
    if n not in N: N[n]=K.NETINFO_ITEM(b,n); b.Add(N[n])
    return N[n]
fp=K.FootprintLoad(FPO,'MakerNano32_Castellated'); fp.SetFPID(K.LIB_ID('MakerNano32_Carrier','MakerNano32_Castellated')); fp.SetReference('A1'); b.Add(fp); fp.SetPosition(V(0,0)); fp.Reference().SetVisible(False); fp.Value().SetVisible(False)
nm={str(q[0]):q[1] for q in P}
BW,BT,BB=48.0,-cy-.0,cy+1.0
for x1,y1,x2,y2 in((-BW/2,BT,BW/2,BT),(BW/2,BT,BW/2,BB),(BW/2,BB,-BW/2,BB),(-BW/2,BB,-BW/2,BT)): s_=K.PCB_SHAPE(b,K.SHAPE_T_SEGMENT); s_.SetStart(V(x1,y1)); s_.SetEnd(V(x2,y2)); s_.SetLayer(K.Edge_Cuts); s_.SetWidth(mm(.05)); b.Add(s_)
def T(s,x,y,j): t=K.PCB_TEXT(b); t.SetText(s); t.SetPosition(V(x,y)); t.SetLayer(K.F_SilkS); t.SetTextSize(K.VECTOR2I(mm(.8),mm(1.0))); t.SetTextThickness(mm(.15)); t.SetHorizJustify(j); b.Add(t)
for p in fp.Pads():
    n=int(p.GetNumber()); p.SetNet(net(nm[str(n)])); i=(n-1)%18; s=-1 if n<19 else 1; y=Y1+PI*i-cy; x=s*(W/2+4.0)
    q=K.FOOTPRINT(b); q.SetReference(f'TP{n}'); q.SetAttributes(K.FP_EXCLUDE_FROM_BOM|K.FP_EXCLUDE_FROM_POS_FILES); a=K.PAD(q); a.SetNumber('1'); a.SetShape(K.PAD_SHAPE_CIRCLE); a.SetAttribute(K.PAD_ATTRIB_SMD); a.SetSize(K.VECTOR2I(mm(1.5),mm(1.5))); ls=K.LSET(); ls.addLayer(K.F_Cu); ls.addLayer(K.F_Mask); a.SetLayerSet(ls); q.Add(a); cz=K.PCB_SHAPE(q,K.SHAPE_T_CIRCLE); cz.SetCenter(K.VECTOR2I(0,0)); cz.SetEnd(K.VECTOR2I(mm(.95),0)); cz.SetLayer(K.F_CrtYd); cz.SetWidth(mm(.05)); q.Add(cz); b.Add(q); q.SetPosition(V(x,y)); a.SetNet(net(nm[str(n)])); q.Reference().SetVisible(False); q.Value().SetVisible(False)
    t=K.PCB_TRACK(b); t.SetStart(p.GetPosition()); t.SetEnd(V(x,y)); t.SetWidth(mm(.5)); t.SetLayer(K.F_Cu); t.SetNet(net(nm[str(n)])); b.Add(t)
    T(nm[str(n)].replace('GPIO','IO'),s*(W/2+5.1),y,K.GR_TEXT_H_ALIGN_RIGHT if s<0 else K.GR_TEXT_H_ALIGN_LEFT)
for lay in(K.B_Cu,):
    z=K.ZONE(b); z.SetLayer(lay); z.SetNet(net('GND')); o=z.Outline(); o.NewOutline(); [o.Append(mm(OX+x),mm(OY+y)) for x,y in((-BW/2+.5,BT+.5),(BW/2-.5,BT+.5),(BW/2-.5,BB-.5),(-BW/2+.5,BB-.5))]; z.SetPadConnection(K.ZONE_CONNECTION_FULL); z.SetMinThickness(mm(.25)); z.SetLocalClearance(mm(.25)); b.Add(z)
for n,s in((18,-1),(20,1)):
    y=Y1+PI*((n-1)%18)-cy; v=K.PCB_VIA(b); v.SetPosition(V(s*(W/2+2.55),y)); v.SetWidth(mm(.6)); v.SetDrill(mm(.3)); v.SetNet(net('GND')); b.Add(v)
T('MakerNano32 rev1.2 tasiyici ornek',0,-2,K.GR_TEXT_H_ALIGN_CENTER); T('ANTEN BU YONDE, KART DISINDA',0,-cy+3,K.GR_TEXT_H_ALIGN_CENTER)
b.BuildConnectivity(); K.ZONE_FILLER(b).Fill(b.Zones()); K.SaveBoard(EXO+'/MakerNano32_Carrier_Example.kicad_pcb',b)
# ---- 36/36 uyum: modul PCB'sinin gercek yarim delikleri <-> tasiyici padleri ----
if len(sys.argv)>2:
    m=K.LoadBoard(sys.argv[2]); bb=m.GetBoardEdgesBoundingBox(); mx,my=(bb.GetLeft()+bb.GetRight())/2,(bb.GetTop()+bb.GetBottom())/2; ok=0; R=[]
    for p in fp.Pads():
        n=int(p.GetNumber()); r,k=('J1',n) if n<19 else('J2',n-18); h=[q for q in m.FindFootprintByReference(r).Pads() if q.GetNumber()==str(k) and q.GetProperty()==K.PAD_PROP_CASTELLATED][0]
        dx=(h.GetPosition().x-mx)/1e6; dy=(h.GetPosition().y-my)/1e6; c=p.GetPosition(); ex,ey=c.x/1e6-OX,c.y/1e6-OY; w={'+3V3':'3V3','SYS_5V':'5V'}.get(h.GetNetname(),h.GetNetname().lstrip('/')); g=abs(dy-ey)<.01 and abs(abs(ex)-abs(dx)-(OUTW-IN)/2)<.01 and ex*dx>0 and w==nm[str(n)]; ok+=g; R.append([n,f'{r}.{k:02d}',nm[str(n)],w,round(dx,3),round(dy,3),round(ex,3),round(ey,3),'GECTI' if g else 'KALDI'])
    with open(os.environ.get('UYUM',O+'/PIN_MATCH_36.csv'),'w',encoding='utf-8-sig',newline='') as h: w_=csv.writer(h,delimiter=';'); w_.writerow(['Tasiyici pad','Modul temasi','Beklenen net','Moduldeki net','Modul X','Modul Y','Pad X','Pad Y','Sonuc']); w_.writerows(R)
    print('tasiyici uyum',f'{ok}/36'); sys.exit(ok!=36)
