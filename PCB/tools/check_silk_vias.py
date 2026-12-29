"""Serigrafi <-> gecis cakisma denetimi, iki yuz.
check_silk_vias.py <kart.kicad_pcb> <gerber dizini|-> <cikti.csv>   |   check_silk_vias.py --test
Her gecisin delik + bakir halka + maske izdusumu, tented olsa da, her iki yuzde sayilir. Yazinin hem murekkebi hem donmus dis kutusu denetlenir."""
import sys,os,csv,glob,json,math
from shapely.geometry import Point,Polygon,box,LineString
from shapely.ops import unary_union
from shapely import affinity
MIN_VIA=.20; MIN_PAD=.15
class Eksik(Exception): pass
def judge(face,items,vias,pads):
    """items: (ad,tur,murekkep,kutu) ; vias: (ad,x,y,cap) ; pads: (ad,geom). Donus: satirlar, via ihlali, bosluk ihlali, en kucuk"""
    if not items: raise Eksik(f'{face}: serigrafi bos')
    if not vias: raise Eksik(f'{face}: gecis listesi bos')
    rows=[];ov=gapv=padv=0;mn=(9e9,'','')
    for n,t,ink,bx in items:
        area=unary_union([ink,bx]) if bx is not None else ink
        c=min(((area.distance(Point(x,y).buffer(d/2,32)),area.intersects(Point(x,y).buffer(d/2,32)),v,x,y,d) for v,x,y,d in vias),key=lambda q:(not q[1],q[0]))
        s='CAKISMA' if c[1] else 'BOSLUK<%.2f'%MIN_VIA if c[0]<MIN_VIA-1e-4 else 'GECTI'; ov+=c[1]; gapv+=s.startswith('BOSLUK'); d=-1 if c[1] else c[0]
        if d<mn[0]: mn=(d,n,c[2])
        pd=min(((ink.distance(g),pn) for pn,g in pads),default=(9,'')); ps='GECTI' if pd[0]>=MIN_PAD-2e-3 else 'KALDI'; padv+=ps!='GECTI'
        rows.append([face,n,t,round(area.centroid.x,3),round(area.centroid.y,3),c[2],round(c[3],3),round(c[4],3),c[5],round(max(d,0),3),s,pd[1],round(pd[0],3),ps])
    return rows,ov,gapv,padv,mn
def source(pcb):
    import pcbnew as K
    b=K.LoadBoard(pcb); bb=b.GetBoardEdgesBoundingBox(); OX=(bb.GetLeft()+bb.GetRight())/2e6; OY=bb.GetTop()/1e6+.025
    def P(ps):
        r=lambda o:[(o.CPoint(j).x/1e6-OX,o.CPoint(j).y/1e6-OY) for j in range(o.PointCount())]
        return unary_union([Polygon(r(ps.Outline(i)),[r(ps.Hole(i,h)) for h in range(ps.HoleCount(i))]).buffer(0) for i in range(ps.OutlineCount())])
    ER=K.ERROR_INSIDE; e=K.FromMM(.005); out={}; vias=[(t.GetNetname()+'@%.2f,%.2f'%(t.GetPosition().x/1e6-OX,t.GetPosition().y/1e6-OY),t.GetPosition().x/1e6-OX,t.GetPosition().y/1e6-OY,t.GetWidth(K.F_Cu)/1e6) for t in b.GetTracks() if t.Type()==K.PCB_VIA_T]
    for fp in b.GetFootprints():
        for p in fp.Pads():
            if (fp.GetReference(),p.GetNumber()) in(('U1','41'),('U3','9')) and p.GetDrillSizeX(): vias.append(('EPAD@%.2f,%.2f'%(p.GetPosition().x/1e6-OX,p.GetPosition().y/1e6-OY),p.GetPosition().x/1e6-OX,p.GetPosition().y/1e6-OY,p.GetSizeX()/1e6))
    for face,L,M in(('F',K.F_SilkS,K.F_Mask),('B',K.B_SilkS,K.B_Mask)):
        it=[]
        def text(o,n): ps=K.SHAPE_POLY_SET(); o.TransformTextToPolySet(ps,0,e,ER); g=P(ps); it.append((n,'yazi',g,g.minimum_rotated_rectangle))
        def shape(o,n):
            if o.Type() in(K.PCB_TEXT_T,K.PCB_FIELD_T): text(o,n+':'+o.GetShownText(False)); return
            ps=K.SHAPE_POLY_SET(); o.TransformShapeToPolygon(ps,L,0,e,ER); it.append((n+':cizgi','cizgi',P(ps),None))
        for o in b.GetDrawings():
            if o.GetLayer()==L: text(o,o.GetText()) if o.Type()==K.PCB_TEXT_T else shape(o,'kart')
        for fp in b.GetFootprints():
            for o in fp.GraphicalItems():
                if o.GetLayer()==L: shape(o,fp.GetReference())
            for o in fp.GetFields():
                if o.GetLayer()==L and o.IsVisible(): text(o,fp.GetReference()+':'+o.GetShownText(False))
        pads=[]
        for fp in b.GetFootprints():
            for p in fp.Pads():
                if p.IsOnLayer(M) or p.GetAttribute()==K.PAD_ATTRIB_NPTH: ps=K.SHAPE_POLY_SET(); p.TransformShapeToPolygon(ps,K.F_Cu if L==K.F_SilkS else K.B_Cu,0,e,ER); g=P(ps); pads.append((fp.GetReference()+'.'+p.GetNumber(),g if not g.is_empty else Point(p.GetPosition().x/1e6-OX,p.GetPosition().y/1e6-OY).buffer(p.GetDrillSizeX()/2e6)))
        out[face]=(it,vias,pads)
    return out,(OX,OY)
