"""L3 (3V3) duzleminde komsu bosluklar arasi bakir genisligi: gecis/pad delikleri + yabanci bolge sinirlari. pcbnew kullanmaz."""
import sys,math,itertools
from sx import *
from shapely.geometry import Point,Polygon,LineString
t=parse(open(sys.argv[1],encoding='utf8').read()); H=[]; nn=lambda x:str(one(x,'net')[-1]) if one(x,'net') else ''
for v in find(t,'via'):
    if nn(v)!='+3V3': a=one(v,'at'); H.append((nn(v),Point(float(a[1])-100,float(a[2])-60).buffer(float(one(v,'size')[1])/2+.2)))
for f in find(t,'footprint'):
    A=one(f,'at'); r=math.radians(float(A[3]) if len(A)>3 else 0); X,Y=float(A[1])-100,float(A[2])-60
    for p in find(f,'pad'):
        if not one(p,'drill') or nn(p)=='+3V3': continue
        a=one(p,'at'); x,y=float(a[1]),float(a[2]); c=(X+x*math.cos(r)+y*math.sin(r),Y-x*math.sin(r)+y*math.cos(r)); w,h=map(float,one(p,'size')[1:3]); s=abs(h-w)/2; g=LineString([(c[0],c[1]-s),(c[0],c[1]+s)]).buffer(min(w,h)/2+.2) if s else Point(c).buffer(w/2+.2); H.append((nn(p) or 'NPTH',g))
for z in find(t,'zone'):
    if one(z,'layer') and one(z,'layer')[1]=='In2.Cu' and nn(z) not in('+3V3',''): H.append((nn(z)+' bolge',Polygon([(float(q[1])-100,float(q[2])-60) for q in find(one(one(z,'polygon'),'pts'),'xy')]).buffer(.2)))
n=0
for (a,g),(c,h) in itertools.combinations(H,2):
    d=g.distance(h)
    if 0<d<.15: n+=1; print(round(d,3),a,[round(v,2) for v in g.centroid.coords[0]],c,[round(v,2) for v in h.centroid.coords[0]])
print('dar aralik',n)
