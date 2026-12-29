"""MakerNano32 rev1.2 PCB. build_pcb.py place|apply <cikti.kicad_pcb> <netlist> [rota.json]
Yerel koordinat: x=0 kart ekseni, y=0 ust kenar, y asagi (USB) pozitif; mm."""
import os,sys,json,math,numpy as np,shapely,pcbnew as K
from shapely.geometry import Point,LineString,box,Polygon
from shapely.ops import unary_union
from sx import *
from build_lib import BLOK,KI,HW,FPD,GEO,L_FP,pinmap
MODE,OUT,NET=sys.argv[1:4]; ROUTE=sys.argv[4] if len(sys.argv)>4 else None
W,H,ROW,Y1,PI,TH=[GEO[k] for k in('W','H','ROW','Y1','PITCH','T')]; OX,OY=144.9,74.55; HWx=W/2; HX=ROW/2
mm=K.FromMM; V=lambda x,y:K.VECTOR2I(mm(OX+x),mm(OY+y)); F,B,I1,I2=K.F_Cu,K.B_Cu,K.In1_Cu,K.In2_Cu
lx=lambda n:n/1e6-OX; ly=lambda n:n/1e6-OY; gy=lambda n:Y1+PI*(n-1)
UY=6.5; py=lambda n:UY-5.26+1.27*(n-1)      # sol sira pad n; sag sira pad 41-n ayni y
VD,VH=.5,.3; SW_=.15                        # gecis ve sinyal izi
UW,UG=.22,.15                               # USB cifti 89.2 ohm (JLC04101H-7628, h=0.2104, yan GND 0.20)
YB=30.4; US=-4.75; YD=39.3; jy=H-3.675-3.68; YJ4=36.9     # YB,US: U2 merkezi; jy: USB pad merkezi; YJ4: arka soket merkezi
PLACE={'U1':(0,UY,0),'J1':(-HX,Y1,0),'J2':(HX,Y1,0),'J3':(0,H-3.675,0),'C4':(-10.65,2.87,180),'R4':(-6.9,21.45,180),'R3':(-6.9,22.45,180),
'C2':(-7.9,25.3,90),'C3':(-4.9,25.3,90),'L1':(US-3.05,YB+1,180),'U2':(US,YB,0),'C7':(US+1.9,YB+.1,270),'C1':(-1.35,YB+.5,270),'R10':(-3.3,YB-1.9,0),
'SW1':(3.7,25.2,270),'SW2':(8.0,25.2,270),'R5':(2.7,28.2,0),'C5':(4.7,28.2,0),'R6':(8.0,28.2,0),'Q1':(3.9,31.2,180),'Q2':(8.0,31.2,180),'C9':(6.05,33.2,180),'R11':(-12.45,47.2,270),
'D8':(-6.35,37.2,0),'C11':(-8.6,33.9,0),'R13':(-3.0,33.9,180),
'D3':(3.3,36.75,270),'D2':(5.9,36.75,270),'D6':(8.5,36.75,270),'R8':(3.3,39.35,90),'R7':(5.9,39.35,90),'R14':(8.5,39.35,90),
'D1':(0,39.3,90),'R1':(-2.6,41.22,90),'R2':(2.6,41.22,90),'R9':(-3.9,40.9,90),'C6':(-4.9,40.9,90),'D5':(-7.6,42.95,270),'D7':(7.52,43.3,180),
'F1':(-6.25,48.3,270),'D4':(-9.1,48.25,270),'C10':(-11.35,47.2,270),'U3':(9.65,48.15,0),'R12':(5.45,47.3,90),'C8':(5.45,49.4,90),'J4':(0,YJ4,0)}
b=K.NewBoard(OUT); b.SetCopperLayerCount(4); b.GetDesignSettings().SetBoardThickness(mm(TH))
tb=b.GetTitleBlock(); tb.SetTitle(BLOK['title']); tb.SetRevision(BLOK['rev']); tb.SetDate(BLOK['date']); tb.SetCompany(BLOK['company']); [tb.SetComment(k,v) for k,v in enumerate(BLOK['yorum'])]; b.SetTitleBlock(tb)
nl=parse(open(NET,encoding='utf8').read()); nets={}; pads={}
for n in find(one(nl,'nets'),'net'):
    nm=str(one(n,'name')[1]); ni=K.NETINFO_ITEM(b,nm); b.Add(ni); nets[nm]=ni
    for k in find(n,'node'): pads[(str(one(k,'ref')[1]),str(one(k,'pin')[1]))]=nm
N=lambda s: nets[s] if s in nets else nets['/'+s]
for c in find(one(nl,'components'),'comp'):
    r=str(one(c,'ref')[1]); fpn=str(one(c,'footprint')[1]).split(':')[1]
    fp=K.FootprintLoad(FPD,fpn); fp.SetFPID(K.LIB_ID('MakerNano32',fpn)); fp.SetReference(r); fp.SetValue(str(one(c,'value')[1]))
    fp.SetPath(K.KIID_PATH(one(one(c,'sheetpath'),'tstamps')[1]+one(c,'tstamps')[1])); fp.SetSheetname('/'); fp.SetSheetfile('MakerNano32.kicad_sch')
    for f in find(one(c,'fields'),'field') if one(c,'fields') else []:
        nm=str(one(f,'name')[1]); v=str(f[2]) if len(f)>2 else ''
        if nm=='Footprint': continue
        if nm=='Datasheet': fp.GetField(K.FIELD_T_DATASHEET).SetText(v); continue
        if nm=='Description': fp.GetField(K.FIELD_T_DESCRIPTION).SetText(v); continue
        fp.SetField(nm,v); [q.SetVisible(False) for q in fp.GetFields() if q.GetName()==nm]
    x,y,a=PLACE[r]; b.Add(fp); fp.SetPosition(V(x,y)); fp.SetOrientationDegrees(a)
    if r=='J4': fp.Flip(V(x,y),K.FLIP_DIRECTION_LEFT_RIGHT)
    for p in fp.Pads():
        q=pads.get((r,p.GetNumber()))
        if q: p.SetNet(nets[q])
        if q=='GND' and (r in('U1','U2','U3','D1','J3') or p.GetDrillSizeX()==0): p.SetLocalZoneConnection(K.ZONE_CONNECTION_FULL)
    fp.Value().SetVisible(False); R_=fp.Reference(); R_.SetLayer(K.B_Fab if r=='J4' else K.F_Fab); R_.SetTextSize(K.VECTOR2I(mm(.6),mm(.6))); R_.SetTextThickness(mm(.1)); R_.SetPosition(fp.GetPosition() if r not in('J1','J2') else V(x,H-1)); R_.SetKeepUpright(True)