def gerber(gd,off):
    from gerber_lib import load,drills
    F=lambda s:([q for d in('.','Gerber','Drill') for q in glob.glob(os.path.join(gd,d,'*'+s))] or [None])[0]; OX,OY=off
    for s in('F_Silkscreen.gbr','B_Silkscreen.gbr','F_Cu.gbr','B_Cu.gbr','F_Mask.gbr','B_Mask.gbr','-PTH.drl'):
        if not F(s): raise Eksik('Gerber eksik: '+s)
    T=lambda g: affinity.affine_transform(g,[1,0,0,-1,-OX,-OY]); H=[q for q in drills(F('-PTH.drl')) if q[3] is None and q[0]<=.35]; out={}
    for face in 'FB':
        cu=[(g,g.centroid) for g,n,k,d in load(F(face+'_Cu.gbr')) if k=='F']; vias=[]
        for c,x,y,_,_ in H:
            r=[g for g,q in cu if q.distance(Point(x,y))<.01]; d=max([max(g.bounds[2]-g.bounds[0],g.bounds[3]-g.bounds[1]) for g in r],default=0)
            if not d: raise Eksik(f'gecis halkasi yok {x},{y}')
            vias.append((f'delik@{x-OX:.2f},{-y-OY:.2f}',x-OX,-y-OY,round(d,3)))
        L=load(F(face+'_Silkscreen.gbr')); u=T(unary_union([g for g,n,k,d in L if d]).difference(unary_union([g for g,n,k,d in L if not d]))); its=[(f'gerber#{i}','murekkep',g,None) for i,g in enumerate(getattr(u,'geoms',[u])) if not g.is_empty]
        out[face]=(its,vias,[('maske#%d'%i,T(g)) for i,(g,*_) in enumerate(load(F(face+'_Mask.gbr')))],u)
    return out
def expected():
    from build_lib import pinmap
    return {(j,n):{'+3V3':'3V3','SYS_5V':'5V'}.get(v,v.replace('GPIO','')) for (j,n),v in pinmap().items()}
