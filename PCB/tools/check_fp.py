"""Yerel footprintleri uretici cizim olculeriyle (elle aktarilan bagimsiz degerler) karsilastirir -> docs/FOOTPRINT_CHECK.csv"""
import csv,sys
from sx import *
from build_lib import ROOT,FPD,GEO
def pads(n):
    t=parse(open(f'{FPD}/{n}.kicad_mod',encoding='utf8').read()); r=[]
    for p in find(t,'pad'):
        a=one(p,'at'); s=one(p,'size'); d=one(p,'drill'); w,h=float(s[1]),float(s[2]); g=float(a[3]) if len(a)>3 else 0
        if round(g)%180==90: w,h=h,w
        r.append(dict(n=str(p[1]),x=float(a[1]),y=float(a[2]),w=w,h=h,d=[float(q) for q in d[1:] if q.replace('.','').isdigit()] if d else None,t=str(p[2])))
    return r
R=[]
def chk(ref,mpn,fp,src,name,got,exp,tol=.03): R.append([ref,mpn,fp,src,name,round(got,3),exp,tol,'UYGUN' if abs(got-exp)<=tol else 'FARK'])
def g(P,n,k=0): return [p for p in P if p['n']==n][k]
f='ESP32-S3-WROOM-1';P=pads(f);A=('U1','ESP32-S3-WROOM-1-N16',f,'Espressif DS v1.8 Sekil 11-1')
chk(*A,'kenar pad sayisi (1-40)',len([p for p in P if p['n'].isdigit() and int(p['n'])<=40]),40,0);chk(*A,'pad genislik',g(P,'1')['w'],1.5);chk(*A,'pad yukseklik',g(P,'1')['h'],.9);chk(*A,'adim',g(P,'2')['y']-g(P,'1')['y'],1.27)
chk(*A,'pin1-pin14 mesafe',g(P,'14')['y']-g(P,'1')['y'],16.51);chk(*A,'sol-sag pad disi genislik',g(P,'40')['x']-g(P,'1')['x'],17.5);chk(*A,'pin1 - modul ust kenari',g(P,'1')['y']+12.75,7.49);chk(*A,'alt sira pad merkezi - govde alti',12.75-g(P,'15')['y'],.25);chk(*A,'pin15 x - sol kenar',g(P,'15')['x']+9,2.015)
E=[p for p in P if p['n']=='41' and not p['d']];e=dict(x=sum(p['x'] for p in E)/9,y=sum(p['y'] for p in E)/9);chk(*A,'EPAD ada sayisi',len(E),9,0);chk(*A,'EPAD ada olcusu',E[0]['w'],.9);chk(*A,'EPAD toplam genislik',max(p['x'] for p in E)-min(p['x'] for p in E)+.9,3.7);chk(*A,'EPAD termal delik sayisi',len([p for p in P if p['n']=='41' and p['d']]),12,0);chk(*A,'EPAD merkez x - sol kenar',e['x']+9,7.5);chk(*A,'EPAD merkez y - alt kenar',12.75-e['y'],10.29)
f='USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal';P=pads(f);A=('J3','USB4105-GF-A-060',f,'GCT USB4105 rev B4')
chk(*A,'A1-A12 mesafe',g(P,'A12')['x']-g(P,'A1')['x'],6.4);chk(*A,'A4-A9 mesafe',g(P,'A9')['x']-g(P,'A4')['x'],4.8);chk(*A,'B8-B5 mesafe',g(P,'B5')['x']-g(P,'B8')['x'],3.5);chk(*A,'sinyal pad',g(P,'A6')['w'],.3);chk(*A,'guc pad',g(P,'A4')['w'],.6);chk(*A,'pad boyu',g(P,'A6')['h'],1.15)
sh=[p for p in P if p['n']=='SH'];chk(*A,'govde ayak x araligi',max(p['x'] for p in sh)-min(p['x'] for p in sh),8.64);chk(*A,'govde ayak y araligi',max(p['y'] for p in sh)-min(p['y'] for p in sh),4.18);chk(*A,'on ayak - PCB kenari',3.675-max(p['y'] for p in sh),2.6)
np=[p for p in P if p['n']==''];chk(*A,'konum deligi araligi',np[1]['x']-np[0]['x'],5.78);chk(*A,'konum deligi cap',np[0]['w'],.65);chk(*A,'pad ust kenari - on ayak',max(p['y'] for p in sh)-(g(P,'A1')['y']-.575),5.33,.05)
f='SW_SPST_B3U-1000P';P=pads(f);A=('SW1,SW2','B3U-1000P',f,'Omron B3U land pattern (KiCad kutuphanesi; cizim ayrica dogrulanacak)')
chk(*A,'pad ic aralik',g(P,'2')['x']-g(P,'1')['x']-.9,2.5,.05);chk(*A,'pad yukseklik',g(P,'1')['h'],1.7)
f='D_PowerDI-123';P=pads(f);A=('D4','DFLS240L-7',f,'Diodes DS30516 Rev.11-2 s.4')
chk(*A,'katot X1',g(P,'1')['w'],2.4);chk(*A,'anot X',g(P,'2')['w'],1.05);chk(*A,'Y',g(P,'1')['h'],1.5);chk(*A,'toplam X2',g(P,'2')['x']+.525-(g(P,'1')['x']-1.2),4.1);chk(*A,'bosluk G',g(P,'2')['x']-.525-(g(P,'1')['x']+1.2),.65)
f='D_SOD-323_TI_DYF';P=pads(f);A=('D5','TSD05DYFR',f,'TI DYF0002A 4228484/D s.19')
chk(*A,'pad X',g(P,'1')['w'],.9);chk(*A,'pad Y',g(P,'1')['h'],.5);chk(*A,'merkez araligi',g(P,'2')['x']-g(P,'1')['x'],2.6)
f='SOT-583-8';P=pads(f);A=('U2','TPS629210DRLR',f,'TI DRL0008A 4224486/G s.49')
chk(*A,'pad sayisi',len(P),8,0);chk(*A,'pad X',g(P,'1')['w'],.67);chk(*A,'pad Y',g(P,'1')['h'],.3);chk(*A,'sira araligi',g(P,'8')['x']-g(P,'1')['x'],1.48);chk(*A,'adim',g(P,'2')['y']-g(P,'1')['y'],.5);chk(*A,'pin 4-5 ayni satir',g(P,'5')['y']-g(P,'4')['y'],0)
f='L_Murata_DFE252012P';P=pads(f);A=('L1','DFE252012PD-2R2M=P2',f,'Murata J(E)TE243A-9102J s.4')
chk(*A,'pad disi toplam',g(P,'2')['x']+g(P,'2')['w']/2-(g(P,'1')['x']-g(P,'1')['w']/2),2.8);chk(*A,'pad araligi',g(P,'2')['x']-g(P,'2')['w']/2-(g(P,'1')['x']+g(P,'1')['w']/2),1.2);chk(*A,'pad yukseklik',g(P,'1')['h'],2.0)
for f,s in(('MakerNano32_Edge_1x18_J1',-1),('MakerNano32_Edge_1x18_J2',1)):
    P=pads(f);A=(f[-2:],'DS1021-1X40SF11-B / yarim delik',f,'rev1.2 geometrisi; 2.54 mm; JLCPCB yarim delik sinirlari'); T=[p for p in P if p['d'][0]==GEO['PTH_HOLE']]; C=[p for p in P if p['d'][0]==GEO['CAST_HOLE']]
    chk(*A,'tam delik sayisi',len(T),18,0);chk(*A,'yarim delik sayisi',len(C),18,0);chk(*A,'uc merkezler',max(p['y'] for p in T),43.18);chk(*A,'tam-yarim eksen araligi',s*C[0]['x'],GEO['W']/2-GEO['ROW']/2);chk(*A,'bitmis delik (-0.08) - pim kosegeni (0.64x1.414) payi',GEO['PTH_HOLE']-.08-.64*2**.5,.015,.001)