def shp(t,lay,w): s=K.PCB_SHAPE(b,t); s.SetLayer(lay); s.SetWidth(mm(w)); return s
def line(x1,y1,x2,y2,lay,w): s=shp(K.SHAPE_T_SEGMENT,lay,w); s.SetStart(V(x1,y1)); s.SetEnd(V(x2,y2)); b.Add(s)
def arc(cx,cy,sx,sy,lay,w): s=shp(K.SHAPE_T_ARC,lay,w); s.SetCenter(V(cx,cy)); s.SetStart(V(sx,sy)); s.SetArcAngleAndEnd(K.EDA_ANGLE(90,K.DEGREES_T),True); b.Add(s)
R=.5; E=K.Edge_Cuts; X=HWx
line(-X+R,0,X-R,0,E,.05);line(X,R,X,H-R,E,.05);line(X-R,H,-X+R,H,E,.05);line(-X,H-R,-X,R,E,.05)
arc(-X+R,R,-X,R,E,.05);arc(X-R,R,X-R,0,E,.05);arc(X-R,H-R,X,H-R,E,.05);arc(-X+R,H-R,-X+R,H,E,.05)
def trk(net,lay,w,*pts):
    for p,q in zip(pts,pts[1:]):
        if math.hypot(p[0]-q[0],p[1]-q[1])<1e-4: continue
        t=K.PCB_TRACK(b); t.SetStart(V(*p)); t.SetEnd(V(*q)); t.SetLayer(lay); t.SetWidth(mm(w)); t.SetNet(N(net)); b.Add(t)
def via(net,x,y,d=VD,h=VH): v=K.PCB_VIA(b); v.SetPosition(V(x,y)); v.SetWidth(mm(d)); v.SetDrill(mm(h)); v.SetNet(N(net)); b.Add(v)
pm=pinmap()
for (j,n),v in pm.items():      # tam delik <-> yarim delik, F.Cu + B.Cu
    s=-1 if j=='J1' else 1; y=gy(n)
    for L in(F,B):
        trk(v,L,.44,(s*HX,y),(s*(HWx-.55),y))
        if v in('GND','+3V3','SYS_5V'): trk(v,L,1.0,(s*HX,y),(s*(HWx-.84),y))
