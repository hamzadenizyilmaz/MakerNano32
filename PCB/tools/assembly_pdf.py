"""Montaj cizimi (5:1), yalniz ust yuz dizgi + alt yuz header: referanslar, degerler, pin 1 / katot. PCB dosyasindan okunur."""
import sys,math,json,warnings; warnings.filterwarnings('ignore'); import pymupdf as f
from sx import *
from build_lib import ROOT,GEO
t=parse(open(ROOT+'/MakerNano32.kicad_pcb',encoding='utf8').read()); D={r:p for p in json.load(open(ROOT+'/Documentation/source/parts.json',encoding='utf8'))['parts'] for r in p['refs']}
mm=72/25.4; k=mm*5; d=f.open(); AR='C:/Windows/Fonts/arial.ttf'; AB='C:/Windows/Fonts/arialbd.ttf'; E_=[(float(q[1]),float(q[2])) for g in find(t,'gr_line')+find(t,'gr_arc') if one(g,'layer')[1]=='Edge.Cuts' for k_ in('start','end') for q in find(g,k_)]; L,T,WW,HH=min(q[0] for q in E_),min(q[1] for q in E_),GEO['W'],GEO['H']; OX=(210*mm-WW*k)/2
def tx(p,q,s,z,b=False,rot=0,c=(0,0,0)): w=f.Font(fontfile=AB if b else AR).text_length(s,z); p.insert_text((q.x+z*.35,q.y+w/2) if rot else (q.x-w/2,q.y+z*.35),s,fontname='B' if b else 'A',fontsize=z,rotate=rot,color=c)
def page(title,bot):
    p=d.new_page(width=210*mm,height=297*mm); p.insert_font(fontname='A',fontfile=AR); p.insert_font(fontname='B',fontfile=AB); p.insert_text((36,34),title,fontname='B',fontsize=11)
    P=lambda x,y:f.Point(OX+((L+WW-x) if bot else (x-L))*k,82+(y-T)*k); return p,P
