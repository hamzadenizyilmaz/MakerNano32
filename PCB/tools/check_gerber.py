"""Uretim dosyalarini KiCad kodu kullanmadan okuyup denetler (gerber_lib)."""
import re,glob,os,sys,math,shapely
from shapely.geometry import Point,LineString,Polygon,box
from shapely.ops import unary_union
from gerber_lib import load,drills
from build_lib import GEO
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G=(sys.argv[1] if len(sys.argv)>1 else R+'/Manufacturing')+'/'
bad=0
def say(ok,m):
    global bad; bad+=not ok; print('GECTI ' if ok else 'KALDI ',m)
F=lambda s: [q for d in('Gerber/','Drill/') for q in glob.glob(G+d+'*'+s+'*') if not q.endswith('.pdf')][0]
ed=unary_union([s for s,*_ in load(F('Edge_Cuts'))]); b=ed.bounds; w,h=b[2]-b[0]-.05,b[3]-b[1]-.05; say(abs(w-GEO['W'])<.01 and abs(h-GEO['H'])<.01,f'kart dis olcusu {w:.3f} x {h:.3f} mm'); say(ed.geom_type=='Polygon' and len(ed.interiors)==1,'dis hat tek ve kapali')
board=Polygon(ed.interiors[0])
pth=drills(F('-PTH.drl')); np=drills(F('-NPTH.drl')); say(len(np)==2,f'PTH {len(pth)} (yuva {sum(1 for q in pth if q[3] is not None)}), NPTH {len(np)}'); half=[q for q in pth if q[3] is None and board.exterior.distance(Point(q[1],q[2]))<.03]; full=[q for q in pth if q[3] is None and abs(q[0]-GEO['PTH_HOLE'])<.01]
say(len(half)==36 and all(abs(q[0]-GEO['CAST_HOLE'])<.01 for q in half),f'kenar ekseninde kaplamali yarim delik {len(half)} adet, cap {sorted(set(q[0] for q in half))}'); say(len(full)==36,f'header tam deligi {len(full)}')
say(all(min(abs(f_[2]-q[2]) for f_ in full if (f_[1]-q[1])**2<9)<.001 for q in half),'her yarim delik kendi tam deligiyle ayni Y ekseninde')
say(min(Point(a[1],a[2]).distance(Point(c[1],c[2]))-GEO['CAST_HOLE'] for a in half for c in half if a is not c)>=.6,'yarim delikler arasi kenar-kenar >= 0.60 mm')
ky=min(min(q[2]-board.bounds[1],board.bounds[3]-q[2]) for q in half)-GEO['CAST_HOLE']/2; say(ky>=1.0,f'yarim delik kenari - kart kosesi {ky:.2f} mm (>= 1.0)')
cr=min(min(q[2]-board.bounds[1],board.bounds[3]-q[2]) for q in half)-GEO['CAST_Y']/2; say(cr>=.999,f'yarim delik pad bakiri - kart kosesi {cr:.2f} mm (>= 1.0)')
say(min(abs(f_[1]-q[1]) for f_ in full for q in half if abs(f_[2]-q[2])<.01 and abs(f_[1]-q[1])<5)-(GEO['CAST_HOLE']+GEO['PTH_HOLE'])/2>=.5,'tam delik - yarim delik duvar araligi >= 0.50 mm')
CB=unary_union([box(q[1]-.6,q[2]-.6,q[1]+.6,q[2]+.6) for q in half])
say(min(q[0] for q in pth)>=.3,f'en kucuk delik {min(q[0] for q in pth)} mm')
hole=lambda q: (LineString([(q[1],q[2]),(q[3],q[4])]) if q[3] is not None else Point(q[1],q[2])).buffer(q[0]/2,16)
for L in('F_Cu','In1_Cu','In2_Cu','B_Cu'):
    it=load(F(L)); by={}
    for s,n,k,d in it:
        assert d,'acik kutup'; by.setdefault(n,[]).append(s)
    U={n:unary_union(v) for n,v in by.items()}; ns=[n for n in U if n]; mn=(9,'','')
    tr=shapely.STRtree([U[n] for n in ns])
    for i,n in enumerate(ns):
        for j in tr.query(U[n].buffer(.3)):
            if j>i: d=U[n].distance(U[ns[j]]); mn=min(mn,(d,n,ns[j]))
    say(mn[0]>=.149,f'{L}: {len(ns)} net, en kucuk net araligi {mn[0]:.3f} mm ({mn[1]} / {mn[2]})')
    A=unary_union(list(U.values())); AA=A.difference(CB); ew=board.exterior.distance(AA); say(ew>=.299 and board.contains(AA),f'{L}: bakir-kenar {ew:.3f} mm')
    if L in('F_Cu','B_Cu'): m=sum(1 for q in pth if not A.buffer(.001).contains(hole(q).buffer(.095))); say(m==0,f'{L}: halka < 0.095 mm olan PTH sayisi {m}')
    say(all(A.distance(hole(q))>=.189 for q in np),f'{L}: NPTH-bakir en az {min(A.distance(hole(q)) for q in np):.3f} mm')
    if L=='In1_Cu':
        g=U['GND']; g=max(getattr(g,'geoms',[g]),key=lambda q:q.area); say(set(ns)<={'GND'} or len(ns)<80,f'In1 GND alan orani {g.area/board.area:.2f}')
        f=[LineString for _ in ()]; usb=unary_union([s for s,n,k,d in load(F('F_Cu')) if 'USB' in n and n[-2:] in('_N','_P') and k=='L']); say(usb.difference(g.buffer(.01)).area<.02,f'USB cifti altinda In1 GND bosluksuz (acikta {usb.difference(g.buffer(.01)).area:.3f} mm2)')
fm=[s for s,*_ in load(F('F_Mask'))]; tr=shapely.STRtree(fm); mb=9
for i,s in enumerate(fm):
    for j in tr.query(s.buffer(.25)):
        if j>i:
            d=s.distance(fm[j]); 
            if d>1e-6: mb=min(mb,d)
bp=load(F('B_Paste')); say(len(bp)==4,f'B.Paste yalniz J4: {len(bp)} aciklik')
print('BILGI  F.Mask en ince kopru %.3f mm; pasta aciklik sayisi %d'%(mb,len(load(F('F_Paste')))))
print('SONUC','GECTI' if not bad else f'{bad} KALDI'); sys.exit(bool(bad))