for L in(F,B): trk('GND',L,.7,(HX,gy(2)),(HX-1.3,gy(2))); trk('GND',L,.7,(-HX,gy(18)),(-HX+1.3,gy(18)))   # iki GND pini dis katman dolgusuna 0.7 mm ile bagli
# ---- sinyal kacis gecisleri: sinyaller L3'te gider, on ve arka yuz GND kalir ----
ESC={}; PV={}; HAND=set(); BL=I2
nt=lambda n:pads[('U1',str(n))].strip('/')
def esc(n,x,y,*w): ESC[(nt(n),n)]=(x,y); via(nt(n),x,y); trk(nt(n),F,SW_,*w,(x,y))
for n in(4,5,6,7,8,9,10,11,12): esc(n,-7.45,py(n),(-8.75,py(n)))
for n in(39,38,35,34,33,32,31,30,29,28,27): esc(n,7.25,py(41-n),(8.75,py(41-n)))
esc(3,-7.45,py(3),(-8.75,py(3)))
YV=UY+14.0
for n in(15,16,17,18,19,20,23,24,25,26): x=-6.985+1.27*(n-15); esc(n,x,YV,(x,UY+12.5))
# ---- USB: 0 gecis, F.Cu, L2 GND referansli ----
u=UW; p2=(UW+UG)/2; xa=.75; yh=21.95; xn,xp=xa-p2,xa+p2; yp,yn=yh-p2,yh+p2; J3x=0
trk('USB_D_P',F,u,(-8.75,py(14)),(-8.75,20.8),(-8.1,21.45),(-7.41,21.45)); trk('USB_D_N',F,u,(-8.75,py(13)),(-9.4,py(13)),(-9.85,py(13)+.45),(-9.85,18.4),(-9.12,19.13),(-9.12,20.96),(-7.63,22.45),(-7.41,22.45))
trk('USB_CONN_P',F,u,(-6.39,21.45),(-6.1,21.45),(-6.1+(yp-21.45),yp),(xp-.55,yp),(xp,yp+.55),(xp,35.053),(p2,35.053+xp-p2),(p2,35.9),(.95,35.9+.95-p2),(.95,YD+1.1375),(.95,jy-1.1),(.75,jy-.9),(.75,jy))
trk('USB_CONN_N',F,u,(-6.39,22.45),(-6.1,22.45),(-6.1+(22.45-yn),yn),(xn-.4,yn),(xn,yn+.4),(xn,34.9),(-p2,34.9+xn+p2),(-p2,35.9),(-.95,35.9+.95-p2),(-.95,YD+1.1375),(-.95,jy-1.1),(-.75,jy-.9),(-.75,jy))
trk('USB_CONN_N',F,u,(-.75,jy),(-.75,jy+1.1),(.25,jy+1.1),(.25,jy)); trk('USB_CONN_P',F,u,(.75,jy-.9),(-.1,jy-.9),(-.25,jy-.75),(-.25,jy))
trk('CC1',F,.15,(-1.25,jy),(-1.25,jy-.95),(-1.75,jy-1.45),(-2.35,41.73),(-2.6,41.73)); trk('CC2',F,.15,(1.75,jy),(1.75,jy-1.1),(2.13,41.96),(2.6,41.73))
# ---- VBUS ----
for s in(-1,1): trk('USB_VBUS',F,.3,(2.4*s,jy),(2.4*s,jy+.45),(2.15*s,jy+.8),(2.15*s,jy+1.9))
trk('USB_VBUS',F,.5,(-2.05,jy+2.0),(2.05,jy+2.0))
trk('SYS_5V',F,.3,(0,YD-1.1375),(0,YD-2.15)); via('SYS_5V',0,YD-2.15)
for x,y in((-9.45,46.0),(-8.78,46.0),(-8.11,46.0),(5.55,44.75),(6.35,44.75)): via('SYS_5V',x,y)
trk('SYS_5V',F,.2,(8.94,32.15),(8.94,33.1)); via('SYS_5V',8.94,33.1)
trk('SYS_5V',F,.2,(8.5,39.86),(8.5,40.8)); via('SYS_5V',8.5,40.8)
for n,x in(('LED_USR_A',3.3),('LED_PWR_A',5.9),('LED_CHG_A',8.5)): trk(n,F,.3,(x,38.84),(x,37.54))
# ---- GND kisa donusler ----
trk('GND',F,.3,(0,YD+1.1375),(0,YD+2.3)); via('GND',0,YD+2.3)
trk('GND',F,.4,(-8.75,py(1)),(-7.45,py(1))); via('GND',-7.45,py(1)); trk('GND',F,.4,(8.75,py(1)),(7.45,py(1))); via('GND',7.45,py(1))
trk('GND',F,.4,(-11.13,2.87),(-11.75,2.87)); via('GND',-11.75,2.87)
# ---- 3V3: modul, cekmeler, LED ----
trk('+3V3',F,.5,(-8.75,py(2)),(-10.17,2.87)); trk('+3V3',F,.5,(-9.85,2.6),(-10.75,gy(1)+.1),(-HX,gy(1))); trk('+3V3',F,.6,(-8.75,py(2)),(-6.6,py(2)))
for x in(-7.45,-6.6): via('+3V3',x,py(2))
trk('+3V3',F,.2,(2.19,28.2),(1.75,27.76),(1.75,27.5)); via('+3V3',1.75,27.5); trk('+3V3',F,.2,(7.49,28.2),(6.6,28.2),(6.45,28.05),(6.45,27.5)); via('+3V3',6.45,27.5)
trk('+3V3',F,.2,(5.9,39.86),(5.9,40.75),(5.75,40.9)); via('+3V3',5.75,40.9); trk('+3V3',B,.3,(-4.2,27.62),(1.63,27.62),(1.75,27.5))
trk('+3V3',B,.3,(1.75,27.5),(6.45,27.5)); via('+3V3',-6.6,40.3); trk('EN',F,.2,(3.21,28.2),(4.19,28.2))
for y in(28.45,29.35): via('+3V3',-8.8,y)
# ---- buck (TI SLVSGE0B s.40) ----
UX=US+.74; UL=US-.74
trk('VSYS',F,.3,(UX,YB-.25),(UX,YB+.25)); trk('MODE',F,.15,(UX,YB-.75),(UX+.2,YB-1.0),(UX+.2,YB-1.9)); trk('+3V3',F,.15,(UL,YB+.25),(UL-.6,YB+.25),(UL-.6,27.4))
trk('GND',F,.3,(UX,YB+.75),(UX,YB+1.55)); trk('GND',F,.3,(US+1.9,YB+.6),(US+1.9,YB+1.5))
for x,y in((UX,YB+1.55),(US+1.9,YB+1.5),(-1.55,YB+2.5),(-2.1,28.0)): via('GND',x,y)
for x in(-7.6,-6.8,-5.0,-4.2): via('+3V3',x,27.62)
for x in(-1.97,-1.17,-.37): via('VSYS',x,28.9)
for x in(6.9,7.7,8.5): via('VSYS',x,29.45)
# ---- pil ----
for x in(2.45,3.2): via('BAT_IN',x,32.2)
for x,y in((5.95,31.25),(6.4,30.5)): via('VBAT',x,y)
for x in(8.95,10.25): via('VBAT',x,50.2)
trk('PROG',F,SW_,(5.45,47.81),(5.9,47.81),(6.195,47.515),(7.125,47.515))
trk('SYS_5V',F,.2,(12.075,46.245),(13.5,46.245)); via('SYS_5V',13.5,46.245); trk('CHG',F,SW_,(12.075,47.515),(13.53,47.5)); via('CHG',13.53,47.5); trk('GND',F,.3,(7.125,46.245),(9.0,46.9)); trk('GND',F,.3,(7.125,48.785),(8.8,48.785))
for x,y in((4.6,50.15),(3.8,50.15),(-7.67,50.15),(-7.67,49.4)): via('VBUS_F',x,y)
# ---- RGB ----
trk('VSYS',F,.3,(-9.11,33.9),(-9.11,35.2),(-8.8,35.5)); trk('RGB_DIN',F,.15,(-3.51,33.9),(-3.9,34.3),(-3.9,35.55))
def zone(net,lay,pts,pr,clr=.2,full=False,name=None,mt=.2):
    z=K.ZONE(b); z.SetLayer(lay); z.SetNet(N(net)); o=z.Outline(); o.NewOutline()
    for x,y in pts: o.Append(mm(OX+x),mm(OY+y))
    z.SetAssignedPriority(pr); z.SetLocalClearance(mm(clr)); z.SetPadConnection(K.ZONE_CONNECTION_FULL if full else K.ZONE_CONNECTION_THERMAL); z.SetThermalReliefGap(mm(.25)); z.SetThermalReliefSpokeWidth(mm(.4)); z.SetMinThickness(mm(mt)); z.SetIslandRemovalMode(K.ISLAND_REMOVAL_MODE_ALWAYS); z.SetZoneName(name or f'{net}_{b.GetLayerName(lay)}'); b.Add(z)
