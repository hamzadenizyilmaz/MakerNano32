"""rev0.5 ve rev1.2 ust/alt goruntulerini AYNI mm olceginde yan yana koyar. compare_img.py <rev0.5 Renders dizini>
Olcek: goruntudeki kart kenarlari (saydamlik kanali) ile PCB genisligi oranlanir."""
import sys,warnings; warnings.filterwarnings('ignore'); import pymupdf as f,numpy as np
from build_lib import ROOT
K=14; M=8; TOP=9; specs=((sys.argv[1]+'/Front/front_90.png',26.0,46.4,'rev0.5 ön'),(ROOT+'/Renders/Front/front_90.png',28.54,50.8,'rev1.2 ön'),(sys.argv[1]+'/Back/back_90.png',26.0,46.4,'rev0.5 arka'),(ROOT+'/Renders/Back/back_90.png',28.54,50.8,'rev1.2 arka'))
W=int((sum(s[1] for s in specs)+M*5)*K); H=int((TOP+51+13)*K); C=np.full((H,W,3),255,np.uint8); pos=[]; x=M
for path,w,h,t in specs:
    p=f.Pixmap(path); a=np.frombuffer(p.samples,np.uint8).reshape(p.h,p.w,p.n).astype(float); al=a[:,:,3:4]/255 if p.n==4 else (a.min(axis=2,keepdims=True)<250)*1.0; rgb=a[:,:,:3]*(1 if p.n<4 else 1)
    row=al[int(p.h*.55):int(p.h*.7),:,0].mean(axis=0)>.45; c=np.where(row)[0]; x0,x1=c.min(),c.max()+1; s=(x1-x0)/w   # px/mm
    col=np.where(al[:,int(x0+3*s),0]>.5)[0]; y0=col.min(); hh=(col.max()+1-y0)/s; print(t,'olcek %.3f px/mm, olculen yukseklik %.2f mm'%(s,hh))
    n_h,n_w=int((h+TOP-1)*K),int(w*K); Y=np.clip(((np.arange(n_h)+.5)/K-(TOP-1))*s+y0,0,p.h-1); X=np.clip((np.arange(n_w)+.5)/K*s+x0,0,p.w-1); valid=((np.arange(n_h)+.5)/K-(TOP-1))*s+y0>=0
    yi,xi=Y.astype(int),X.astype(int); q=max(1,int(round(s/K))); acc=np.zeros((n_h,n_w,3)); 
    for dy in range(q):
        for dx in range(q): u=np.ix_(np.clip(yi+dy-q//2,0,p.h-1),np.clip(xi+dx-q//2,0,p.w-1)); acc+=rgb[u]*(1 if p.n==4 else al[u])+255*(1-al[u])
    im=np.clip(acc/q/q,0,255); im[~valid]=255; ox=int(x*K); C[K:K+n_h,ox:ox+n_w]=im; pos.append((x,h,w,t)); x+=w+M
d=f.open(); pg=d.new_page(width=W,height=H); pg.insert_image(pg.rect,pixmap=f.Pixmap(f.csRGB,W,H,C.tobytes(),False)); pg.insert_font(fontname='A',fontfile='C:/Windows/Fonts/arial.ttf'); pg.insert_font(fontname='B',fontfile='C:/Windows/Fonts/arialbd.ttf')
for x,h,w,t in pos: pg.insert_text((x*K,(TOP+h+3)*K),t,fontname='B',fontsize=26); pg.insert_text((x*K,(TOP+h+5.2)*K),f'{w:.2f} × {h:.1f} mm'.replace('.',','),fontname='A',fontsize=20)
pg.draw_line((M*K,(H/K-2.5)*K),((M+10)*K,(H/K-2.5)*K),width=3); pg.insert_text(((M+11)*K,(H/K-2.1)*K),'10 mm (dört görünüş aynı ölçekte)',fontname='A',fontsize=18); pg.get_pixmap().save(ROOT+'/Renders/COMPARISON_same_scale.png')
