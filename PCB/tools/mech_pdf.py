"""Mekanik cizimler (A4, 1:1 + detaylar). Olculer build_lib.GEO'dan."""
import os,sys,warnings; warnings.filterwarnings('ignore'); import pymupdf as f
from build_lib import GEO,ROOT
W,H,ROW,Y1,PI,CH,CX,CY,PH,PP=(GEO[q] for q in('W','H','ROW','Y1','PITCH','CAST_HOLE','CAST_X','CAST_Y','PTH_HOLE','PTH_PAD')); mm=72/25.4; d=f.open(); tr=lambda v,n=2:f'{v:.{n}f}'.replace('.',',')
class Pg:
    def __init__(s,title,ox,oy,k=1): i=len(d); d.new_page(width=210*mm,height=297*mm); s.i=i; s.o=(ox,oy); s.k=k; s.t(15,14,title,12,True,abs_=True)
    @property
    def p(s): q=d[s.i]; return q
    def P(s,x,y,abs_=False): return f.Point(x*mm,y*mm) if abs_ else f.Point((s.o[0]+x*s.k)*mm,(s.o[1]+y*s.k)*mm)
    def t(s,x,y,m,z=7,b=False,abs_=False,c=(0,0,0),mid=False):
        fn='C:/Windows/Fonts/arialbd.ttf' if b else 'C:/Windows/Fonts/arial.ttf'; q=s.P(x,y,abs_); w=f.Font(fontfile=fn).text_length(m,z) if mid else 0; p=s.p; p.insert_font(fontname='B' if b else 'A',fontfile=fn); p.insert_text((q.x-w/2,q.y),m,fontname='B' if b else 'A',fontsize=z,color=c)
    def l(s,a,b,w=.4,c=(0,0,0),ds=None): s.p.draw_line(s.P(*a),s.P(*b),width=w,color=c,dashes=ds)
    def r(s,a,b,w=.6,c=(0,0,0),fill=None,ds=None): s.p.draw_rect(f.Rect(s.P(*a),s.P(*b)).normalize(),width=w,color=c,fill=fill,dashes=ds)
    def c(s,x,y,r,w=.4,c=(0,0,0),fill=None): s.p.draw_circle(s.P(x,y),r*s.k*mm,width=w,color=c,fill=fill)
    def h(s,x1,x2,y,yo,m): g=1/s.k; [s.l((x,yo),(x,y+(g if y>yo else -g)),.2) for x in(x1,x2)]; s.l((x1,y),(x2,y),.3); [s.l((x,y),(x+q*g,y+e*.35*g),.3) for x,q in((x1,1),(x2,-1)) for e in(1,-1)]; s.t((x1+x2)/2,y-.7*g,m,7,mid=True)
    def v(s,y1,y2,x,xo,m): g=1/s.k; [s.l((xo,y),(x+(g if x>xo else -g),y),.2) for y in(y1,y2)]; s.l((x,y1),(x,y2),.3); [s.l((x,y),(x+e*.35*g,y+q*g),.3) for y,q in((y1,1),(y2,-1)) for e in(1,-1)]; s.t(x+.7*g,(y1+y2)/2,m,7)
X=W/2
T=GEO['T']; U=6.5; AN=12.75-U   # AN: antenin ust kenardan tasmasi
a=Pg('MakerNano32 rev1.2 – nominal mekanik çizim, üstten görünüş, 1:1, mm',95,52)
a.r((-X,0),(X,H),1); a.r((-9,-AN),(9,U+12.75),.6,(.2,.2,.6)); a.t(0,-2.6,'ANTEN',7,mid=True); a.t(0,10,'U1',8,mid=True); a.r((-4.47,H-7.35),(4.47,H),.6,(.6,.2,.2)); a.t(0,H-3,'J3',7,mid=True)
for x,s in((3.7,'SW1'),(8.0,'SW2')): a.r((x-1.3,25.2-1.5),(x+1.3,25.2+1.5),.5,(.2,.5,.2)); a.t(x,25.5,s,5,mid=True)
a.r((-8.85,34.7),(-3.85,39.7),.5,(.2,.4,.7)); a.t(-6.35,37.5,'RGB',6,mid=True); a.r((-5,31.7),(5,42.2),.5,(.7,.4,0),ds='[2 1.5] 0'); a.t(0,37.5,'J4 (arka)',6,mid=True)
for s in(-1,1):
    for i in range(18): y=Y1+PI*i; a.c(s*ROW/2,y,PH/2); a.c(s*ROW/2,y,PP/2,.3); a.c(s*X,y,CH/2,.4)