rc=lambda x1,y1,x2,y2:[(x1,y1),(x2,y1),(x2,y2),(x1,y2)]
e_=HWx-.33
# dis katman GND: kartin tamami, kenar payi 0.32 mm
q_=.3; outer=[(-e_+q_,.35),(e_-q_,.35),(e_,.35+q_),(e_,H-.33-q_),(e_-q_,H-.33),(-e_+q_,H-.33),(-e_,H-.33-q_),(-e_,.35+q_)]
i_=HWx-.95; GN=dict(clr=.15,mt=.18)
for L in(F,B): zone('GND',L,outer,0,**GN)   # USB cifti icin 0.20 mm: MakerNano32.kicad_dru
zone('GND',I1,rc(-i_,.34,i_,H-.33),0); zone('+3V3',I2,rc(-i_,.34,i_,H-.33),0)
zone('+3V3',F,[(-9.4,25.5),(-3.95,25.5),(-3.95,27.95),(-6.35,27.95),(-6.35,30.18),(-8.2,30.18),(-8.2,YB+2.05),(-9.4,YB+2.05)],10,full=True,name='3V3_cikis')
zone('SW',F,[(US-2.45,YB+.05),(US-1.65,YB+.05),(US-1.65,YB+.6),(US-.45,YB+.6),(US-.45,YB+.92),(US-1.55,YB+1.05),(US-1.65,YB+2.0),(US-2.45,YB+2.0)],10,full=True)
zone('VSYS',F,[(UX-.28,YB-.4),(US+1.35,YB-.4),(US+1.6,YB-.75),(-2.35,YB-1.0),(-2.35,28.65),(-.1,28.65),(-.1,YB+.05),(-.8,YB+.1),(-.8,YB+.3),(-2.4,YB+.3),(UX-.28,YB+.4)],10,full=True,name='VSYS_U2')
zone('VSYS',I2,[(-2.35,28.6),(8.85,28.6),(8.85,29.8),(-2.35,29.8)],10,full=True,name='VSYS_L3')
zone('VSYS',F,[(6.55,29.15),(10.6,29.15),(10.6,33.6),(10.1,34.1),(10.1,43.6),(9.6,44.1),(7.15,44.1),(7.15,42.45),(8.05,42.45),(8.05,41.0),(9.0,40.0),(9.0,33.9),(9.9,33.4),(9.9,30.6),(8.15,30.6),(8.15,29.8),(6.55,29.8)],10,full=True,name='VSYS_sag')
zone('VBAT',F,[(4.05,29.0),(6.35,29.0),(6.35,29.95),(6.75,30.1),(7.8,30.85),(7.8,31.55),(6.8,31.7),(6.8,33.5),(6.25,33.5),(5.8,32.5),(5.8,31.5),(5.7,30.6),(4.05,30.6)],10,full=True)
zone('VBAT',I2,[(8.45,30.15),(8.45,45.6),(10.4,45.6),(10.4,50.4),(8.3,50.4),(8.3,47.2),(6.35,47.2),(6.35,33.2),(5.5,32.4),(5.5,30.15)],10,full=True,name='VBAT_L3')
zone('VBAT',F,[(8.45,49.98),(11.4,49.98),(11.4,50.42),(8.45,50.42)],10,full=True,name='VBAT_U3')
zone('BAT_IN',F,[(2.2,30.9),(3.72,30.9),(3.72,32.55),(2.15,32.55)],10,full=True); zone('BAT_IN',B,[(.6,31.35),(1.9,31.35),(3.55,31.85),(3.55,32.6),(1.9,32.9),(1.9,35.9),(.6,35.9)],10,full=True,name='BAT_IN_arka')
zone('USB_VBUS',F,[(-2.1,jy+.5),(-2.1,42.5),(-2.35,42.25),(-3.3,42.25),(-3.55,42.0),(-3.55,41.15),(-5.2,41.15),(-5.2,41.35),(-8.0,41.35),(-8.0,42.0),(-6.75,42.3),(-6.75,45.6),(-7.4,46.1),(-7.4,47.55),(-5.12,47.55),(-5.12,42.65),(-2.75,42.65),(-2.75,jy+.5)],10,full=True,name='VBUS_giris')
zone('VBUS_F',F,[(-10.0,49.15),(-5.15,49.15),(-5.15,50.42),(-10.0,50.42)],10,full=True); zone('VBUS_F',I2,[(-8.0,49.15),(5.0,49.6),(5.0,50.45),(-8.0,50.45)],10,full=True,name='VBUS_F_L3'); zone('VBUS_F',F,[(3.45,49.75),(8.1,49.75),(8.1,50.42),(3.45,50.42)],10,full=True,name='VBUS_F_U3')
zone('SYS_5V',F,[(-12.85,46.35),(-11.9,45.75),(-7.75,45.7),(-7.95,46.4),(-7.95,48.55),(-10.3,48.55),(-10.3,46.95),(-12.85,46.95)],10,full=True,name='SYS_D4'); zone('SYS_5V',F,[(5.2,42.5),(6.45,42.5),(6.45,44.3),(6.7,44.45),(6.7,45.1),(5.2,45.1)],10,full=True,name='SYS_D7'); zone('SYS_5V',F,[(0,36.2),(-.85,37.05),(-.85,37.4),(-.35,37.4),(-.35,38.7),(.35,38.7),(.35,37.4),(.85,37.4),(.85,37.05)],10,full=True,name='D1_ray')
zone('+3V3',B,[(-HX-.6,.45),(-6.2,.45),(-6.2,2.95),(-7.9,2.95),(-7.9,26.9),(-6.3,26.9),(-6.3,30.0),(-6.2,30.3),(-6.2,40.75),(-7.0,40.75),(-7.0,30.0),(-9.9,30.0),(-9.9,2.5),(-HX-.6,2.5)],5,full=True,name='3V3_arka')
zone('SYS_5V',B,[(-10.25,45.6),(4.95,45.6),(4.95,44.35),(7.6,44.35),(7.6,37.65),(-.4,37.65),(-.4,36.65),(7.6,36.65),(7.6,.45),(HX+.6,.45),(HX+.6,2.5),(9.6,2.5),(9.6,45.6),(13.85,45.65),(13.85,46.7),(8.6,46.9),(-10.25,46.9)],5,full=True)
ALTBOBIN=box(US-3.65,YB-.05,US-2.45,YB+2.05); q=K.ZONE(b); q.SetIsRuleArea(True); q.SetZoneName('BOBIN_ALTI'); q.SetLayer(F); q.SetDoNotAllowTracks(True); q.SetDoNotAllowVias(True); q.SetDoNotAllowZoneFills(True); q.SetDoNotAllowPads(False); q.SetDoNotAllowFootprints(False); o=q.Outline(); o.NewOutline(); [o.Append(mm(OX+x),mm(OY+y)) for x,y in rc(US-3.6,YB+.05,US-2.5,YB+1.95)]; b.Add(q)   # Murata s.8
k=K.ZONE(b); k.SetIsRuleArea(True); k.SetZoneName('ANTEN_YASAK_BOLGE'); ls=K.LSET(); [ls.addLayer(q) for q in(F,I1,I2,B)]; k.SetLayerSet(ls)
k.SetDoNotAllowTracks(True); k.SetDoNotAllowVias(True); k.SetDoNotAllowZoneFills(True); k.SetDoNotAllowPads(True); k.SetDoNotAllowFootprints(False); o=k.Outline(); o.NewOutline()
for x,y in rc(-HWx,-6.5,HWx,.25): o.Append(mm(OX+x),mm(OY+y))
b.Add(k)
q=K.ZONE(b); q.SetIsRuleArea(True); q.SetZoneName('EPAD_L3_BOSLUK'); q.SetLayer(I2); q.SetDoNotAllowTracks(False); q.SetDoNotAllowVias(False); q.SetDoNotAllowZoneFills(True); q.SetDoNotAllowPads(False); q.SetDoNotAllowFootprints(False); o=q.Outline(); o.NewOutline(); [o.Append(mm(OX+x),mm(OY+y)) for x,y in rc(-3.25,UY+.71,.25,UY+4.21)]; b.Add(q)   # EPAD gecisleri arasinda 3V3 artigi kalmasin
# ---- serigrafi ----
SF,SB=K.F_SilkS,K.B_SilkS; FW=1.0; FONT='Bahnschrift'; LJ,CJ,RJ=K.GR_TEXT_H_ALIGN_LEFT,K.GR_TEXT_H_ALIGN_CENTER,K.GR_TEXT_H_ALIGN_RIGHT; TB=[]
def txt(s,x,y,lay,w=.85,h=1.0,t=.15,edge=None):
    q=K.PCB_TEXT(b); q.SetText(s); q.SetPosition(V(x,y)); q.SetLayer(lay); q.SetTextSize(K.VECTOR2I(mm(w),mm(h))); q.SetHorizJustify(CJ); q.SetFontProp(FONT); q.SetBold(True); q.SetTextThickness(mm(t))
    if lay==SB: q.SetMirrored(True)
    b.Add(q); ink=lambda:(lambda ps:(q.TransformTextToPolySet(ps,0,mm(.005),K.ERROR_INSIDE),ps.BBox())[1])(K.SHAPE_POLY_SET()); r=ink()
    if edge: d=(edge[1]-lx(r.GetLeft())) if edge[0]=='sol' else (edge[1]-lx(r.GetRight())); q.SetPosition(V(x+d,y)); r=ink()
    TB.append((s,lx(r.GetLeft()),ly(r.GetTop()),lx(r.GetRight()),ly(r.GetBottom())))
