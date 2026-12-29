"""MakerNano32 rev1.2 sema ureticisi. Kaynak: Documentation/source/parts.json + site pinout CSV."""
import os,sys,json,uuid,math
from sx import *
from build_lib import BLOK,ROOT,HW,SRC,SYF,pinmap
D=json.load(open(os.path.join(SRC,'parts.json'),encoding='utf8'))
NS=uuid.UUID('6f1d2c1e-32a0-4b32-9e32-4d616b657233'); cnt={}
def U(k): cnt[k]=cnt.get(k,0)+1; return Q(str(uuid.uuid5(NS,f'{k}#{cnt[k]}')))
LIB=parse(open(SYF,encoding='utf8').read()); SYM={s[1]:s for s in find(LIB,'symbol')}
RID=U('root'); body=[]; used=set(); inst={}; G=lambda v:f'{v:.4f}'.rstrip('0').rstrip('.')
part={r:p for p in D['parts'] for r in p['refs']}
def pins(sym):
    r={}
    for u in find(SYM[sym],'symbol'):
        for p in find(u,'pin'): a=one(p,'at'); r[one(p,'number')[1]]=(float(a[1]),float(a[2]),int(float(a[3])) if len(a)>3 else 0)
    return r
def rot(x,y,a):
    c={0:(1,0),90:(0,1),180:(-1,0),270:(0,-1)}[a%360]; return x*c[0]-y*c[1],x*c[1]+y*c[0]
def T(k,v,x,y,hide=False,just=None,a=0):
    e=['effects',['font',['size','1.27','1.27']]]
    if just: e.append(['justify',just])
    p=['property',Q(k),Q(v),['at',G(x),G(y),str(a)],e]
    if hide: p.insert(4,['hide','yes'])
    return p
def put(ref,sym,x,y,a=0,value=None,ro=(0,-5.08),vo=(0,5.08),just=None,power=False):
    used.add(sym); P=part.get(ref,{}); v=value or P.get('value',sym)
    s=['symbol',['lib_id',Q('MakerNano32:'+sym)],['at',G(x),G(y),str(a)],['unit','1'],['exclude_from_sim','no'],['in_bom','no' if power else 'yes'],['on_board','yes'],['dnp','no'],['uuid',U('s'+ref)]]
    q=90 if a in(90,270) else 0
    if a==90 and just: just={'left':'right','right':'left'}[just]
    s.append(T('Reference',ref,x+ro[0],y+ro[1],power,just,q)); s.append(T('Value',v,x+vo[0],y+vo[1],False,just,q))
    s.append(T('Footprint','MakerNano32:'+(P['fp'][:-1]+'2' if ref=='J2' else P['fp']) if P else '',x,y,True)); s.append(T('Datasheet',P.get('ds',''),x,y,True)); s.append(T('Description',P.get('why',''),x,y,True))
    if P:
        for k,f in(('MPN','mpn'),('Manufacturer','mfr'),('Mount','mount'),('Vendor','vendor'),('VendorSKU','sku'),('VendorURL','url')): s.append(T(k,P.get(f,''),x,y,True))
    for n in pins(sym): s.append(['pin',Q(n),['uuid',U('p'+ref)]])
    s.append(['instances',['project',Q('MakerNano32'),['path',Q('/'+RID),['reference',Q(ref)],['unit','1']]]])
    body.append(s); inst[ref]=(sym,x,y,a)
def pin(ref,n):
    sym,x,y,a=inst[ref]; px,py,pa=pins(sym)[str(n)]; rx,ry=rot(px,py,a); d=(pa+a+180)%360
    return round(x+rx,4),round(y-ry,4),d
def wire(*pts):
    for a,b in zip(pts,pts[1:]):
        if a!=b: body.append(['wire',['pts',['xy',G(a[0]),G(a[1])],['xy',G(b[0]),G(b[1])]],['stroke',['width','0'],['type','default']],['uuid',U('w')]])
def junc(x,y): body.append(['junction',['at',G(x),G(y)],['diameter','0'],['color','0','0','0','0'],['uuid',U('j')]])
def nc(ref,n): x,y,_=pin(ref,n); body.append(['no_connect',['at',G(x),G(y)],['uuid',U('n')]])
pw=[0]
def power(net,x,y,d):
    """d: disari yon (derece)"""
    pw[0]+=1; a=(d+90)%360 if net=='GND' else (d-90)%360
    dx,dy={0:(4.2,0),90:(0,-3.6),180:(-4.2,0),270:(0,3.6)}[d]; put(f'#PWR{pw[0]:02d}',net,x,y,a,net,(0,0),(dx,dy),{0:'left',180:'right'}.get(d),True)
