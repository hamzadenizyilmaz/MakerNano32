"""Netlisti, uretici pin tablolarindan BAGIMSIZ yazilmis beklenti listesiyle karsilastirir."""
import sys,csv,os
from sx import *
from build_lib import ROOT
# ESP32-S3-WROOM-1 datasheet v1.8 Sekil 9-1'den elle aktarilan pin no -> IO
U1={1:'GND',2:'3V3',3:'EN',4:4,5:5,6:6,7:7,8:15,9:16,10:17,11:18,12:8,13:'D-',14:'D+',15:3,16:46,17:9,18:10,19:11,20:12,21:None,22:None,23:21,24:47,25:48,26:45,27:0,28:35,29:36,30:37,31:38,32:39,33:40,34:41,35:42,36:44,37:43,38:2,39:1,40:'GND',41:'GND'}
t=parse(open(sys.argv[1],encoding='utf8').read()); net={}
for n in find(one(t,'nets'),'net'):
    for k in find(n,'node'): net[(one(k,'ref')[1],one(k,'pin')[1])]=one(n,'name')[1].lstrip('/')
E=[]
def eq(a,b,m):
    if a!=b: E.append(f'{m}: beklenen {b}, bulunan {a}')
for p,v in U1.items():
    g=net.get(('U1',str(p)))
    if v is None: 
        if not(g or '').startswith('unconnected'): E.append(f'U1.{p} NC degil: {g}')
    else: eq(g,{'GND':'GND','3V3':'+3V3','EN':'EN','D-':'USB_D_N','D+':'USB_D_P'}.get(v,f'GPIO{v}'),f'U1.{p}')
cnt=0;gp=set()
for r in csv.DictReader(open(os.path.join(ROOT,'Documentation/source/site_pinout_rev0.1.csv'),encoding='utf-8-sig')):
    cnt+=1; g=r['GPIO']; w=g if g else {'3V3':'+3V3','EN / RESET':'EN','GND':'GND','5V / VBUS':'SYS_5V'}[r['Name']]
    eq(net.get((r['HeaderSide'][:2],r['HeaderPin'])),w,f"{r['HeaderSide'][:2]}.{r['HeaderPin']}")
    if g: gp.add(g)
eq(cnt,36,'temas'); eq(len(gp),31,'farkli GPIO')
for g in gp:
    if not any(v==g and k[0]=='U1' for k,v in net.items()): E.append(g+' modulde yok')
X={'J3':{'A1':'GND','A12':'GND','B1':'GND','B12':'GND','SH':'GND','A4':'USB_VBUS','A9':'USB_VBUS','B4':'USB_VBUS','B9':'USB_VBUS','A5':'CC1','B5':'CC2','A6':'USB_CONN_P','B6':'USB_CONN_P','A7':'USB_CONN_N','B7':'USB_CONN_N'},
'D1':{'1':'USB_CONN_N','6':'USB_CONN_N','3':'USB_CONN_P','4':'USB_CONN_P','2':'GND','5':'SYS_5V'},'D5':{'1':'USB_VBUS','2':'GND'},
# TPS629210 SLVSGE0B s.3: 1 FB/VSET (acik=3.3 V), 2 PG, 3 VOS, 4 SW, 5 GND, 6 VIN, 7 EN, 8 MODE/S-CONF
'U2':{'3':'+3V3','4':'SW','5':'GND','6':'VSYS','7':'VSYS','8':'MODE'},'D4':{'1':'SYS_5V','2':'VBUS_F'},
# TP4056 (Top Power): 1 TEMP,2 PROG,3 GND,4 VCC,5 BAT,6 /STDBY,7 /CHRG,8 CE,9 EP. RGB (Inolux/WS2812B): 1 VDD,2 DOUT,3 VSS,4 DIN. AO3401A: 1 G,2 S,3 D
'U3':{'1':'GND','2':'PROG','3':'GND','4':'VBUS_F','5':'VBAT','7':'CHG','8':'SYS_5V','9':'GND'},'D7':{'1':'VSYS','2':'SYS_5V'},'Q2':{'1':'SYS_5V','2':'VSYS','3':'VBAT'},'D8':{'1':'VSYS','3':'GND','4':'RGB_DIN'},
'Q1':{'1':'GND','2':'VBAT','3':'BAT_IN'},'J4':{'1':'BAT_IN','2':'GND'},'D6':{'1':'CHG','2':'LED_CHG_A'},
'D2':{'1':'GND','2':'LED_PWR_A'},'D3':{'1':'GND','2':'LED_USR_A'},'SW1':{'1':'GND','2':'EN'},'SW2':{'1':'GND','2':'GPIO0'}}
for r,d in X.items():
    for p,w in d.items(): eq(net.get((r,p)),w,f'{r}.{p}')
for r,w in {'F1':{'USB_VBUS','VBUS_F'},'R9':{'USB_VBUS','GND'},'R10':{'MODE','GND'},'L1':{'SW','+3V3'},'C1':{'VSYS','GND'},'C7':{'VSYS','GND'},'C10':{'SYS_5V','GND'},'C8':{'VBUS_F','GND'},'C9':{'VBAT','GND'},'C11':{'VSYS','GND'},'R11':{'SYS_5V','GND'},'R12':{'PROG','GND'},'R13':{'GPIO21','RGB_DIN'},'R14':{'SYS_5V','LED_CHG_A'},'C2':{'+3V3','GND'},'C3':{'+3V3','GND'},'C4':{'+3V3','GND'},'C5':{'EN','GND'},'C6':{'USB_VBUS','GND'},'R1':{'CC1','GND'},'R2':{'CC2','GND'},'R3':{'USB_CONN_N','USB_D_N'},'R4':{'USB_CONN_P','USB_D_P'},'R5':{'+3V3','EN'},'R6':{'+3V3','GPIO0'},'R7':{'+3V3','LED_PWR_A'},'R8':{'GPIO4','LED_USR_A'}}.items(): eq({net.get((r,'1')),net.get((r,'2'))},w,r)
for q in('1','2'):
    if not(net.get(('U2',q)) or '').startswith('unconnected'): E.append(f'U2.{q} acik degil')
[E.append(f'{r}.{p} acik degil') for r,p in(('U3','6'),('D8','2')) if not(net.get((r,p)) or '').startswith('unconnected')]
print('temas',cnt,'farkli GPIO',len(gp),'HATA' if E else 'NETLIST DOGRU'); print('\n'.join(E)); sys.exit(bool(E))