fn=lambda v:{'+3V3':'3V3','SYS_5V':'5V'}.get(v,v.replace('GPIO',''))
for (j,n),v in pm.items():      # pin adlari iki yuzde: ustte delik halkasinin, altta baslik govdesinin ic kenarindan baslar
    s=-1 if j=='J1' else 1; g='sol' if s<0 else 'sag'
    txt(fn(v),s*10.7,gy(n),SF,w=FW if len(fn(v))<3 else .8,h=1.0,t=.15,edge=(g,s*11.76)); txt(fn(v),s*10,gy(n),SB,w=1.2,h=1.2,t=.18,edge=(g,s*11.2))
for q,x,y in(('RST',3.7,21.85),('BOOT',8.0,21.85),('RGB',-6.0,33.9),('USR',3.3,34.35),('PWR',5.9,34.35),('CHG',8.5,34.35)): txt(q,x,y,SF,w=1.05 if q in('RST','BOOT','RGB') else .8,h=1.05 if q in('RST','BOOT','RGB') else 1.0)
OUTL=[]
def cer(x,y,w,h,lay=SF):      # referans gorunumdeki beyaz cerceve
    s=shp(K.SHAPE_T_RECTANGLE,lay,.15); s.SetStart(V(x-w/2,y-h/2)); s.SetEnd(V(x+w/2,y+h/2)); s.SetCornerRadius(mm(.35)); b.Add(s); OUTL.append(box(x-w/2-.08,y-h/2-.08,x+w/2+.08,y+h/2+.08).difference(box(x-w/2+.08,y-h/2+.08,x+w/2-.08,y+h/2-.08)))
