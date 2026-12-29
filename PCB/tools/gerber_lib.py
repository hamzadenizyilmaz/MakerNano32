"""KiCad kodu kullanmadan RS-274X / Excellon okuyucu."""
import re,glob,os,sys,math
import shapely
from shapely.geometry import Point,LineString,Polygon,box
from shapely.ops import unary_union
from shapely import affinity
def load(fn):
    t=open(fn,encoding='utf8').read(); mac={}
    for m in re.finditer(r'%AM(\w+)\*(.*?)%',t,re.S): mac[m[1]]=[l.strip() for l in m[2].split('*') if l.strip()]
    fs=re.search(r'%FSLAX(\d)(\d)Y',t); dv=10**int(fs[2]); ap={}
    def ev(e,p): e=re.sub(r'\$(\d+)',lambda k:repr(p[int(k[1])-1]),e).replace('X','*').replace('x','*'); return eval(e,{'__builtins__':{}})
    for m in re.finditer(r'%ADD(\d+)([A-Za-z_]\w*),?([^*%]*)\*%',t):
        n,k=int(m[1]),m[2]; p=[float(x) for x in m[3].split('X')] if m[3] else []
        if k=='C': s=Point(0,0).buffer(p[0]/2,16) if p[0] else None; w=p[0]
        elif k=='R': s=box(-p[0]/2,-p[1]/2,p[0]/2,p[1]/2); w=min(p[:2])
        elif k=='O':
            a,b=p[:2]; r=min(a,b)/2; s=LineString([(-(a/2-r),-(b/2-r)),(a/2-r,b/2-r)]).buffer(r,16) if a!=b else Point(0,0).buffer(r,16); w=2*r
        else:
            s=Polygon(); w=0
            for l in mac[k]:
                if l[0]=='0': continue
                q=l.split(',');c=int(q[0]); q=[ev(x,p) for x in q[1:]]
                if c==1: g=Point(q[2],q[3]).buffer(q[1]/2,16); g=affinity.rotate(g,q[4] if len(q)>4 else 0,origin=(0,0))
                elif c==4: n_=int(q[1]); g=Polygon([(q[2+2*i],q[3+2*i]) for i in range(n_+1)]).buffer(0); g=affinity.rotate(g,q[4+2*n_],origin=(0,0))
                elif c==20: g=affinity.rotate(LineString([(q[2],q[3]),(q[4],q[5])]).buffer(q[1]/2,cap_style=2),q[6],origin=(0,0))
                elif c==21: g=affinity.rotate(affinity.translate(box(-q[1]/2,-q[2]/2,q[1]/2,q[2]/2),q[3],q[4]),q[5],origin=(0,0))
                else: raise SystemExit(f'makro {c}')
                s=s.union(g) if q[0] else s.difference(g)
        ap[n]=(s,w)
    body=re.sub(r'%AM.*?%|%ADD.*?%','',t,flags=re.S); out=[]; x=y=0.0; cur=None; reg=False; pts=[]; net=''; dark=True; ip=1; clr=[]
    for m in re.finditer(r'%([^%]*)%|([^%*]+)\*',body):
        if m[1] is not None:
            c=m[1]
            if c.startswith('TO.N,'): net=c[5:].rstrip('*')
            elif c.startswith('TD'): net='' if c in('TD*','TD.N*') else net
            elif c.startswith('LP'): dark=c[2]=='D'
            continue
        c=m[2].strip()
        if c.startswith('G04') : continue
        if c=='G36': reg=True; pts=[]; continue
        if c=='G37':
            if len(pts)>2: out.append((Polygon(pts).buffer(0),net,'R',dark))
            reg=False; pts=[]; continue
        if c in('G01','G75','G02','G03'): ip={'G01':1,'G02':2,'G03':3}.get(c,ip); continue
        d=re.match(r'^(?:G54)?D(\d+)$',c)
        if d and int(d[1])>=10: cur=int(d[1]); continue
        d=re.match(r'^(?:G0?([123]))?(?:X(-?\d+))?(?:Y(-?\d+))?(?:I(-?\d+))?(?:J(-?\d+))?D0?([123])$',c)
        if not d: continue
        if d[1]: ip=int(d[1])
        nx=int(d[2])/dv if d[2] else x; ny=int(d[3])/dv if d[3] else y; o=d[6]
        P=[(x,y),(nx,ny)]
        if o=='1' and ip>1:
            cx,cy=x+int(d[4] or 0)/dv,y+int(d[5] or 0)/dv; r=math.hypot(x-cx,y-cy); a=math.atan2(y-cy,x-cx); b=math.atan2(ny-cy,nx-cx)
            if ip==3 and b<=a: b+=2*math.pi
            if ip==2 and b>=a: b-=2*math.pi
            P=[(cx+r*math.cos(a+(b-a)*i/24),cy+r*math.sin(a+(b-a)*i/24)) for i in range(25)]
        if reg:
            if o=='2':
                if len(pts)>2: out.append((Polygon(pts).buffer(0),net,'R',dark))
                pts=[(nx,ny)]
            else: pts+=P[1:]
        elif o=='1': out.append((LineString(P).buffer(ap[cur][1]/2,8),net,'L',dark))
        elif o=='3': out.append((affinity.translate(ap[cur][0],nx,ny),net,'F',dark))
        x,y=nx,ny
    return out
def drills(fn):
    T={};H=[];c=None
    for l in open(fn,encoding='utf8'):
        l=l.strip(); m=re.match(r'^T(\d+)C([\d.]+)',l)
        if m: T[m[1]]=float(m[2]); continue
        m=re.match(r'^T(\d+)$',l)
        if m: c=T.get(m[1]); continue
        m=re.match(r'^X(-?[\d.]+)Y(-?[\d.]+)(?:G85X(-?[\d.]+)Y(-?[\d.]+))?$',l)
        if m: H.append((c,float(m[1]),float(m[2]),float(m[3]) if m[3] else None,float(m[4]) if m[4] else None))
    return H
