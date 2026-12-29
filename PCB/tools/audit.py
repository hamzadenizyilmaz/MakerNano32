"""Kaydedilmis PCB'nin BAKIR GEOMETRISINDEN bagimsiz denetim (net adina guvenmez, KiCad baglanti motorunu kullanmaz).
audit.py <kart.kicad_pcb> <cikti dizini>  -> VIA/GND_PAD/NET_ROUTE/SILK_VIA csv, USB_PAIR_REPORT.md, audit.json ; hata varsa cikis kodu 1"""
import sys,os,csv,json,math,collections,pcbnew as K,shapely
from shapely.geometry import Point,LineString,Polygon,box
from shapely.ops import unary_union,nearest_points
from shapely.strtree import STRtree
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PCB,OUT=sys.argv[1:3]; os.makedirs(OUT,exist_ok=True)
b=K.LoadBoard(PCB); CU=[K.F_Cu,K.In1_Cu,K.In2_Cu,K.B_Cu]; NM={K.F_Cu:'F.Cu',K.In1_Cu:'In1.Cu',K.In2_Cu:'In2.Cu',K.B_Cu:'B.Cu'}
bb=b.GetBoardEdgesBoundingBox(); OX=(bb.GetLeft()+bb.GetRight())/2e6; OY=bb.GetTop()/1e6+.025; X=lambda n:round(n/1e6-OX,4); Y=lambda n:round(n/1e6-OY,4)
def poly(ps): 
    r=[]
    for i in range(ps.OutlineCount()):
        o=ps.Outline(i); P=[(X(o.CPoint(j).x),Y(o.CPoint(j).y)) for j in range(o.PointCount())]; H=[]
        for h in range(ps.HoleCount(i)): q=ps.Hole(i,h); H.append([(X(q.CPoint(j).x),Y(q.CPoint(j).y)) for j in range(q.PointCount())])
        if len(P)>2: r.append(Polygon(P,H).buffer(0))
    return unary_union(r) if r else Polygon()
def pshape(p,l,m=0): ps=K.SHAPE_POLY_SET(); p.TransformShapeToPolygon(ps,l,K.FromMM(m),K.FromMM(.005),K.ERROR_INSIDE); return poly(ps)
R={}; fail=[]
def chk(k,got,exp,ok=None):
    ok=(got==exp) if ok is None else ok; R[k]=dict(beklenen=exp,elde=got,durum='GECTI' if ok else 'KALDI')
    if not ok: fail.append(k)
def wcsv(n,h,r):
    with open(os.path.join(OUT,n),'w',encoding='utf-8-sig',newline='') as f: w=csv.writer(f,delimiter=';'); w.writerow(h); w.writerows(r)
# ---------- 1) bakir dugumleri ----------
nodes=[]  # (katman, geometri, net, tur, nesne)
link=[]   # delikle katmanlar arasi birlesim
def add(l,g,n,t,o): nodes.append((l,g,n,t,o)); return len(nodes)-1
pads=[(fp,p) for fp in b.GetFootprints() for p in fp.Pads()]; padn={}
for i,(fp,p) in enumerate(pads):
    ids=[add(l,pshape(p,l),p.GetNetname(),'pad',i) for l in CU if p.IsOnLayer(l) and p.GetAttribute()!=K.PAD_ATTRIB_NPTH]; padn[i]=ids; link.append(ids)
trk=[t for t in b.GetTracks()]; vias=[t for t in trk if t.Type()==K.PCB_VIA_T]; segs=[t for t in trk if t.Type()!=K.PCB_VIA_T]; vian={}; segn={}
for i,v in enumerate(vias): ids=[add(l,Point(X(v.GetPosition().x),Y(v.GetPosition().y)).buffer(v.GetWidth(l)/2e6,16),v.GetNetname(),'via',i) for l in CU]; vian[i]=ids; link.append(ids)
for i,t in enumerate(segs): s,e=t.GetStart(),t.GetEnd(); segn[i]=add(t.GetLayer(),LineString([(X(s.x),Y(s.y)),(X(e.x),Y(e.y))]).buffer(t.GetWidth()/2e6,8),t.GetNetname(),'iz',i)
zarea=collections.defaultdict(float)
for i in range(b.GetAreaCount()):
    z=b.GetArea(i)
    if z.GetIsRuleArea(): continue
    for l in CU:
        if z.IsOnLayer(l):
            g=poly(z.GetFilledPolysList(l))
            for q in getattr(g,'geoms',[g]):
                if not q.is_empty: add(l,q,z.GetNetname(),'dolgu',i); zarea[(z.GetNetname(),NM[l])]+=q.area