for x in(-7.9,-4.9): cer(x,25.3,2.1,3.55)
for x in(3.3,5.9,8.5): cer(x,36.75,1.55,3.1); line(x-.4,35.2,x+.4,35.2,SF,.35)   # kalin kenar = katot
txt('+',2.9,33.6,SB,w=1.0,h=1.0,t=.2); txt('-',-2.9,33.6,SB,w=1.0,h=1.0,t=.2)
txt('MakerNano32',.2,14.2,SB,w=1.5,h=1.6,t=.26); txt('rev1.2',.2,16.6,SB,w=1.2,h=1.2,t=.18); txt('Li-Po 3.7V',0,30.4,SB,w=1.15,h=1.2,t=.18)
# imza: arka yuz, bos orta alan; stitch() ve yonlendirici bu yazilarin altina gecis koymaz
for q,y,w,h,t in(('Design By: Hamza Deniz Yılmaz',21.95,.9,1.0,.15),('www.hamzadenizyilmaz.com.tr',23.42,.92,1.15,.15),('Sponsor By: Vega PCB',26.1,.95,1.0,.15)): txt(q,0,y,SB,w=w,h=h,t=t); 0
# kullanicinin KiCad'de ekledigi acik donanim logosu (konumu aynen korunur)
lg=K.FootprintLoad(KI+'/footprints/Symbol.pretty','OSHW-Logo2_7.3x6mm_SilkScreen'); lg.SetFPID(K.LIB_ID('Symbol','OSHW-Logo2_7.3x6mm_SilkScreen')); lg.SetReference('REF**'); lg.SetBoardOnly(True); b.Add(lg); lg.SetPosition(V(3,14)); lg.Reference().SetVisible(False); lg.Value().SetVisible(False)
if ROUTE:
    r=json.load(open(ROUTE))
    for t in r['tracks']: trk(t['net'].lstrip('/'),F if t['l']==0 else I2,t['w'],(t['x1'],t['y1']),(t['x2'],t['y2']))
    for v in r['vias']: via(v['net'].lstrip('/'),v['x'],v['y'])
PADS=[(fp.GetReference(),p) for fp in b.GetFootprints() for p in fp.Pads()]
cast=lambda p:p.GetProperty()==K.PAD_PROP_CASTELLATED
def silk_polys():
    out=[box(a_-.02,c-.02,d+.02,e+.02) for _,a_,c,d,e in TB]+OUTL
    for fp in b.GetFootprints():
        for g in fp.GraphicalItems():
            if g.GetLayer() in(SF,SB): ps=K.SHAPE_POLY_SET(); g.TransformShapeToPolygon(ps,g.GetLayer(),0,mm(.01),K.ERROR_INSIDE); out+=[Polygon([(lx(ps.Outline(q).CPoint(m).x),ly(ps.Outline(q).CPoint(m).y)) for m in range(ps.Outline(q).PointCount())]).buffer(0) for q in range(ps.OutlineCount())]
    return out