a.h(-X,X,H+9,H,tr(W)); a.h(-ROW/2,ROW/2,H+5,Y1+PI*17,tr(ROW)); a.v(0,H,-X-16,-X,tr(H)); a.v(-AN,H,X+15,X,tr(H+AN)+' (anten dahil)'); a.v(Y1,Y1+17*PI,X+5,X,tr(17*PI)); a.v(0,Y1,-X-9,-X,tr(Y1)); a.v(Y1+17*PI,H,-X-9,-X,tr(H-Y1-17*PI)); a.h(-9,9,-AN-3,-AN,'18,00'); a.v(0,42.2,X+24,5,'42,20 (J4 ağzı)'); a.h(3.7,8.0,-AN-3,23.7,'4,30') if 0 else None
for i,m in enumerate(['PCB 1,00 mm nominal (±%10), 4 katman, ENIG, siyah maske, köşe R0,50. Montaj deliği yok. Dış ölçü toleransı üreticiye bağlı (referans ±0,2 mm).',f'İç sıra: 2 × 18 tam PTH, delik Ø{tr(PH)}, pad Ø{tr(PP)}, adım 2,54. Dış sıra: 2 × 18 kaplamalı yarım delik, delik Ø{tr(CH)}, ekseni kesim hattında.','Pin 01 anten tarafında, 18 USB tarafında. J1 solda, J2 sağda (üstten). USB-C ekseni = kart ekseni (kaçıklık 0,00).','PCB üstünden yükseklik (üretici çizimi): USB soketi 3,31; U1 3,10 ±0,15; bobin 1,2; butonlar 1,6; RGB 1,6. PCB altından: pil soketi J4 6,0.','J4 ve başlık takılmazsa toplam yükseklik 1,00 + 3,31 = 4,31 mm; J4 takılıyken 10,3 mm.','USB soketi ön yüzü PCB kenarıyla hizalı (taşma 0,00). Ayak boyu 0,60 ±0,15 mm (USB4105-GF-A-060): 1,0 mm PCB altından çıkmaz.','Breadboard: sıra aralığı 25,40 mm (1,0 inç); standart 830 noktalı breadboard\'da yalnız bir yanda bir sıra boş kalır (ESP32-DevKitC V4 ile aynı aralık).']): a.t(15,184+i*5.5,'• '+m,7.5,abs_=True)
a.p.draw_line(f.Point(15*mm,177*mm),f.Point(65*mm,177*mm),width=.6); a.t(15,175.5,'50 mm kontrol çizgisi (yazdırırken "gerçek boyut")',7,abs_=True)
b=Pg('Yarım delik imalat detayı (15:1) ve kesit',70,60,15)
o=(1,.85,.45); wh=(1,1,1); c=ROW/2-X
for j in(0,1):
    y=j*PI; b.r((-CX/2,y-CY/2),(0,y+CY/2),.6,fill=o); b.r((c,y-.25),(-CX/2,y+.25),.3,(.6,.5,.2),fill=(.95,.9,.7)); b.c(c,y,PP/2,.6,fill=o); b.c(c,y,PH/2,.6,fill=wh); b.c(0,y,CH/2,.6,fill=wh)