def label(net,x,y,d):
    body.append(['label',Q(net),['at',G(x),G(y),str(d)],['effects',['font',['size','1.27','1.27']],['justify','left' if d in(0,90) else 'right','bottom']],['uuid',U('l')]])
def stub(ref,n,net,L=5.08):
    x,y,d=pin(ref,n); dx,dy={0:(1,0),90:(0,-1),180:(-1,0),270:(0,1)}[d]
    e=(round(x+dx*L,4),round(y+dy*L,4)); wire((x,y),e)
    if net in('GND','+3V3','SYS_5V'): power(net,*e,d)
    else: label(net,*e,d)
def text(t,x,y,s=1.27): body.append(['text',Q(t),['exclude_from_sim','no'],['at',G(x),G(y),'0'],['effects',['font',['size',str(s),str(s)]],['justify','left','top']],['uuid',U('t')]])
def frame(t,x1,y1,x2,y2):
    body.append(['rectangle',['start',G(x1),G(y1)],['end',G(x2),G(y2)],['stroke',['width','0.15'],['type','dash']],['fill',['type','none']],['uuid',U('r')]]); text(t,x1+1.27,y1+1.27,2)
R_=dict(ro=(2.54,-1.27),vo=(2.54,1.27),just='left')
# ---------------- USB ----------------
frame('1  USB-C / CC / ESD',12.7,12.7,160.02,111.76)
put('J3','USB_C_Receptacle_USB2.0_16P',38.1,50.8,0,ro=(-7.62,-20.32),vo=(5.08,-20.32))
stub('J3','A4','USB_VBUS'); stub('J3','A5','CC1'); stub('J3','B5','CC2')
for n in('A6','B6'): stub('J3',n,'USB_CONN_P',7.62)
for n in('A7','B7'): stub('J3',n,'USB_CONN_N',7.62)
nc('J3','A8');nc('J3','B8');stub('J3','A1','GND',2.54);stub('J3','SH','GND',2.54)
put('R1','R',83.82,40.64,0,**R_);stub('R1',1,'CC1',2.54);stub('R1',2,'GND',2.54)
put('R2','R',101.6,40.64,0,**R_);stub('R2',1,'CC2',2.54);stub('R2',2,'GND',2.54)
put('C6','C',116.84,40.64,0,**R_);stub('C6',1,'USB_VBUS',2.54);stub('C6',2,'GND',2.54)
put('R9','R',137.16,40.64,0,**R_);stub('R9',1,'USB_VBUS',2.54);stub('R9',2,'GND',2.54)
put('D1','USBLC6-2SC6',100.33,68.58,0,ro=(6.35,-5.08),vo=(10.16,5.08))
stub('D1',1,'USB_CONN_N',7.62);stub('D1',6,'USB_CONN_N',7.62);stub('D1',3,'USB_CONN_P',7.62);stub('D1',4,'USB_CONN_P',7.62);stub('D1',2,'GND',2.54);stub('D1',5,'SYS_5V',2.54)
put('D5','D_Zener',137.16,71.12,270,ro=(3.81,-1.27),vo=(3.81,1.27),just='left');stub('D5',1,'USB_VBUS',2.54);stub('D5',2,'GND',2.54)
put('R3','R',58.42,86.36,90,ro=(0,-2.54),vo=(0,2.54));stub('R3',1,'USB_CONN_N');stub('R3',2,'USB_D_N')
put('R4','R',58.42,96.52,90,ro=(0,-2.54),vo=(0,2.54));stub('R4',1,'USB_CONN_P');stub('R4',2,'USB_D_P')
text('D- = kanal 1 (pin 1+6), D+ = kanal 2 (pin 3+4): hat D1 icinden gecer, dal yok.\nD1.5 = SYS_5V: harici beslemede D+ cekmesi bos VBUS hattini yukseltmesin; VBUS icin D5.\nCC1/CC2 ayri 5.1k Rd; PD yok, 5 V sink. R3/R4 modul pad 13/14 yaninda.',17.78,102.87)
# ---------------- GUC ----------------
frame('2  GUC: PTC -> SCHOTTKY -> SYS_5V   |   VSYS -> 3V3 BUCK',12.7,116.84,170.18,181.61)
y=139.7
put('F1','Polyfuse',35.56,y,90,ro=(0,-3.81),vo=(0,3.81)); put('D4','D_Schottky',55.88,y,180,ro=(0,-3.81),vo=(0,3.81))
a,b_=sorted((pin('F1',1),pin('F1',2))); stub('F1',1 if pin('F1',1)==a else 2,'USB_VBUS'); an=pin('D4',2); k=pin('D4',1)
wire(b_[:2],an[:2]); label('VBUS_F',41.91,y,0)
put('#FLG04','PWR_FLAG',50.8,y,0,None,(0,0),(0,3.81),None,True) if 0 else None
wire(k[:2],(62.23,y),(66.04,y)); wire((62.23,y),(62.23,y-3.81)); junc(62.23,y); power('SYS_5V',62.23,y-3.81,90); put('#FLG01','PWR_FLAG',66.04,y,0,None,(0,0),(0,-3.81),None,True)
put('D7','D_Schottky',69.85,162.56,180,ro=(0,-3.81),vo=(0,3.81)); stub('D7',2,'SYS_5V',2.54); stub('D7',1,'VSYS',5.08); put('C10','C',129.54,162.56,0,**R_); stub('C10',1,'SYS_5V',2.54); stub('C10',2,'GND',2.54)
put('#FLG05','PWR_FLAG',85.09,162.56,0,None,(0,0),(0,-3.81),None,True); wire((85.09,162.56),(85.09,165.1)); label('VSYS',85.09,165.1,270); put('#FLG04','PWR_FLAG',114.3,162.56,0,None,(0,0),(0,-3.81),None,True); wire((114.3,162.56),(114.3,165.1)); label('VBUS_F',114.3,165.1,270)
put('C1','C',76.2,y+7.62,0,**R_); put('C7','C',91.44,y+7.62,0,ro=(2.54,2.54),vo=(2.54,5.08),just='left'); put('U2','TPS629210DRL',115.57,y+5.08,0,ro=(0,-10.16),vo=(0,7.62))
vi=pin('U2',6); en=pin('U2',7); md=pin('U2',8); wire((73.66,y),(76.2,y),(91.44,y),(99.06,y),vi[:2]); label('VSYS',73.66,y,0)
for x_,c_ in((76.2,'C1'),(91.44,'C7')): wire((x_,y),pin(c_,1)[:2]); junc(x_,y); stub(c_,2,'GND',2.54)
wire((99.06,y),(99.06,en[1]),en[:2]); junc(99.06,y); stub('U2',8,'MODE',2.54); put('R10','R',43.18,154.94,0,**R_); stub('R10',1,'MODE',2.54); stub('R10',2,'GND',2.54); stub('U2',5,'GND',2.54)
sw=pin('U2',4); vos=pin('U2',3); nc('U2',2); nc('U2',1); put('L1','L',135.89,y,90,ro=(0,-2.54),vo=(0,2.54)); l1,l2=sorted((pin('L1',1),pin('L1',2))); wire(sw[:2],l1[:2]); label('SW',128.27,y,0); XO=144.78
wire(l2[:2],(XO,y)); wire(vos[:2],(129.54,vos[1]),(129.54,y+15.24),(XO,y+15.24),(XO,y)); junc(XO,y)
put('C2','C',149.86,y+7.62,0,**R_); put('C3','C',160.02,y+7.62,0,**R_); wire((XO,y),(149.86,y),(154.94,y),(160.02,y),(165.1,y))
for x_,c_ in((149.86,'C2'),(160.02,'C3')): wire((x_,y),pin(c_,1)[:2]); junc(x_,y); stub(c_,2,'GND',2.54)
wire((154.94,y),(154.94,y-3.81)); junc(154.94,y); power('+3V3',154.94,y-3.81,90); put('#FLG02','PWR_FLAG',165.1,y,0,None,(0,0),(0,-3.81),None,True)
put('#FLG03','PWR_FLAG',147.32,162.56,0,None,(0,0),(0,-3.81),None,True);wire((147.32,162.56),(147.32,165.1));power('GND',147.32,165.1,270)
text('SYS_5V = J2.01 (5V): USB varken cikis, USB yokken harici 4.75-5.5 V giris. D4 USB yonunu keser.\nVSYS = U2 girisi: D7 (USB / 5V) ya da Q2 (pil). U2: VSET acik = 3.3 V, R10 = 1 MHz. 3V3 yalniz cikistir.',17.78,172.72)
# ---------------- MODUL ----------------
frame('3  ESP32-S3-WROOM-1-N16',175.26,12.7,284.48,180.34)
put('U1','ESP32-S3-WROOM-1',228.6,88.9,0,ro=(-7.62,-31.75),vo=(11.43,-31.75))
m={'0':27,'1':39,'2':38,'3':15,'4':4,'5':5,'6':6,'7':7,'8':12,'9':17,'10':18,'11':19,'12':20,'15':8,'16':9,'17':10,'18':11,'35':28,'36':29,'37':30,'38':31,'39':32,'40':33,'41':34,'42':35,'43':37,'44':36,'45':26,'46':16,'47':24,'48':25}
for g,n in m.items(): stub('U1',n,'GPIO'+g,7.62)
stub('U1',3,'EN',7.62);stub('U1',13,'USB_D_N',7.62);stub('U1',14,'USB_D_P',7.62)
for n in(21,22): nc('U1',n)
stub('U1',23,'GPIO21',7.62)
stub('U1',2,'+3V3',5.08);stub('U1',1,'GND',5.08)
for r,x in(('C4',193.04),): put(r,'C',x,35.56,0,**R_);stub(r,1,'+3V3',2.54);stub(r,2,'GND',2.54)
text('C4: modul pad 1-2 uzerinde (en kisa dongu). C2 + C3 bulk 3V3 duzleminde.\nPad 21/22 (GPIO13/14): baslik planinda yok, bilincli NC. Pad 23 (GPIO21): RGB.\nN16: Quad flash, PSRAM yok; GPIO35/36/37 kullanilabilir.',180.34,157.48)
# ---------------- RESET / BOOT / LED ----------------
frame('4  RESET / BOOT / LED',12.7,185.42,284.48,241.3)
put('R5','R',30.48,205.74,0,**R_);stub('R5',1,'+3V3',2.54);stub('R5',2,'EN',5.08)
put('C5','C',50.8,205.74,0,**R_);stub('C5',1,'EN',5.08);stub('C5',2,'GND',2.54)
put('SW1','SW_Push',83.82,205.74,0,value='RESET',ro=(0,-5.08),vo=(0,3.81));stub('SW1',1,'GND');stub('SW1',2,'EN')
put('R6','R',111.76,205.74,0,**R_);stub('R6',1,'+3V3',2.54);stub('R6',2,'GPIO0',7.62)
put('SW2','SW_Push',142.24,205.74,0,value='BOOT',ro=(0,-5.08),vo=(0,3.81));stub('SW2',1,'GND');stub('SW2',2,'GPIO0',7.62)
for r,d,x,n in(('R7','D2',185.42,'+3V3'),('R8','D3',228.6,'GPIO4')):
    put(r,'R',x,200.66,0,**R_);put(d,'LED',x,213.36,90,ro=(3.81,-1.27),vo=(3.81,1.27),just='left');stub(r,1,n,5.08 if n!='+3V3' else 2.54);wire(pin(r,2)[:2],pin(d,2)[:2]);label('LED_PWR_A' if r=='R7' else 'LED_USR_A',x,207.01,0);stub(d,1,'GND',2.54)