par=list(range(len(nodes)))
def f_(a):
    while par[a]!=a: par[a]=par[par[a]]; a=par[a]
    return a
un=lambda a,b_: par.__setitem__(f_(a),f_(b_))
for ids in link:
    for q in ids[1:]: un(ids[0],q)
short=[]
for l in CU:
    I=[i for i,n in enumerate(nodes) if n[0]==l]; T=STRtree([nodes[i][1] for i in I]); 
    for a,i in enumerate(I):
        for c in T.query(nodes[i][1],predicate='intersects'):
            j=I[c]
            if j<=i: continue
            if nodes[i][1].intersection(nodes[j][1]).area<1e-4: continue
            if nodes[i][2]!=nodes[j][2]: short.append((NM[l],nodes[i][2],nodes[j][2]))
            else: un(i,j)
chk('farkli_netler_arasi_temas',len(short),0)
if short: R['farkli_netler_arasi_temas']['ayrinti']=short[:6]
net=collections.defaultdict(set)
for i,n in enumerate(nodes):
    if n[3]=='pad' and n[2]: net[n[2]].add(f_(i))
opn={n:len(c) for n,c in net.items() if len(c)>1 and not n.startswith('unconnected')}
chk('fiziksel_kopuk_net',len(opn),0); 
if opn: R['fiziksel_kopuk_net']['ayrinti']=opn
isl=sum(1 for i,n in enumerate(nodes) if n[3]=='dolgu' and not any(f_(i)==f_(q) for ids in padn.values() for q in ids[:1])); chk('padsiz_dolgu_adasi',isl,0)
# ---------- 2) GND padleri ----------
root=collections.Counter(f_(ids[0]) for i,ids in padn.items() if ids and pads[i][1].GetNetname()=='GND').most_common(1)[0][0]
L2=[(i,n) for i,n in enumerate(nodes) if n[0]==K.In1_Cu and n[2]=='GND' and n[3]=='dolgu']; L2m=max(L2,key=lambda q:q[1][1].area); gv=[Point(X(v.GetPosition().x),Y(v.GetPosition().y)) for v in vias if v.GetNetname()=='GND']+[Point(X(p.GetPosition().x),Y(p.GetPosition().y)) for fp,p in pads if p.GetNetname()=='GND' and p.GetDrillSizeX() and p.GetProperty()!=K.PAD_PROP_CASTELLATED]
rows=[];okg=0;sub=collections.Counter()
for i,(fp,p) in enumerate(pads):
    if p.GetNetname()!='GND': continue
    r=fp.GetReference(); k=(r,p.GetNumber()); sub[k]+=1; c=Point(X(p.GetPosition().x),Y(p.GetPosition().y)); con=f_(padn[i][0])==root; cast=p.GetProperty()==K.PAD_PROP_CASTELLATED
    l=K.F_Cu if p.IsOnLayer(K.F_Cu) else K.B_Cu; g=pshape(p,l); per=g.exterior
    zs=[n[1] for n in nodes if n[0]==l and n[2]=='GND' and n[3]=='dolgu' and n[1].intersects(g)]; z=unary_union(zs) if zs else Polygon()
    touch=per.buffer(.02).intersection(z).area/.04 if not z.is_empty else 0; tw=sum(t.GetWidth()/1e6 for j,t in enumerate(segs) if t.GetNetname()=='GND' and nodes[segn[j]][1].intersects(g) and t.GetLayer()==l)
    kes=min(per.length,touch) or tw; d=0 if p.GetDrillSizeX() and not cast else min(c.distance(q) for q in gv)
    ok=con and kes>=.4; okg+=ok
    rows.append([r,p.GetNumber(),sub[k],c.x,c.y,NM[l] if not p.GetDrillSizeX() else 'tum katmanlar','yarim delik' if cast else 'PTH' if p.GetDrillSizeX() else 'SMD','Solid/Full' if touch>.3*per.length else ('dolgu+iz' if touch>.4 else 'iz'),'ana GND' if con else 'AYRIK',round(d,2),round(kes,2),'GECTI' if ok else 'KALDI'])