b.r((0.02,-1.4),(1.2,PI+1.4),0,wh,fill=wh); b.l((0,-1.4),(0,PI+1.4),1,(.8,0,0)); b.t(.1,-1.2,'kesim hattı (freze)',7,c=(.8,0,0))
b.h(c,0,-1.75,-.9,tr(-c)); b.h(-CX/2,0,PI+1.6,PI+.75,tr(CX/2)); b.v(0,PI,.9,0,'2,54'); b.t(c-1.1,.05,f'Ø{tr(PH)}',7); b.t(.12,PI+.05,f'Ø{tr(CH)} (yarım)',7)
y0=8.2; b.t(c-.9,y0-1.35,'Kesit: iki delik aynı Y ekseninde, F.Cu ve B.Cu bağ bakırıyla birleşik',8); b.r((c-1.6,y0),(0,y0+T),.5,fill=(.85,.92,.85))
for yy in(y0,y0+T): s=-.08 if yy==y0 else .0; b.r((c-PP/2,yy+s),(0,yy+s+.08),.3,fill=o)
b.r((c-PH/2,y0-.1),(c+PH/2,y0+T+.1),.4,fill=wh); b.l((c-PH/2,y0-.08),(c-PH/2,y0+T+.08),1.6,(.8,.6,.2)); b.l((c+PH/2,y0-.08),(c+PH/2,y0+T+.08),1.6,(.8,.6,.2)); b.r((-CH/2,y0-.1),(0,y0+T+.1),.4,wh,fill=wh); b.l((-CH/2,y0-.08),(-CH/2,y0+T+.08),1.6,(.8,.6,.2)); b.l((0,y0-.2),(0,y0+T+.2),.8,(.8,0,0),'[3 2] 0'); b.v(y0,y0+T,.5,0,tr(T))
for i,m in enumerate(['36 adet kaplamalı yarım delik, iki uzun kenar; üreticide "castellated holes" işlemi seçilmeli. Yüzey ENIG.',f'Delikler arası kenar–kenar: {tr(PI-CH)} mm (sınır 0,60). Tam delik – yarım delik duvarı: {tr(-c-(PH+CH)/2)} mm (sınır 0,50). Halka: {tr((CY-CH)/2)} mm.',f'Yarım delik pad bakırı – kart köşesi: {tr(min(H-Y1-17*PI,Y1)-CY/2)} mm (sınır 1,00, JLCPCB çizimi).',f'Header pad – yarım delik pad maske köprüsü (maske payı 0,05): {tr(-c-PP/2-CX/2-.1)} mm.','İç düzlemler (L2, L3) kesim hattından 0,95 mm içeride biter; yarım delik duvarına yalnız kendi neti bağlıdır.','Freze sapması ±0,2 mm iken kalan yarım delik derinliği 0,20–0,40 mm olabilir.','Panel tutucuları yalnız kısa kenarlara konur; uzun kenarda V-cut ve tab yok.']): b.t(15,220+i*6,'• '+m,8,abs_=True)
g=Pg('Montaj A / Montaj B ve anten boşluğu',60,45,1.6)
g.t(-28,-9,'A – THT başlık takılı (yandan)',9,True); g.r((-X,0),(X,T),.6,fill=(.3,.3,.3)); g.r((-9,-3.1),(9,0),.5,fill=(.85,.85,.85)); g.t(0,-1.2,'U1',7,mid=True)
for s in(-1,1): x=s*ROW/2; g.r((x-1.27,T),(x+1.27,T+2.54),.5,fill=(.2,.2,.2)); g.r((x-.32,-1.5),(x+.32,T+8.6),.3,fill=(.9,.75,.4))
g.t(-28,20,'B – başlıksız, taşıyıcıya yarım deliklerden lehimli (yandan)',9,True); g.r((-24,31),(24,32.6),.6,fill=(.75,.85,.75)); g.t(-23,35,'taşıyıcı kart',7); g.r((-X,31-T),(X,31),.6,fill=(.3,.3,.3)); g.r((-9,31-T-3.1),(9,31-T),.5,fill=(.85,.85,.85))
for s in(-1,1): g.p.draw_polyline([g.P(s*X,31-T+.2),g.P(s*X,31),g.P(s*(X+1.3),31)],color=(.4,.4,.4),fill=(.7,.7,.75),width=.4,closePath=True)
g.t(-28,46,'Anten boşluğu – üstten. Kesikli alan: her katmanda bakır, parça, vida, kablo yok (antenden dışarı ≥ 15 mm)',8,True)
for ox,n in((-14,'A: kart tek başına'),(44,'B: taşıyıcı kenarı antenden önce biter')):
    k=.55; q=lambda x,y:(ox+x*k,72+y*k); g.r(q(-24,-21),q(24,0),.6,(.8,0,0),ds='[3 2] 0')
    if n[0]=='B': g.r(q(-24,0),q(24,47),.6,fill=(.88,.93,.88))
    g.r(q(-X,0),q(X,H),.6,fill=(.4,.4,.4)); g.r(q(-9,-AN),q(9,U+12.75),.5,fill=(.85,.85,.85)); g.t(ox,72-23*k,n,7,mid=True); g.t(ox,72-9*k,'15 mm',6,c=(.8,0,0),mid=True)
dp=((ROW/2-9)**2+(Y1+.25)**2)**.5
for i,m in enumerate([f'A: 1×40 şeritten kesilen iki 1×18 başlık alttan takılır, lehimi üstten. İlk pim – anten alanı köşesi: {tr(dp)} mm; Espressif DevKitC-1\'de 2,85–2,93 mm (DXF ölçümü).','B: taşıyıcı pad deseni yalnız kenardadır (CarrierBoard/). Açık PTH delikleri taşıyıcıda lehim almaz.','B: USB ayakları PCB altına çıkmaz; lehim tümseği için taşıyıcıda 4 bakırsız alan vardır.','B: taşıyıcı alt kenarı modülün USB kenarından en çok 1,85 mm uzasın (fiş gövdesi).','B: önce MakerNano32 tamamen dizilir, sonra taşıyıcıya elle veya düşük sıcaklık pastayla lehimlenir (modül tek reflow önerir).']): g.t(15,218+i*6,'• '+m,8,abs_=True)
d.save(ROOT+'/Mechanical/Dimensions/MECHANICAL_rev1.2.pdf',garbage=4,deflate=True); os.makedirs(ROOT+'/Documentation',exist_ok=True); d.save(ROOT+'/Documentation/PCB-DIMENSIONS.pdf',garbage=4,deflate=True)
if len(sys.argv)>1:
    for i in range(len(d)): d[i].get_pixmap(matrix=f.Matrix(1.1,1.1)).save(f'{sys.argv[1]}{i}.png')
