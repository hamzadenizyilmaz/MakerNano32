"""MakerNano32 rev1.2 guc/sarj/termal hesaplari. HESAPTIR, olcum degildir. [DS]=veri sayfasi, [V]=varsayim"""
import math,os
RP=.20; RCU=.020                                       # PTC R1max [DS KMC s.5]; bakir payi [V]
VF=lambda i,k=1:(.45+.060*math.log10(max(i,1e-3)))*k   # DFLS240L VF maks 0.45 V @1 A [DS s.2]; dekad basina 60 mV [V]
RQ=.085                                                # AO3401A maks @VGS=-2.5 V [DS s.1]
RHS,RLS,DCR=.250*1.5,.085*1.5,.084                     # TPS629210 tip x1.5 [V]; Murata DCR maks [DS]
VO=3.3*.987; fsw=1.0e6; L=2.2e-6; ICH=1200/3900
def buck(vs,io):
    vo=min(VO,vs-io*(RHS+DCR)); D=1 if vo<VO-1e-9 else vo/vs; pc=io*io*(D*RHS+(1-D)*RLS); ps=0 if D>=.999 else .5*vs*io*12e-9*fsw+vs*4e-9*fsw
    return vo-io*RCU,(vo*io+pc+ps+io*io*DCR)/vs,pc+ps
def usb(vb,io,ich=0,ext=False):
    i=io*.8
    for _ in range(80): v5=vb if ext else vb-(i+ich)*(RP+RCU)-VF(i); vs=v5-VF(i); vm,ii,p=buck(vs,io); i=.5*i+.5*ii
    return v5,vs,vm,i+ich,p
out=[]
def p(s): out.append(s); print(s)
S=lambda vm:"3.3 V regule" if vm>3.2 else "regule degil, modul icin uygun" if vm>=3 else "YETERSIZ"
p('1) USB, pilsiz, en kotu bilesenler (PTC 0.20 ohm, D4 ve D7 VF maks, VOUT alt sinir). Modul alt siniri 3.0 V [DS]')
p('VBUS   I3V3   SYS_5V  VSYS   3V3@modul  I_USB   durum')
for vb in(5.0,4.75,4.4,4.0):
    for io in(.355,.5,.75): v5,vs,vm,i,_=usb(vb,io); p(f'{vb:4.2f}  {io*1e3:5.0f}mA  {v5:5.2f}V  {vs:5.2f}V  {vm:5.3f}V   {i*1e3:5.0f}mA  {S(vm)}{" (USB 500 mA ustu)" if i>.5 else ""}')
p('2) Harici 5 V pini'); 
for vb in(5.5,5.0,4.75,4.5): v5,vs,vm,i,_=usb(vb,.5,0,True); p(f'   {vb:4.2f} V, 500 mA: VSYS {vs:.2f} V, 3V3 {vm:.3f} V ({S(vm)})')
p(f'3) Sarj (TP4056): 1200/3.9k = {ICH*1e3:.0f} mA; pil < 2.9 V iken ~{ICH*130:.0f} mA; bitis ~{ICH*100:.0f} mA; 4.137-4.263 V [DS]. 1000 mAh ~{1000/ICH/1e3*1.12:.1f} saat, 2000 mAh ~{2000/ICH/1e3*1.12:.1f} saat (%12 pay [V]). Guvenlik zamanlayicisi YOK')
for vb in(5.0,4.75,4.5):
    v=vb-(ICH+.1)*(RP+RCU); p(f'   VBUS {vb:.2f} V: U3 VCC {v:.2f} V (calisma alt siniri 4.0 V); U3 D4 oncesinden beslenir')