f='SOIC-8-1EP_3.9x4.9mm_P1.27mm_EP2.41x3.3mm';P=pads(f);A=('U3','TP4056-42-ESOP8',f,'JEDEC MS-012 8 pin; EP olcusu KiCad TP4056-42-ESOP8 sembolunun footprint onerisi')
chk(*A,'sinyal pad sayisi',len([p for p in P if p['n'] in '12345678' and p['n']]),8,0);chk(*A,'adim',g(P,'2')['y']-g(P,'1')['y'],1.27);chk(*A,'pin1 sol ust, pin8 sag ust',float(g(P,'1')['x']<0 and g(P,'1')['y']<0 and g(P,'8')['x']>0 and g(P,'8')['y']<0),1,0);chk(*A,'pad disi toplam >= 6.2 bacak acikligi',float(g(P,'8')['x']+g(P,'8')['w']/2-g(P,'1')['x']+g(P,'1')['w']/2>=6.2),1,0)
f='SOT-23';P=pads(f);A=('Q1,Q2','AO3401A',f,'JEDEC TO-236; AOS AO3401A (1 G, 2 S, 3 D)');chk(*A,'pin1-pin2 adimi',g(P,'2')['y']-g(P,'1')['y'],1.9);chk(*A,'pin3 karsi tarafta ve ortada',g(P,'3')['y'],0)
f='XH2.54_SMD_1x02_Horizontal';P=pads(f);A=('J4','L-KLS1-2.50-02-RM-R / ZX-XH2.54-2PWT',f,'JST eXH s.3 SMT deseni, 2 devreye uyarlandi'); M=[p for p in P if p['n']=='MP']
chk(*A,'adim',g(P,'2')['x']-g(P,'1')['x'],2.5);chk(*A,'pin pad eni',g(P,'1')['w'],1.3);chk(*A,'pin pad boyu 11-6.5',g(P,'1')['h'],4.5);chk(*A,'tutucu pad eni',M[0]['w'],1.8);chk(*A,'tutucu pad boyu',M[0]['h'],3.9);chk(*A,'pin merkezi - tutucu ic kenari',abs(M[1]['x'])-.9-1.25,2.3);chk(*A,'toplam boy',max(p['y']+p['h']/2 for p in P)-min(p['y']-p['h']/2 for p in P),11.0);chk(*A,'Megastar tutucu dis eni 10.0 pad icinde',float(M[1]['x']+.9>=5.0),1,0)
f='LED_WS2812B_PLCC4_5.0x5.0mm_P3.2mm';P=pads(f);A=('D8','IN-PI55TATPRPGPB',f,'Inolux IN-PI55TAT v1.1 s.2');chk(*A,'pin1 VDD sol ust',float(g(P,'1')['x']<0 and g(P,'1')['y']<0),1,0);chk(*A,'pin3 VSS sag alt',float(g(P,'3')['x']>0 and g(P,'3')['y']>0),1,0);chk(*A,'pad disi toplam >= 5.4',float(g(P,'3')['x']+g(P,'3')['w']/2-g(P,'1')['x']+g(P,'1')['w']/2>=5.4),1,0);chk(*A,'sira araligi (parca 3.2)',g(P,'2')['y']-g(P,'1')['y'],3.2,.12)
f='SOT-23-6';P=pads(f);A=('D1','USBLC6-2SC6',f,'JEDEC MO-178AB; ST USBLC6-2 SOT23-6L')
chk(*A,'adim',g(P,'2')['y']-g(P,'1')['y'],.95);chk(*A,'pin1-pin6 karsilikli (y farki)',g(P,'6')['y']-g(P,'1')['y'],0)
for r,f,m in(('C1-C3','C_0805_2012Metric','Samsung CL21'),('C4-C11','C_0402_1005Metric','Samsung CL05 / Murata GRM155'),('R1-R14','R_0402_1005Metric','Yageo RC0402'),('D2,D3,D6','LED_0603_1608Metric','LTST-C190'),('F1','Fuse_1206_3216Metric','KMC3S110RY')):
    P=pads(f);A=(r,m,f,'EIA kasa');L=3.2 if '1206' in f else 2.0 if '0805' in f else 1.6 if '0603' in f else 1.0;chk(*A,f'pad disi aciklik >= govde boyu {L}',float(P[1]['x']+P[1]['w']/2-(P[0]['x']-P[0]['w']/2)>=L),1,0)
with open(ROOT+'/Validation/Mechanical/FOOTPRINT_CHECK.csv','w',encoding='utf-8-sig',newline='') as h: w=csv.writer(h,delimiter=';');w.writerow(['Ref','MPN','Footprint','Kaynak','Olcu','Footprint degeri','Cizim degeri','Tolerans','Sonuc']);w.writerows(R)
b=[r for r in R if r[-1]!='UYGUN'];print(len(R),'olcu,',len(b),'fark');[print(x) for x in b]
