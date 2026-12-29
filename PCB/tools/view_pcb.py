"""KiCad acmadan katman gorunumu: view_pcb.py kart cikti.png katman[,katman] [x1,y1,x2,y2]"""
import sys,math,zlib,warnings; warnings.filterwarnings('ignore'); import pymupdf as f
from sx import *
t=parse(open(sys.argv[1],encoding='utf8').read()); lays=sys.argv[3].split(','); Z=20; ox,oy=84.5,52
d=f.open(); p=d.new_page(width=31*Z,height=60*Z); P=lambda x,y:f.Point((float(x)-ox)*Z,(float(y)-oy)*Z); COL={'GND':(.82,.88,.82),'+3V3':(.98,.80,.75),'SYS_5V':(1,.85,.4),'/USB_VBUS':(1,.6,.9),'/VBUS_F':(.8,.7,1),'/SW':(.6,.8,1)}
net=lambda x:(lambda n:str(n[-1]) if n else '')(one(x,'net'))
def c(n): h=zlib.crc32(n.encode()); return tuple(.1+.6*((h>>(8*i))&255)/255 for i in range(3))
for lay in lays:
    for z in find(t,'zone'):
        for q in find(z,'filled_polygon'):
            if one(q,'layer')[1]==lay: p.draw_polyline([P(a[1],a[2]) for a in find(one(q,'pts'),'xy')],color=None,fill=COL.get(net(z),(.8,.8,1)),closePath=True)
    for s in find(t,'segment'):
        if one(s,'layer')[1]==lay: p.draw_line(P(*one(s,'start')[1:3]),P(*one(s,'end')[1:3]),color=c(net(s)),width=float(one(s,'width')[1])*Z,lineCap=1)
for v in find(t,'via'): r=float(one(v,'size')[1])/2; p.draw_circle(P(*one(v,'at')[1:3]),r*Z,color=None,fill=c(net(v)) if net(v)!='GND' else (.35,.55,.35)); p.draw_circle(P(*one(v,'at')[1:3]),.15*Z,color=None,fill=(1,1,1))
for fp in find(t,'footprint'):
    A=one(fp,'at'); fx,fy=float(A[1]),float(A[2]); r=math.radians(float(A[3]) if len(A)>3 else 0); T=lambda x,y:(fx+x*math.cos(r)+y*math.sin(r),fy-x*math.sin(r)+y*math.cos(r))
    ref=[q[2] for q in find(fp,'property') if q[1]=='Reference'][0]
    for q in find(fp,'pad'):
        a=one(q,'at'); X,Y=T(float(a[1]),float(a[2])); L=one(q,'layers')
        if not(set(lays)&set(L) or '*.Cu' in L): continue
        w,h=map(float,one(q,'size')[1:3]); ang=float(a[3]) if len(a)>3 else 0
        if round(ang)%180==90: w,h=h,w
        p.draw_rect(f.Rect(P(X-w/2,Y-h/2),P(X+w/2,Y+h/2)),color=(.4,.1,.1),fill=(.85,.5,.3),width=.4)
        if q[1]!='41': p.insert_text(P(X-w/2+.03,Y+.12),net(q).replace('GPIO','').replace('unconnected','nc').strip('/')[:8],fontsize=4.5)
    if 'F.Cu' in lays:
        for g in fp:
            if isinstance(g,list) and g[0] in('fp_line','fp_rect') and one(g,'layer')[1]=='F.CrtYd':
                s,e=one(g,'start'),one(g,'end'); a,b_=(float(s[1]),float(s[2])),(float(e[1]),float(e[2])); pts=[a,b_] if g[0]=='fp_line' else [a,(b_[0],a[1]),b_,(a[0],b_[1]),a]; p.draw_polyline([P(*T(*k)) for k in pts],color=(.9,.2,.9),width=.6)
        p.insert_text(P(fx-.3,fy+.15),ref,fontsize=8,color=(0,0,.8))
p.draw_rect(f.Rect(P(85.73,60),P(114.27,110.8)),color=(0,0,0),width=1)
if len(sys.argv)>4: a=[float(q) for q in sys.argv[4].split(',')]; p.get_pixmap(matrix=f.Matrix(2.6,2.6),clip=f.Rect(P(a[0]+100,a[1]+60),P(a[2]+100,a[3]+60))).save(sys.argv[2])
else: p.get_pixmap(matrix=f.Matrix(1.6,1.6)).save(sys.argv[2])