text('EN: tau = 10k x 1uF = 10 ms. BOOT basiliyken RESET: USB indirme modu.\nD3 aktif-yuksek; GPIO4 harici kullanimda R8+D3 yuku vardir.',17.78,231.14)
# ---------------- LI-PO / RGB ----------------
frame('6  LI-PO SARJ (SOP-8) + PIL YOLU',12.7,246.38,284.48,284.48)
put('J4','Conn_01x02',33.02,265.43,180,ro=(0,-6.35),vo=(0,6.35)); stub('J4',1,'BAT_IN',10.16); stub('J4',2,'GND',2.54)
put('Q1','Q_PMOS_GSD',67.31,265.43,0,ro=(5.08,-1.27),vo=(5.08,1.27),just='left'); stub('Q1',3,'BAT_IN',2.54); stub('Q1',2,'VBAT',2.54); stub('Q1',1,'GND',2.54)
put('Q2','Q_PMOS_GSD',102.87,265.43,0,ro=(5.08,-1.27),vo=(5.08,1.27),just='left'); stub('Q2',3,'VBAT',2.54); stub('Q2',2,'VSYS',2.54); stub('Q2',1,'SYS_5V',2.54)
put('R11','R',129.54,265.43,0,**R_); stub('R11',1,'SYS_5V',2.54); stub('R11',2,'GND',2.54)
put('U3','TP4056-42-ESOP8',172.72,265.43,0,ro=(7.62,-10.16),vo=(6.35,11.43),just='left')
stub('U3',4,'VBUS_F',1.27); stub('U3',3,'GND',1.27); x9,y9,_=pin('U3',9); x3,y3,_=pin('U3',3); wire((x9,y9),(x9,y9+1.27),(x3,y3+1.27)); stub('U3',8,'SYS_5V',2.54); stub('U3',7,'CHG',5.08); nc('U3',6); stub('U3',5,'VBAT',2.54); stub('U3',1,'GND',2.54); stub('U3',2,'PROG',10.16)
for r,k_,x_,l in(('R12','R',205.74,'PROG'),('C8','C',220.98,'VBUS_F'),('C9','C',237.49,'VBAT')): put(r,k_,x_,265.43,0,**R_); stub(r,1,l,2.54); stub(r,2,'GND',2.54)
put('R14','R',254.0,257.81,0,**R_); put('D6','LED',254.0,267.97,90,ro=(3.81,-1.27),vo=(3.81,1.27),just='left'); stub('R14',1,'SYS_5V',1.27); wire(pin('R14',2)[:2],pin('D6',2)[:2]); label('LED_CHG_A',254.0,263.0,0); stub('D6',1,'CHG',2.54)
frame('7  RGB LED (WS2812B uyumlu)',289.56,185.42,407.67,246.38)
put('R13','R',309.88,212.09,90,ro=(0,-2.54),vo=(0,2.54)); stub('R13',1,'GPIO21',5.08)
put('D8','WS2812B',335.28,212.09,0,ro=(5.08,-7.62),vo=(5.08,8.89),just='left'); wire(pin('R13',2)[:2],pin('D8',4)[:2]); label('RGB_DIN',317.5,212.09,0); stub('D8',1,'VSYS',2.54); stub('D8',3,'GND',2.54); nc('D8',2)
put('C11','C',368.3,212.09,0,**R_); stub('C11',1,'VSYS',2.54); stub('C11',2,'GND',2.54)
text('J4.1 = pil ARTI, J4.2 = EKSI. Tek hucreli 3.7 V / 4.2 V, koruma devreli, en az 400 mAh Li-Po.\nQ1 ters pilde akimi keser. Q2, USB / 5V gelince pili ayirir (gecit SYS_5V).\nSarj yalniz USB varken: 1200 / 3.9k = 308 mA. CHG yanik = sarj oluyor.\nU3 TEMP = GND: pil sicakligi izlenmez, 0-45 C disinda sarj etmeyin.\nRGB: GPIO21 (baslikta yok). VSYS 3.5 V altinda renkler solabilir.',293.37,229.87)
# ---------------- BASLIKLAR ----------------
frame('5  KENAR BAGLANTILARI: 36 PTH + 36 YARIM DELIK',289.56,12.7,407.67,180.34)
pm=pinmap()
for j,x in(('J1',325.12),('J2',381.0)):
    put(j,'HDR_'+j,x,63.5,0,ro=(0,-26.67),vo=(0,26.67))
    for n in range(1,19): stub(j,n,pm[(j,n)],{'+3V3':15.24,'SYS_5V':15.24,'GND':12.7}.get(pm[(j,n)],5.08))