SILK=silk_polys(); VR=VD/2; CL=.15
def zpoly(z): o=z.Outline().Outline(0); return Polygon([(lx(o.CPoint(j).x),ly(o.CPoint(j).y)) for j in range(o.PointCount())])
def pbox(p): bb=p.GetBoundingBox(); return box(lx(bb.GetLeft()),ly(bb.GetTop()),lx(bb.GetRight()),ly(bb.GetBottom()))
def stitch(edge_rows=True):
    """GND: her SMD GND padinin yaninda bir gecis; ust kenar sirasi; sonra duzenli izgara (0.5 mm'ye oturur)"""
    ob=[];o3=[];gp=[]
    for r,p in PADS:
        q=pbox(p); d=max(p.GetDrillSizeX(),p.GetDrillSizeY())/2e6
        if d: ob.append(Point(lx(p.GetPosition().x),ly(p.GetPosition().y)).buffer(d+VH/2+.27))
        if r=='J3' and d: ob.append(q.buffer(VR+.65))   # USB ayak/pim delikleri: L3'te dar bogaz olmasin
        g=p.GetNetname()=='GND'; ob.append(q.buffer(VR+(.05 if g else CL+.03)))
        if g and not d: gp.append((q.centroid.x,q.centroid.y,r))
    done=[]
    for t in b.GetTracks():
        s,e=t.GetStart(),t.GetEnd()
        if t.Type()==K.PCB_VIA_T:
            g=t.GetNetname()=='GND'; c=(lx(s.x),ly(s.y)); ob.append(Point(*c).buffer(VR+VR+(.3 if g else .56)))   # .56: L3'te iki bosluk arasinda >= 0.15 mm bakir kalsin
            if g: done.append(c)
        elif t.GetNetname()!='GND': ob.append(LineString([(lx(s.x),ly(s.y)),(lx(e.x),ly(e.y))]).buffer(t.GetWidth()/2e6+VR+CL+.03))
    for i in range(b.GetAreaCount()):
        z=b.GetArea(i)
        if not z.GetIsRuleArea() and z.GetNetname()!='GND' and (z.GetLayer()!=I2 or z.GetNetname()!='+3V3'): (o3 if z.GetLayer()==I2 else ob).append(zpoly(z).buffer((.23 if z.GetLayer()!=I2 else .05)+VR))
    ob+=[s.buffer(VR+.21) for s in SILK]; ob.append(box(-7.6,YV-.6,8.4,YV+.6)); ob.append(box(8.1,46.2,11.1,50.1)); ob.append(ALTBOBIN.buffer(VR)); ob.append(box(-1.5-2.05-VR,UY+2.46-2.05-VR,-1.5+2.05+VR,UY+2.46+2.05+VR)); bad=unary_union(ob+o3); m0=len(done)
    A=np.array([(x,y) for x in np.arange(-13.7,13.71,.05) for y in np.arange(.7,H-.7,.05)]); G=[tuple(round(float(v),2) for v in q) for q in A[~shapely.contains_xy(bad,A[:,0],A[:,1])]]
    ok=lambda x,y,m:all(math.hypot(x-u_,y-v_)>=m for u_,v_ in done)
    def add(c): done.append(c); via('GND',*c)
    miss=[]
    for x,y,r in gp:
        if r=='U1' and 6<y<12 or r=='U3' and 7.4<x<11.8 or any(math.hypot(x-u_,y-v_)<1.35 for u_,v_ in done): continue
        c=sorted((round(math.hypot(x-u_,y-v_)+.4*min(abs(x-u_),abs(y-v_)),3),u_,v_) for u_,v_ in G if math.hypot(x-u_,y-v_)<2.4)
        for _,u_,v_ in c:
            if ok(u_,v_,.8): add((u_,v_)); break
        else: miss.append((r,round(x,1),round(y,1)))
    S5=set(G)
    for x in(-11.0,-5.0,-2.5,0,2.5,5.0,11.0):
        if (x,.75) in S5 and ok(x,.75,1.5): add((x,.75))
    for step,need in((GRID,2),(GRID,1)):      # once eksene gore simetrik ciftler, sonra kalan bosluklar
        for y in np.arange(1.0,H-.6,.5):
            for x in np.arange(0,13.51,.5):
                c=[(round(float(v),2)+0.0,round(float(y),2)) for v in({x,-x})]; g=[q for q in c if q in S5 and ok(*q,step)]
                if need==2 and (len(g)<len(c) or 0<2*x<step): continue
                for q in g:
                    if ok(*q,step): add(q)
    # bakirsiz ada kalmasin: GND'ye ulasamayan her dolgu parcasina bir gecis
    gz=[b.GetArea(i) for i in range(b.GetAreaCount())]; gz=[z for z in gz if not z.GetIsRuleArea() and z.GetNetname()=='GND' and z.GetLayer() in(F,B)]
    gh=[(lx(p.GetPosition().x),ly(p.GetPosition().y)) for r,p in PADS if p.GetNetname()=='GND' and p.GetDrillSizeX()]
    GA=A[~shapely.contains_xy(unary_union(ob),A[:,0],A[:,1])]   # L3 SYS_5V seridi (>= 2.2 mm genis) tek tek gecislerle delinebilir
    for tur in range(4):
        for z in gz: z.SetIslandRemovalMode(K.ISLAND_REMOVAL_MODE_NEVER)
        b.BuildConnectivity(); K.ZONE_FILLER(b).Fill(b.Zones()); add_n=0; kalan=[]
        for z in gz:
            ps=z.GetFilledPolysList(z.GetLayer())
            for q in range(ps.OutlineCount()):
                o=ps.Outline(q); g=Polygon([(lx(o.CPoint(j).x),ly(o.CPoint(j).y)) for j in range(o.PointCount())]).buffer(0)
                if g.area<.05 or shapely.contains_xy(g.buffer(.02),*np.array(done+gh).T).any(): continue
                c=GA[shapely.contains_xy(g,GA[:,0],GA[:,1])]
                if len(c): dd=np.array(done); c=c[np.min(np.hypot(c[:,None,0]-dd[None,:,0],c[:,None,1]-dd[None,:,1]),axis=1)>=.56]
                if len(c): e=shapely.distance(g.exterior,shapely.points(c)); m=c[int(np.argmax(np.round(e,2)))]; add((round(float(m[0]),2),round(float(m[1]),2))); add_n+=1
                else: kalan.append((b.GetLayerName(z.GetLayer()),round(g.area,2),round(g.centroid.x,1),round(g.centroid.y,1)))
        if not add_n: break
    for z in gz: z.SetIslandRemovalMode(K.ISLAND_REMOVAL_MODE_ALWAYS)
    print('ada gecisi tur',tur,'doldurulamayan',sorted(kalan,key=lambda k:-k[1])[:14],'toplam mm2',round(sum(k[1] for k in kalan),2)); print("GND dikis",len(done),'yakin gecissiz GND pad',miss)