BODY={'U1':(18,25.5),'U2':(1.6,2.9),'J3':(8.94,7.35),'D4':(2.8,1.78),'D1':(1.6,2.9),'D5':(1.7,1.25),'F1':(3.2,1.6),'SW1':(3,2.5),'SW2':(3,2.5),'L1':(2.5,2),'U3':(3.9,4.9),'Q1':(1.3,2.9),'Q2':(1.3,2.9),'D7':(2.8,1.78),'D8':(5,5),'C4':(1,.5)}; BODY.update({r:(2,1.25) for r in('C1','C2','C3')})
for bot in(False,True):
    p,P=page('MakerNano32 rev1.2 – '+('alt yüz (alttan bakış, 5:1). Yalnız J4 (SMD) ve başlıklar.' if bot else 'üst yüz montaj (5:1). Kırmızı: pin 1 / katot (K)'),bot); p.draw_rect(f.Rect(P(L,T),P(L+WW,T+HH)).normalize(),width=1.2)
    for fp in find(t,'footprint'):
        r=next(str(x[2]) for x in find(fp,'property') if x[1]=='Reference')
        if r=='REF**': continue
        A=one(fp,'at'); X,Y=float(A[1]),float(A[2]); a=float(A[3]) if len(A)>3 else 0; c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); R=lambda x,y:(X+x*c+y*s,Y-x*s+y*c); hdr=r in('J1','J2'); first=None
        for z in find(fp,'pad'):
            if r=='J4' or z[2]!='thru_hole' and bot: continue
            if z[2]=='thru_hole' and z[1] in('41','17') and r[0]=='U': continue
            o=one(z,'at'); x,y=R(float(o[1]),float(o[2])); w,h=map(float,one(z,'size')[1:3]); g=float(o[3]) if len(o)>3 else 0
            if round(g)%180==90: w,h=h,w
            m=z[1] in('1','A1') and first is None and (hdr and w>1.2 or r[0] in 'UDJQ'); first=(x,y) if m else first; x1,x2=max(x-w/2,L),min(x+w/2,L+WW); q=f.Rect(P(x1,y-h/2),P(x2,y+h/2)).normalize()
            (p.draw_oval if hdr and w>1.2 else p.draw_rect)(q,color=(.5,.5,.5),fill=(1,.5,.5) if m else (.9,.9,.9),width=.4)
            if hdr and w>1.2: tx(p,P(x+(-3.3 if r=='J1' else 3.3),y),f"{int(z[1]):02d} "+str(one(z,'net')[-1]).strip('/'),7)
        if hdr:
            if bot: p.draw_rect(f.Rect(P(X-1.27,Y-1.27),P(X+1.27,Y+44.45)).normalize(),width=.8); tx(p,P(X,Y+20.3),r,11,True)
            continue
        if r=='J4':
            if bot:
                for z in find(fp,'pad'): o=one(z,'at'); x,y=R(float(o[1]),float(o[2])); w,h=map(float,one(z,'size')[1:3]); p.draw_rect(f.Rect(P(x-w/2,y-h/2),P(x+w/2,y+h/2)).normalize(),color=(.5,.5,.5),fill=(1,.5,.5) if z[1]=='1' else (.9,.9,.9),width=.4); z[1] in('1','2') and tx(p,P(x,y),'+' if z[1]=='1' else '–',14,True,c=(.75,0,0))
                p.draw_rect(f.Rect(P(X-4.15,Y-2.2),P(X+4.15,Y+5.3)).normalize(),width=.9); tx(p,P(X,Y+1.6),'J4 (ağız USB yönünde)',10,True)
            continue
        if bot: continue
        if r=='J4': continue
        w,h=BODY.get(r,(1,.5) if r[0] in 'RC' else (1.6,.8)); w,h=(h,w) if round(a)%180==90 else (w,h); p.draw_rect(f.Rect(P(X-w/2,Y-h/2),P(X+w/2,Y+h/2)).normalize(),width=.9)
        if r in('D2','D3','D4','D5','D6','D7'): tx(p,P(*first),'K',8,True,c=(.75,0,0))
        elif first and r in('U1','U2','U3','D1','D8'): tx(p,P(*first),'1',7,True,c=(.75,0,0))
        v=h>w*1.2 and r not in('U1','J3')
        if r=='U1': tx(p,P(X,Y-5.4),'ANTEN üst kenardan dışarı taşar ↑',9,c=(.3,.3,.3)); tx(p,P(X,Y),'U1',18,True); tx(p,P(X,Y+4.2),D[r]['mpn'],9)
        else: tx(p,P(X,Y),r,5 if h*w<1 else 8,True,90 if v else 0)
p=d.new_page(width=210*mm,height=297*mm); p.insert_font(fontname='A',fontfile=AR); p.insert_font(fontname='B',fontfile=AB); p.insert_text((36,40),'MakerNano32 rev1.2 – dizgi listesi',fontname='B',fontsize=12); y=62
for r in sorted(D,key=lambda r:(r.rstrip('0123456789'),int(''.join(c for c in r if c.isdigit())))): p.insert_text((36,y),r,fontname='B',fontsize=9); p.insert_text((80,y),{'SW1':'RESET','SW2':'BOOT'}.get(r,D[r]['value']),fontname='A',fontsize=9); p.insert_text((210,y),D[r]['mpn'],fontname='A',fontsize=9); p.insert_text((370,y),(D[r]['fp'] if r!='J2' else D[r]['fp'][:-1]+'2')[:40],fontname='A',fontsize=8); y+=14.5
d.save(ROOT+'/Manufacturing/Assembly/ASSEMBLY_rev1.2.pdf',garbage=4,deflate=True)
if len(sys.argv)>1: d[0].get_pixmap(matrix=f.Matrix(1.3,1.3)).save(sys.argv[1])