text('Tum GPIO: 3.3 V mantik, 5 V TOLERANSLI DEGIL.\nGPIO0/3/45/46 strapping pinleridir.\nJ2.01 (5V) yonu icin blok 2 notuna bakin.\nHer pin numarasi iki fiziksel kontaktir: ic tam delik + kenar yarim deligi.\nMontaj A: THT baslik.  Montaj B: tasiyiciya lehim.',294.64,104.14)
sch=['kicad_sch',['version','20250114'],['generator',Q('eeschema')],['generator_version',Q('9.0')],['uuid',RID],['paper',Q('A3')],
 ['title_block',['title',Q(BLOK['title'])],['date',Q(BLOK['date'])],['rev',Q(BLOK['rev'])],['company',Q(BLOK['company'])],*[['comment',str(k+1),Q(v)] for k,v in enumerate(BLOK['yorum'])]]]
ls=['lib_symbols']
for n in sorted(used):
    c=parse(dump(SYM[n])); c[1]=Q('MakerNano32:'+n); ls.append(c)
sch.append(ls); sch+=body; sch.append(['sheet_instances',['path',Q('/'),['page',Q('1')]]]); sch.append(['embedded_fonts','no'])
out=sys.argv[1] if len(sys.argv)>1 else HW+'/MakerNano32.kicad_sch'
open(out,'w',encoding='utf8',newline='\n').write(dump(sch)+'\n'); print('sema',out,len(inst))