print('en genis on etiket %.2f mm'%max(q[3]-q[1] for q in TB[:72:2]),'imza',[(q[0][:10],round(q[1],2),round(q[3],2)) for q in TB if ' By' in q[0] or 'www' in q[0] or 'Maker' in q[0]])
GRID=4.2
if ROUTE: stitch()
print('gecis toplam',sum(t.Type()==K.PCB_VIA_T for t in b.GetTracks()))
if MODE=='place':
    P=[];sh=[]
    for r,p in PADS:
        q=pbox(p); la=[i for i,q_ in enumerate((F,I2)) if p.IsOnLayer(q_)]; hole=p.GetDrillSizeX()/1e6; c=p.GetPosition(); np_=p.GetAttribute()==K.PAD_ATTRIB_NPTH
        if not la and not hole and not p.IsOnLayer(B): continue
        if np_ or hole: la=[0,1]
        x1,y1,x2,y2=q.bounds; sh.append(dict(x1=x1,y1=y1,x2=x2,y2=y2,net=p.GetNetname() if not np_ else '#NPTH',la=la,hole=hole>0,round=bool(hole and p.GetShape()==K.PAD_SHAPE_CIRCLE)))
        nn=p.GetNetname()
        if nn and not cast(p):
            es=ESC.get((nn.strip('/'),int(p.GetNumber()) if r=='U1' and p.GetNumber().isdigit() else -1))
            P.append(dict(net=nn,x=es[0],y=es[1],la=[1],ref=r+'.'+p.GetNumber()) if es else dict(net=nn,x=lx(c.x),y=ly(c.y),la=la,ref=r+'.'+p.GetNumber()))
    segs=[]
    for t in b.GetTracks():
        if t.Type()!=K.PCB_VIA_T and t.GetLayer() not in(F,I2): continue
        s,q=t.GetStart(),t.GetEnd(); vi=t.Type()==K.PCB_VIA_T; segs.append(dict(net=t.GetNetname(),x1=lx(s.x),y1=ly(s.y),x2=lx(q.x),y2=ly(q.y),r=VR if vi else t.GetWidth()/2e6,la=[0,1] if vi else [0 if t.GetLayer()==F else 1],via=vi))
    zs=[]
    for i in range(b.GetAreaCount()):
        z=b.GetArea(i)
        if not z.GetIsRuleArea() and z.GetAssignedPriority()>=10 and z.GetLayer()!=B: zs.append(dict(net=z.GetNetname(),l=0 if z.GetLayer()==F else 1,pts=list(zpoly(z).exterior.coords)))
    hand=['GND','SYS_5V','/USB_VBUS','/VBUS_F','/USB_CONN_P','/USB_CONN_N','/USB_D_P','/USB_D_N','/CC1','/CC2','/SW','/MODE','/VBAT','/BAT_IN','/PROG','/RGB_DIN']
    VS=[dict(net='/VSYS',x=-1.97,y=28.9,la=[0,1],ref='gecis')]
    P=[p for p in P if not(p['net']=='/VSYS' and p['ref']!='C11.1') and not p['net'].startswith(('/LED_','/RGB_DIN','/PROG')) and p['ref'] not in('U3.7','R5.2')]+VS+[dict(net='/CHG',x=13.53,y=47.5,la=[0,1],ref='gecis')]
    json.dump(dict(board=[-HWx,0,W,H],shapes=sh,pads=[p for p in P if p['net']!='+3V3'],segs=segs,zones=zs,novia=[list(s.bounds) for s in SILK],novia_clr=VR+.21,skip=hand+['+3V3']+sorted(HAND),opt=dict(tw=SW_,cl=.155,vd=VD,vh=VH,ms=40000),
        block=[[0,-7.2,0,7.2,18.4],[0,-HWx,0,HWx,.7],[1,-HWx,0,HWx,.7],[0,-9.9,20.8,1.4,22.9],[0,.2,20.8,1.4,36.5],[0,-9.6,25.3,-3.6,32.7],[0,-5.2,28.4,0,31.5],[0,-9.6,40.9,-2.0,50.6],[0,-3.0,42.0,5.0,50.6],[0,3.9,29,10.7,31.7]]),open(OUT+'.json','w'))
b.BuildConnectivity(); K.ZONE_FILLER(b).Fill(b.Zones()); K.SaveBoard(OUT,b)
# ---- yigilim: JLC04101H-7628 (1.0 mm, 4 katman) ; siyah maske, beyaz yazi, ENIG ----
def lay(n,ty,*k): return f'\t\t\t(layer "{n}"\n\t\t\t\t(type "{ty}")\n'+''.join(f'\t\t\t\t({q})\n' for q in k)+'\t\t\t)\n'
di=lambda n,ty,h,e:lay(n,ty,f'thickness {h}','material "FR4"',f'epsilon_r {e}','loss_tangent 0.02')
ST='\t\t(stackup\n'+lay('F.SilkS','Top Silk Screen','color "White"')+lay('F.Paste','Top Solder Paste')+lay('F.Mask','Top Solder Mask','color "#0C0C0CF2"','thickness 0.0152')+lay('F.Cu','copper','thickness 0.035')+di('dielectric 1','prepreg',.2104,4.4)+lay('In1.Cu','copper','thickness 0.0152')+di('dielectric 2','core',.5,4.6)+lay('In2.Cu','copper','thickness 0.0152')+di('dielectric 3','prepreg',.2104,4.4)+lay('B.Cu','copper','thickness 0.035')+lay('B.Mask','Bottom Solder Mask','color "#0C0C0CF2"','thickness 0.0152')+lay('B.Paste','Bottom Solder Paste')+lay('B.SilkS','Bottom Silk Screen','color "White"')+'\t\t\t(copper_finish "ENIG")\n\t\t\t(dielectric_constraints yes)\n\t\t\t(castellated_pads yes)\n\t\t)\n'
s=open(OUT,encoding='utf8').read(); assert '(stackup' not in s; i=s.index('(setup')+7; s=s[:i]+ST+s[i:]; open(OUT,'w',encoding='utf8',newline='\n').write(s); print('kaydedildi',OUT)