p(f'   USB toplami: sarj {ICH*1e3:.0f} mA + kart. 355 mA RF tepesinde {usb(5.0,.355,ICH)[3]*1e3:.0f} mA: 500 mA portu asabilir')
p('4) Pilden calisma (Q1 + Q2 170 mohm maks)'); p('VBAT   I3V3   VSYS   3V3@modul  I_pil  durum')
for vb in(4.2,3.7,3.5,3.4,3.3):
    for io in(.1,.355,.5):
        i=io
        for _ in range(60): vs=vb-i*(2*RQ+RCU); vm,ii,_p=buck(vs,io); i=.5*i+.5*ii
        p(f'{vb:3.1f}  {io*1e3:5.0f}mA  {vs:5.2f}V  {vm:5.3f}V   {i*1e3:5.0f}mA  {S(vm)}')
p('   U2 kapanma esigi 2.6-2.82 V [DS]: pil korumasinin yerini TUTMAZ; koruma devreli pil kullanin')
p('5) Q2 gecidi: USB varken VGS = SYS_5V - VSYS = +VF(D7) -> kapali; USB yokken R11 10k gecidi 0 V yapar. D7 kacagi 180 uA @85C [DS grafik] x 10k = 1.8 V -> VGS = -(3.4-1.8) = -1.6 V, yine iletimde (esik en cok -1.3 V [DS])')
p('6) Isi, Ta 40 C')
for vb in(3.0,3.7): P=(4.9-vb)*ICH; p(f'   U3 sarj, pil {vb} V: {P:.2f} W -> Tj ~{40+60*P:.0f} C (60 C/W ESOP-8, 4 katman [V])')
for vs in(4.1,3.7): _,_,P=buck(vs,.5); p(f'   U2 VSYS {vs} V, 500 mA: {P:.3f} W -> Tj {40+120*P:.0f} C (120 C/W JEDEC)')
p(f'   D7 500 mA cikista: {VF(.42)*.42:.2f} W')
p('7) Ters pil: Q1 govde diyodu ters, USB yokken akim yok. USB varken U3 BAT bacagi Q1 esiginde (<= 1.3 V) kalir, on sarj akimi ~40 mA pilden gecmeye devam eder; Q1 kaybi ~0.2 W. HEMEN cikarilmali')
dI=3.3*(1-3.3/4.1)/(L*fsw); C=(22e-6*2+10e-6)*.5; p(f'8) Bobin dalgalanmasi {dI:.2f} A t-t; cikis dalgalanmasi {dI/(8*fsw*C)*1e3:.1f} mV; 350 mA basamakta ~{.35*10e-6/C*1e3/2:.0f} mV cokme [V]')
p('9) USB tarafi kapasite: C6 0.1 + C8 10 uF (0402, 5 V ongerilimde etkin ~3-4 uF [V]) + diyot arkasi 1 + 10 uF nominal: etkin toplam ~10 uF, USB sinirinda')
p(f'10) RGB: tam beyaz ~3 x 12 mA; VIH 3.4 V @VDD 5.0 V (0.68 x VDD) [DS]. VSYS 4.1 V -> 2.8 V, 4.6 V (harici 5 V) -> 3.1 V; GPIO21 ~3.3 V. VDD < 3.5 V [DS alt sinir] iken RGB garanti degil')
p(f'11) R9 2.2k: D4 kacagi 180 uA @85C -> bos VBUS {180e-6*2200:.2f} V (< 0.8 V). Pilde bosta: PWR LED 1.3 mA + RGB ~1 mA [DS] + U2, U3 (< 6 uA)')
def ipc(w,t,k,dT=10): return k*dT**.44*((w/.0254)*(t/.0254))**.725
p('12) IPC-2221, +10 C: '+', '.join(f'{n} {w} mm -> {ipc(w,t,k):.1f} A' for n,w,t,k in(('VBUS boyun',.65,.035,.048),('SYS_5V / 3V3 B.Cu serit',1.9,.035,.048),('VSYS L3',1.2,.0152,.024),('VSYS F.Cu',.65,.035,.048),('VBAT L3',2.0,.0152,.024),('VBUS_F L3',.8,.0152,.024))))
d=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'Validation/Thermal'); os.makedirs(d,exist_ok=True); open(d+'/calculation_output.txt','w',encoding='utf8').write('\n'.join(out)+'\n')
