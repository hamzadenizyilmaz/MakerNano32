"""PINOUT.pdf: ustten gorunus, her pinin GPIO, ADC/ozel islev ve acilis uyarisi."""
import sys,warnings; warnings.filterwarnings('ignore'); import pymupdf as f
from build_lib import ROOT,GEO,pinmap
mm=72/25.4; AR='C:/Windows/Fonts/arial.ttf'; AB='C:/Windows/Fonts/arialbd.ttf'; d=f.open(); p=d.new_page(width=297*mm,height=210*mm); p.insert_font(fontname='A',fontfile=AR); p.insert_font(fontname='B',fontfile=AB)
ADC={1:'ADC1_0',2:'ADC1_1',3:'ADC1_2',4:'ADC1_3',5:'ADC1_4',6:'ADC1_5',7:'ADC1_6',8:'ADC1_7',9:'ADC1_8',10:'ADC1_9',11:'ADC2_0',12:'ADC2_1',15:'ADC2_4',16:'ADC2_5',17:'ADC2_6',18:'ADC2_7'}
SP={4:'Kullanıcı LED (1k)',43:'UART0 TX',44:'UART0 RX',39:'JTAG MTCK',40:'JTAG MTDO',41:'JTAG MTDI',42:'JTAG MTMS',0:'BOOT · strap',3:'strap (JTAG)',45:'strap (VDD_SPI): açılışta YÜKSEK sürme',46:'strap: açılışta düşük/boş'}
GR,OR,RD,BL,GY=(.16,.5,.3),(.85,.45,.05),(.8,.1,.1),(.1,.1,.1),(.35,.35,.4)
def T(x,y,s,z=9,b=False,c=(0,0,0),al=0):
    w=f.Font(fontfile=AB if b else AR).text_length(s,z)/mm; p.insert_text(((x-(w if al==2 else w/2 if al==1 else 0))*mm,y*mm),s,fontname='B' if b else 'A',fontsize=z,color=c); return w
k=3.28; X0=148.5; Y0=26; W,H=GEO['W']*k,GEO['H']*k; L=X0-W/2
T(12,12,'MakerNano32 rev1.2 – pin haritası (üstten görünüş, anten yukarıda)',14,True); T(12,18,'ESP32-S3-WROOM-1-N16 · 31 GPIO · tüm GPIO 3,3 V mantık, 5 V toleranslı DEĞİL',9,c=GY)
p.draw_rect(f.Rect(L*mm,Y0*mm,(L+W)*mm,(Y0+H)*mm),fill=(.08,.08,.09),color=None,radius=.02); p.draw_rect(f.Rect((X0-9*k)*mm,(Y0-1.5)*mm,(X0+9*k)*mm,(Y0+19.25*k)*mm),fill=(.62,.62,.64),color=(.4,.4,.4)); T(X0,Y0+7*k,'ESP32-S3-WROOM-1-N16',9,True,al=1); T(X0,Y0+2.5,'ANTEN ↑ (kart dışında)',7,al=1)
p.draw_rect(f.Rect((X0-4.47*k)*mm,(Y0+H-7.35*k)*mm,(X0+4.47*k)*mm,(Y0+H)*mm),fill=(.8,.8,.82),color=None); T(X0,Y0+H-3.2*k,'USB-C',9,True,al=1)
for x,s in((3.7,'RST'),(8.0,'BOOT')): p.draw_rect(f.Rect((X0+(x-1.3)*k)*mm,(Y0+23.7*k)*mm,(X0+(x+1.3)*k)*mm,(Y0+26.7*k)*mm),fill=(.5,.5,.5),color=None); T(X0+x*k,Y0+22.6*k,s,7,c=(1,1,1),al=1)
p.draw_rect(f.Rect((X0-8.85*k)*mm,(Y0+34.7*k)*mm,(X0-3.85*k)*mm,(Y0+39.7*k)*mm),fill=(.93,.93,.9),color=None); T(X0-6.35*k,Y0+37*k,'RGB',8,True,al=1); T(X0-6.35*k,Y0+38.6*k,'GPIO21',6,al=1); T(X0+4.6*k,Y0+33.5*k,'USR · PWR · CHG',6.5,c=(1,1,1),al=1); T(X0+4.6*k,Y0+36.5*k,'Li-Po soketi arka yüzde',6.5,c=(1,1,1),al=1)
for (j,n),v in pinmap().items():
    s=-1 if j=='J1' else 1; y=Y0+(GEO['Y1']+2.54*(n-1))*k; x=X0+s*GEO['ROW']/2*k; p.draw_circle(((x)*mm,y*mm),.75*k*mm,fill=(.93,.75,.25),color=None); p.draw_circle((x*mm,y*mm),.5*k*mm,fill=(1,1,1),color=None)
    g=int(v[4:]) if v.startswith('GPIO') else None; nm={'+3V3':'3V3','SYS_5V':'5V'}.get(v,v if g is None else f'GPIO{g}'); col=RD if v in('+3V3','SYS_5V') else BL if v=='GND' else OR if g in(0,3,45,46) or v=='EN' else GR
    ex={'+3V3':'ÇIKIŞ: dışarıdan gerilim uygulama','SYS_5V':'USB varken ÇIKIŞ ≈4,5 V · yokken GİRİŞ 4,75–5,5 V','EN':'reset, aktif düşük (10k + 1 µF)'}.get(v,' · '.join(q for q in(ADC.get(g),SP.get(g)) if q)); x1=X0+s*(W/2+3); w=15
    p.draw_rect(f.Rect(min(x1,x1+s*w)*mm,(y-2.5)*mm,max(x1,x1+s*w)*mm,(y+2.5)*mm),fill=col,color=None,radius=.2); T(x1+s*w/2,y+1.2,nm,8.5,True,(1,1,1),1); T(x1+s*(w+2),y+1.1,f'{j}.{n:02d}',7,c=GY,al=2 if s<0 else 0); T(x1+s*(w+12),y+1.1,ex,7.5,al=2 if s<0 else 0)
y=Y0+H+5
for c,s in((RD,'besleme'),(BL,'GND'),(GR,'GPIO'),(OR,'açılış/strap pini: dikkat')): pass
T(12,199.5,'Pil soketi arka yüzde (2 pin XH2.54): tek hücreli 3,7 V Li-Po, koruma devreli, en az 400 mAh. Kablonun + ucunu multimetreyle doğrulayın; hazır kablolarda yön standart değildir. Yalnız pille çalışırken 5V pini boştur.',7.5,c=GY); T(12,204,'Kırmızı: besleme · Siyah: GND · Yeşil: GPIO · Turuncu: açılışta özel (strap/EN). GPIO19/20 USB D−/D+ olarak ayrılmıştır, başlıkta yoktur. Her satırda iç tam delik ve kenar yarım deliği aynı nettir.',7.5,c=GY)
d.save(ROOT+'/Documentation/PINOUT.pdf',garbage=4,deflate=True); len(sys.argv)>1 and d[0].get_pixmap(matrix=f.Matrix(1.3,1.3)).save(sys.argv[1])