def run(pcb,gd,csvf):
    src,off=source(pcb); rows=[]; S={}; miss=0
    from build_lib import GEO
    G=gerber(gd,off) if gd!='-' else None
    for f in 'FB':
        it,vi,pa=src[f]; r,ov,gp,pv,mn=judge(f,it,vi,pa); rows+=[['kaynak']+q for q in r]; S[f]=dict(cakisma=ov,bosluk_ihlali=gp,pad_ihlali=pv,en_yakin_mm=round(mn[0],3),en_yakin=[mn[1],mn[2]],yazi=sum(1 for q in it if q[1]=='yazi'))
        # rev1.2: 36 pin etiketi iki yuzde de olmali
        ok=0
        for (j,n),c in expected().items():
            y=GEO['Y1']+GEO['PITCH']*(n-1); s=-1 if j=='J1' else 1; near=[q for q in it if q[1]=='yazi' and abs(q[2].envelope.centroid.y-y)<.35 and 9.2<q[2].centroid.x*s<11.9]
            good=[q[0] for q in near]==[c]
            if good and G: good=all(q[2].intersection(G[f][3]).area/q[2].area>.97 for q in near)
            ok+=good
            if not good: rows.append(['etiket',f,f'{j}.{n} {c}','EKSIK/YANLIS','','','','','','','','KALDI','','',''])
        # gercek cizgi kalinligi: 0.12 mm'lik fircayla acinca murekkebin en cok %2'si kaybolmali
        ince=[q[0] for q in it if q[1]=='yazi' and q[2].difference(q[2].buffer(-.06,join_style=2).buffer(.063,join_style=2)).area>.02*q[2].area]; S[f]['ince_cizgi']=len(ince); miss+=len(ince); rows+=[['kalinlik',f,n,'CIZGI<0.12','','','','','','','','KALDI','','',''] for n in ince]
        S[f]['etiket']=f'{ok}/36'; miss+=36-ok
        if G:
            r,ov2,gp2,pv2,mn2=judge(f,G[f][0],G[f][1],G[f][2]); rows+=[['gerber']+q for q in r]; S[f].update(gerber_cakisma=ov2,gerber_bosluk_ihlali=gp2,gerber_maske_ihlali=pv2,gerber_en_yakin_mm=round(mn2[0],3),gerber_gecis=len(G[f][1])); 
            if len(G[f][1])!=len(vi): raise Eksik(f'gecis sayisi farkli kaynak {len(vi)} gerber {len(G[f][1])}')
    with open(csvf,'w',encoding='utf-8-sig',newline='') as h: w=csv.writer(h,delimiter=';'); w.writerow(['Kaynak','Yuz','Oge','Tur','Oge X','Oge Y','En yakin gecis','Gecis X','Gecis Y','Gecis capi','Mesafe mm','Gecis sonucu','En yakin acik pad','Pad mesafesi mm','Pad sonucu']); w.writerows(rows)
    bad=sum(v for f in S.values() for k,v in f.items() if k.endswith(('cakisma','ihlali')))+miss
    return S,bad
def test():
    a=box(0,0,3,1); o=unary_union([box(0,0,.2,1),box(0,.8,1,1),box(.8,0,1,1),box(0,0,1,.2)]); far=[('v',9,9,.6)]; J=lambda ink,bx,v,p=[]:judge('T',[('y','yazi',ink,bx)],v,p)[1:4]; R=[]
    def t(n,c): R.append(c); print('GECTI' if c else 'KALDI',n)
    t('ustunde gecis (acik/tented ayni) yakalanir',J(a,a,[('v',1.5,.5,.6)])==(1,0,0)); t('harf ici boslukta gecis yakalanir',J(o,o.minimum_rotated_rectangle,[('v',.5,.5,.3)])[0]==1)
    t('0.10 mm bosluk yakalanir',J(a,a,[('v',3.4,.5,.6)])==(0,1,0)); t('0.25 mm bosluk gecer',J(a,a,[('v',3.55,.5,.6)])==(0,0,0)); r=affinity.rotate(a,30,origin=(0,0)); t('dondurulmus yazi: kutu kosesi cakisma sayilmaz',J(r,r.minimum_rotated_rectangle,[('v',.2,1.9,.6)])==(0,0,0)); t('dondurulmus yazi ustu yakalanir',J(r,r.minimum_rotated_rectangle,[('v',1.0,1.0,.6)])[0]==1)
    m=affinity.scale(a,-1,1,origin=(0,0)); t('aynalanmis arka yazi yakalanir',J(m,m,[('v',-1.5,.5,.6)])[0]==1); t('pad 0.05 mm yakalanir',J(a,a,far,[('p',box(3.05,0,4,1))])==(0,0,1))
    for n,i,v in(('bos serigrafi basarisiz doner',[],far),('bos gecis listesi basarisiz doner',[('y','yazi',a,a)],[])):
        try: judge('T',i,v,[]); t(n,False)
        except Eksik: t(n,True)
    try: gerber('yok_dizin',(0,0)); t('eksik Gerber basarisiz doner',False)
    except Eksik: t('eksik Gerber basarisiz doner',True)
    return all(R)
if __name__=='__main__':
    if sys.argv[1]=='--test': sys.exit(not test())
    try: S,bad=run(*sys.argv[1:4])
    except Eksik as e: print('CALISMADI',e); sys.exit(2)
    print(json.dumps(S,ensure_ascii=False,indent=1)); print('SILK_VIA_OVERLAP_F =',S['F']['cakisma']+S['F'].get('gerber_cakisma',0)); print('SILK_VIA_OVERLAP_B =',S['B']['cakisma']+S['B'].get('gerber_cakisma',0)); json.dump(S,open(sys.argv[3]+'.json','w',encoding='utf8'),ensure_ascii=False,indent=1); sys.exit(bool(bad))