wcsv('GND_PAD_AUDIT.csv',['Ref','Pad','Alt pad','X mm','Y mm','Katman','Temas turu','Bolge baglantisi','Bagli bilesen','L2 GND gecisine merkez uzakligi mm','Kritik baglanti kesiti mm','Sonuc'],rows)
chk('GND_pad_bagli',f'{okg}/{len(rows)}',f'{len(rows)}/{len(rows)}'); R['GND_pad_sayisi']=dict(elde=len(rows),durum='BILGI')
A=(bb.GetWidth()/1e6-.05)*(bb.GetHeight()/1e6-.05); R['GND_alan_yuzdesi']=dict(elde={k[1]:round(100*v/A,1) for k,v in zarea.items() if k[0]=='GND'},durum='BILGI')
# ---------- 3) pin sozlesmesi: tam delik <-> yarim delik <-> WROOM ----------
con=list(csv.DictReader(open(ROOT+'/Documentation/source/pin_contract_v2.csv',encoding='utf8'))); comp=lambda i:f_(padn[i][0]); P=collections.defaultdict(list)
for i,(fp,p) in enumerate(pads): P[(fp.GetReference(),p.GetNumber())].append(i)
sysc=comp(next(i for i in P[('D4','1')])); eq=0;gp=set();e36=[]; prs=[]
for q in con:
    for j in('J1','J2'):
        n=str(int(q['Sira'])); I=P[(j,n)]; th=[i for i in I if pads[i][1].GetProperty()!=K.PAD_PROP_CASTELLATED]; ca=[i for i in I if pads[i][1].GetProperty()==K.PAD_PROP_CASTELLATED]; w=q[j+'_WROOM_Pad']; nm=q[j+'_Net']
        good=len(th)==1 and len(ca)==1 and comp(th[0])==comp(ca[0]) and abs(Y(pads[th[0]][1].GetPosition().y)-Y(pads[ca[0]][1].GetPosition().y))<.001
        tgt=[sysc] if w=='SYS_5V' else [comp(i) for z in w.split('+') for i in P[('U1',z)]]
        good=good and all(t==comp(th[0]) for t in tgt); eq+=good
        if not good: e36.append(f'{j}.{n}')
        if nm.startswith('GPIO'): gp.add(nm)
        prs.append([j,q['Sira'],nm,X(pads[th[0]][1].GetPosition().x),X(pads[ca[0]][1].GetPosition().x),Y(pads[ca[0]][1].GetPosition().y),w,'GECTI' if good else 'KALDI'])
