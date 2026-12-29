"""Bakir dolgularinda dar bogaz arar: sinir noktalari birbirine < sinir, arada bakir var ve sinir boyunca uzaklar. necks.py kart [sinir]"""
import sys,numpy as np,pcbnew as K
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
from shapely import STRtree,points
LIM=float(sys.argv[2]) if len(sys.argv)>2 else .15
b=K.LoadBoard(sys.argv[1]); n=0
for i in range(b.GetAreaCount()):
    z=b.GetArea(i)
    if z.GetIsRuleArea(): continue
    l=z.GetLayer(); ps=z.GetFilledPolysList(l); r=lambda c:[(c.CPoint(j).x/1e6-100,c.CPoint(j).y/1e6-60) for j in range(c.PointCount())]
    for o in range(ps.OutlineCount()):
        rings=[r(ps.Outline(o))]+[r(ps.Hole(o,h)) for h in range(ps.HoleCount(o))]; g=Polygon(rings[0],rings[1:]).buffer(0); P=[];M=[]
        for k,q in enumerate(rings):
            L=LineString(q+[q[0]]); m=max(4,int(L.length/.03))
            for s in np.linspace(0,L.length,m,endpoint=False): p=L.interpolate(s); P.append((p.x,p.y)); M.append((k,s,L.length))
        A=np.array(P); gi=g.buffer(-.004); import shapely; shapely.prepare(gi); T=STRtree(points(A)); I,J=T.query(points(A),predicate='dwithin',distance=LIM-.002); seen=[]
        k_=I<J; I,J=I[k_],J[k_]; R_=np.array([m[0] for m in M]); S_=np.array([m[1] for m in M]); L_=np.array([m[2] for m in M]); D_=np.hypot(*(A[I]-A[J]).T); ar=np.abs(S_[I]-S_[J]); ar=np.minimum(ar,L_[I]-ar); k_=(R_[I]!=R_[J])|(ar>=4*np.maximum(D_,.05)+.25); I,J=I[k_],J[k_]
        for a,c in zip(I,J):
            d=np.hypot(*(A[a]-A[c]))
            if M[a][0]==M[c][0]:
                s=abs(M[a][1]-M[c][1]); s=min(s,M[a][2]-s)
                if s<4*max(d,.05)+.25: continue
            mid=(A[a]+A[c])/2
            if any(np.hypot(*(mid-q))<.4 for q in seen): continue
            if gi.contains(LineString([A[a]*.94+A[c]*.06,A[c]*.94+A[a]*.06])): seen.append(mid); n+=1; print(z.GetZoneName(),b.GetLayerName(l),'genislik ~%.3f'%d,'konum',mid.round(2))
print('dar bogaz',n); sys.exit(n>0)