wcsv('CASTELLATION_MATCH.csv',['Baslik','Sira','Islev','Tam delik X','Yarim delik X','Y','WROOM pad','Sonuc'],prs)
chk('tam_yarim_WROOM_eslesme',f'{eq}/36','36/36'); chk('farkli_GPIO',len(gp),31); chk('USB_D-_pad13',comp(P[('U1','13')][0])==comp(P[('R3','2')][0]) and comp(P[('R3','1')][0])==comp(P[('J3','A7')][0])==comp(P[('J3','B7')][0]),True); chk('USB_D+_pad14',comp(P[('U1','14')][0])==comp(P[('R4','2')][0]) and comp(P[('R4','1')][0])==comp(P[('J3','A6')][0])==comp(P[('J3','B6')][0]),True)
pn=lambda r,n:pads[P[(r,n)][0]][1].GetNetname(); NN=lambda s:{'3V3':'+3V3','5V':'SYS_5V','GND':'GND'}.get(s,'/'+s)
ad=[f'{r}.{n}={pn(r,n)}' for r,n,w in [('U1','13','/USB_D_N'),('U1','14','/USB_D_P'),('R3','2','/USB_D_N'),('R4','2','/USB_D_P'),('R3','1','/USB_CONN_N'),('R4','1','/USB_CONN_P'),('J3','A7','/USB_CONN_N'),('J3','B7','/USB_CONN_N'),('J3','A6','/USB_CONN_P'),('J3','B6','/USB_CONN_P'),('U1','2','+3V3'),('U1','3','/EN')]+[(j,str(int(q['Sira'])),NN(q[j+'_Net'])) for q in con for j in('J1','J2')]+[('U1',z,NN(q[j+'_Net'])) for q in con for j in('J1','J2') if q[j+'_WROOM_Pad']!='SYS_5V' for z in q[j+'_WROOM_Pad'].split('+')] if pn(r,n)!=w]
chk('net_adi_sozlesmesi',len(ad),0)
if ad: R['net_adi_sozlesmesi']['ayrinti']=ad[:6]
nc=[n for n in('21','22') if not pn('U1',n).startswith('unconnected')]; chk('U1_pad21_22_bilincli_NC',len(nc),0); chk('U1_pad_1_41_tam',all((('U1',str(n)) in P) for n in range(1,42)),True)
chk('CC1_CC2_ayri',comp(P[('J3','A5')][0])!=comp(P[('J3','B5')][0]),True)
if e36: R['tam_yarim_WROOM_eslesme']['ayrinti']=e36
near=sorted(set(comp(i) for (r,n),I in P.items() if r in('J1','J2') for i in I)); chk('baslikta_farkli_bakir_agi',len(near),35)
# ---------- 3b) Li-Po yolu ve kutup yazisi ----------
cc=lambda r,n:comp(P[(r,n)][0]); chk('pil_yolu_J4_Q1_Q2_U3',cc('J4','1')==cc('Q1','3') and cc('Q1','2')==cc('Q2','3')==cc('U3','5')==cc('C9','1') and cc('J4','1')!=cc('Q1','2') and cc('J4','2')==root==cc('Q1','1'),True)
chk('guc_yolu_D7_Q2_U2_RGB',cc('D7','2')==sysc==cc('Q2','1')==cc('U3','8') and cc('D7','1')==cc('Q2','2')==cc('U2','6')==cc('U2','7')==cc('C1','1')==cc('D8','1') and cc('D7','1') not in(sysc,cc('Q1','2')) and cc('U3','4')==cc('D4','2')==cc('F1','2'),True)
chk('RGB_GPIO21',cc('U1','23')==cc('R13','1') and cc('R13','2')==cc('D8','4'),True)
pol=[]
for L,fy in((K.B_SilkS,'B'),):
    for s_,n_ in(('+','1'),('-','2')):
        t=[o for o in b.GetDrawings() if o.Type()==K.PCB_TEXT_T and o.GetLayer()==L and o.GetText()==s_]; q=[(abs(X(p.GetPosition().x)-X(t[0].GetPosition().x)),p.GetNumber()) for fp,p in pads if fp.GetReference()=='J4' and p.GetNumber() in('1','2')] if len(t)==1 else [(9,'?')]; pol.append(min(q)[1]==n_)
chk('pil_kutup_yazisi',pol,[True]*2)
# ---------- 3c) bakirsiz alan: butun netlerin bakirindan 0.22 mm uzakta, kenardan 0.35 mm iceride kalan bosluk ----------
bp=K.SHAPE_POLY_SET(); b.GetBoardPolygonOutlines(bp,False); brd=poly(bp).buffer(-.35); keep=unary_union([poly(b.GetArea(i).Outline()) for i in range(b.GetAreaCount()) if b.GetArea(i).GetIsRuleArea()]).buffer(.3); npt=unary_union([Point(X(p.GetPosition().x),Y(p.GetPosition().y)).buffer(p.GetDrillSizeX()/2e6+.25) for fp,p in pads if p.GetAttribute()==K.PAD_ATTRIB_NPTH])
for L in(K.F_Cu,K.B_Cu):
    em=brd.difference(unary_union([n[1] for n in nodes if n[0]==L]).buffer(.22)).difference(unary_union([keep,npt])).buffer(-.05).buffer(.05); g=sorted((round(q.area,2) for q in getattr(em,'geoms',[em])),reverse=True); chk(f'bakirsiz_en_buyuk_alan_mm2_{NM[L]}',g[0] if g else 0,'<=1.5',not g or g[0]<=1.5); R[f'bakirsiz_toplam_mm2_{NM[L]}']=dict(elde=round(sum(g),2),durum='BILGI')
# ---------- 4) gecisler ----------
PW={'+3V3','SYS_5V','/USB_VBUS','/VBUS_F','/VSYS','/VBAT','/BAT_IN'}; why=collections.defaultdict(lambda:'')
for q in con:
    for j in('J1','J2'):
        if q[j+'_Net'].startswith('GPIO'): why['/'+q[j+'_Net']]='modul-baslik kanali 2.45 mm ve pin adlari orada; bu sinyal L3 ic katmanda, on ve arka yuz GND kalir'
why['/EN']='J1-02 ile R5/C5/SW1 arasi L3'; why['/GPIO0']='SW2/R6 ile J2-15 arasi L3'; why['/GPIO21']='RGB verisi: modul pad 23 -> R13, L3'; why['/CHG']='U3 -> D6, L3'; why['/GPIO4']='J1-03 ile R8/D3 arasi L3'
usb=[nodes[segn[i]][1] for i,t in enumerate(segs) if t.GetNetname().startswith(('/USB_CONN','/USB_D_'))]; ld=unary_union([pshape(p,K.F_Cu) for fp,p in pads if fp.GetReference()=='U2']); vr=[]; vc=collections.Counter()
for v in vias:
    x,y=X(v.GetPosition().x),Y(v.GetPosition().y); n=v.GetNetname(); q=Point(x,y)
    c='guc' if n in PW else 'sinyal' if n!='GND' else 'U2/C7 GND' if q.distance(ld)<1.6 and 27<y<33 else 'donus (USB ESD)' if q.distance(Point(0,41.6))<.1 else 'GND dikis'
    vc[c]+=1; vr.append([n,c,x,y,v.GetWidth(K.F_Cu)/1e6,v.GetDrill()/1e6,why.get(n,'') if c=='sinyal' else ''])
ep=[(fp,p) for fp,p in pads if fp.GetReference()=='U1' and p.GetNumber()=='41' and p.GetDrillSizeX()]
for fp,p in ep: vr.append(['GND','EPAD termal (footprint delikli pad)',X(p.GetPosition().x),Y(p.GetPosition().y),p.GetSizeX()/1e6,p.GetDrillSizeX()/1e6,''])
wcsv('VIA_AUDIT.csv',['Net','Sinif','X mm','Y mm','Pad mm','Delik mm','Sinyal gecisi gerekcesi'],vr); R['gecis_sayilari']=dict(elde={**vc,'EPAD termal':len(ep),'CAD via toplami':len(vias)},durum='BILGI')
chk('gerekcesiz_sinyal_gecisi',sum(1 for q in vr if q[1]=='sinyal' and not q[6]),0); chk('USB_hat_gecisi',sum(1 for v in vias if v.GetNetname().startswith(('/USB_CONN','/USB_D_'))),0)
# ---------- 5) net yollari ----------
nr=[];dang=0
ends=collections.defaultdict(list)
for i,t in enumerate(segs):
    for e in(t.GetStart(),t.GetEnd()):
        q=Point(X(e.x),Y(e.y)); hit=any(j!=segn[i] and nodes[j][0]==t.GetLayer() and nodes[j][2]==t.GetNetname() and nodes[j][1].distance(q)<1e-3 for j in range(len(nodes)))
        if not hit: dang+=1; ends[t.GetNetname()].append((q.x,q.y))
chk('acik_iz_ucu',dang,0)
if dang: R['acik_iz_ucu']['ayrinti']=dict(ends)
gnd2=L2m[1][1]
for n in sorted(net):
    if n.startswith('unconnected'): continue
    S=[t for t in segs if t.GetNetname()==n]; pp=[f'{fp.GetReference()}.{p.GetNumber()}' for fp,p in pads if p.GetNetname()==n]; w=sorted({round(t.GetWidth()/1e6,3) for t in S}); L=sum(t.GetLength() for t in S)/1e6; z=[k[1] for k in zarea if k[0]==n]; lays=sorted({NM[t.GetLayer()] for t in S}|set(z))
    top=[nodes[segn[i]][1] for i,t in enumerate(segs) if t.GetNetname()==n and t.GetLayer()==K.F_Cu]; off=round(sum(g.difference(gnd2.buffer(.01)).area for g in top),3) if top else 0
    nr.append([n,' '.join(pp) if len(pp)<14 else f'{len(pp)} pad: '+' '.join(pp[:8])+' ...',len(pp),'+'.join(lays),'/'.join(map(str,w)) or '-',min(w) if w else 'dolgu',round(L,2) if L else 'yalniz dolgu/pad',sum(1 for v in vias if v.GetNetname()==n),'F.Cu->L2 GND; B.Cu->L3 3V3' if 'B.Cu' in lays else 'L2 GND',off,len(ends[n]),'BAGLI' if len(net[n])==1 else 'KOPUK'])
wcsv('NET_ROUTE_AUDIT.csv',['Net','Padler','Pad sayisi','Katmanlar','Iz genislikleri mm','En dar iz mm','Toplam iz mm','Gecis','Yakin referans','F.Cu izinin L2 GND disinda kalan alani mm2','Acik uc','Sonuc'],nr)
# ---------- 6) USB ----------
def plen(n): return round(sum(t.GetLength() for t in segs if t.GetNetname()==n)/1e6,2)
st=[t for t in segs if t.GetNetname().startswith(('/USB_CONN','/USB_D_'))]; ug=unary_union(usb); gap=unary_union([nodes[segn[i]][1] for i,t in enumerate(segs) if t.GetNetname()=='/USB_CONN_N']).distance(unary_union([nodes[segn[i]][1] for i,t in enumerate(segs) if t.GetNetname()=='/USB_CONN_P']))
cN,cP=plen('/USB_CONN_N')-3.2,plen('/USB_CONN_P')-round(.85+.15*2**.5+.75,3); dN,dP=plen('/USB_D_N'),plen('/USB_D_P'); Rl=1.65
chk('USB_altinda_GND_boslugu_mm2',round(ug.difference(gnd2.buffer(.01)).area,3),'<=0.05',ug.difference(gnd2.buffer(.01)).area<=.05); chk('USB_katmani',sorted({NM[t.GetLayer()] for t in st}),['F.Cu'])
open(os.path.join(OUT,'USB_PAIR_REPORT.md'),'w',encoding='utf8').write(f"""# USB cifti raporu

Yontem: kaydedilmis PCB'deki iz parcalarinin toplami. Empedans HESAPTIR, olcum degildir.

| Kisim | D- | D+ | Fark |
|---|---|---|---|
| Soket -> seri direnc (soketteki A/B koprusu haric) | {cN:.2f} mm | {cP:.2f} mm | {abs(cN-cP):.2f} mm |
| Seri direnc govdesi (pad merkezleri arasi) | {Rl} mm | {Rl} mm | 0 |
| Seri direnc -> U1 pad 13/14 | {dN:.2f} mm | {dP:.2f} mm | {abs(dN-dP):.2f} mm |
| **Uctan uca** | **{cN+Rl+dN:.2f} mm** | **{cP+Rl+dP:.2f} mm** | **{abs(cN+dN-cP-dP):.2f} mm** |

- Gecis: 0. Katman: yalniz F.Cu. Referans: L2 GND; cift altinda GND boslugu {ug.difference(gnd2.buffer(.01)).area:.3f} mm2.
- Iz 0.22 mm, en kucuk D-/D+ araligi {gap:.3f} mm. Eslenmeyen kisim: ESD (1.9 mm pad araligi) ile seri direncten U1'e kadar.
- Hesap (tools/usb_z.py 2B sonlu fark cozucu, JLC04101H-7628: h=0.2104 mm, er=4.4, 35 um, yan GND 0.20 mm): 0.22/0.15 mm icin 89.2 ohm; hedef 90 ohm +-%10. Uretici empedans kontroluyle dogrulanmali.
- Uzunluk farki {abs(cN+dN-cP-dP):.2f} mm, yaklasik {abs(cN+dN-cP-dP)*6.5:.0f} ps. USB Full Speed bit suresi 83 ns; duzeltme kivrimi eklenmedi.
""")
R['USB_uzunluk']=dict(elde=dict(Dn=round(cN+Rl+dN,2),Dp=round(cP+Rl+dP,2),fark=round(abs(cN+dN-cP-dP),2)),durum='BILGI')
json.dump(dict(pcb=os.path.basename(PCB),sonuc='GECTI' if not fail else 'KALDI',kalan=fail,kontroller=R),open(os.path.join(OUT,'audit.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1)
for k,v in R.items(): print(v['durum'],k,v['elde'],v.get('ayrinti',''))
sys.exit(bool(fail))
