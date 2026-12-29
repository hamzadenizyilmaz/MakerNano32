"""Tum denetimler, son kaydedilmis proje uzerinde. Sonuc: Validation/checks.json. Calismayan kontrol 'CALISMADI' sayilir.
check_all.py [--hizli]   (--hizli: bozuk kopya testlerini atlar)"""
import sys,os,json,subprocess,datetime,re,hashlib,csv,concurrent.futures as cf
from build_lib import ROOT
T=os.path.dirname(os.path.abspath(__file__)); PY=sys.executable; KC=os.path.join(os.path.dirname(PY),'kicad-cli.exe'); V=ROOT+'/Validation'; P=ROOT+'/MakerNano32.kicad_pcb'; S=ROOT+'/MakerNano32.kicad_sch'; NET=V+'/Electrical/MakerNano32.net'; C=[]
[os.makedirs(V+'/'+d,exist_ok=True) for d in('ERC','DRC','Electrical','Thermal','Mechanical','RF')]
def add(m,b,e,ok,k): C.append(dict(madde=m,beklenen=b,elde=e,durum='CALISMADI' if ok is None else 'GECTI' if ok else 'KALDI',kanit=k)); print(C[-1]['durum'],m,e,flush=True)
def run(c,log,to=600):
    try: r=subprocess.run(c,capture_output=True,text=True,encoding='utf8',errors='replace',cwd=T,timeout=to); rc,o=r.returncode,r.stdout+'\n'.join(l for l in r.stderr.splitlines() if 'image handler' not in l)
    except Exception as e: rc,o=None,repr(e)
    if log: open(V+'/'+log,'w',encoding='utf8').write(f'# {" ".join(os.path.basename(x) for x in c)}\n# {datetime.datetime.now().isoformat(timespec="seconds")} cikis {rc}\n{o}')
    return rc,o
def J(p):
    try: return json.load(open(p,encoding='utf8'))
    except Exception: return None
h=lambda:hashlib.sha256(open(P,'rb').read()).hexdigest(); h0=h(); E,D=V+'/ERC/erc.json',V+'/DRC/drc.json'; [os.path.exists(q) and os.remove(q) for q in(E,D)]
# KiCad isleri bellek icin sirayla
run([KC,'sch','erc','--format','json','--severity-all','-o',E,S],None); e=J(E); add('ERC ihlali / yok sayilan kural','0 / 0',e and f"{sum(len(s['violations']) for s in e['sheets'])} / {len(e.get('ignored_checks',[]))}",e and sum(len(s['violations']) for s in e['sheets'])==0 and not e.get('ignored_checks'),'ERC/erc.json')
run([KC,'pcb','drc','--format','json','--severity-all','--schematic-parity','--refill-zones','-o',D,P],None); d=J(D)
for k,n in(('violations','DRC ihlali (hata+uyari)'),('unconnected_items','Baglanmamis'),('schematic_parity','Sema-PCB farki'),('ignored_checks','Yok sayilan DRC kurali')): add(n,0,d and len(d.get(k,[])),d and len(d.get(k,[]))==0,'DRC/drc.json')
run([KC,'sch','export','netlist','-o',NET,S],None)
if os.path.exists(NET): _t=open(NET,encoding='utf8').read(); open(NET,'w',encoding='utf8',newline='\n').write(re.sub(r'\(source "[^"]*[\\/]','(source "',_t))   # yol temizle
py=lambda f,*a:[PY,'-X','utf8',f,*a]; X={'net':(py('check_netlist.py',NET),'Electrical/netlist.txt'),'aud':(py('audit.py',P,V+'/Electrical'),'Electrical/copper_audit.txt'),'st':(py('check_silk_vias.py','--test'),None),'silk':(py('check_silk_vias.py',P,ROOT+'/Manufacturing',V+'/Mechanical/SILKSCREEN_VIAS.csv'),None),'gb':(py('check_gerber.py'),'Mechanical/gerber_audit.txt'),'fp':(py('check_fp.py'),'Mechanical/footprint.txt'),'fw':(py('check_firmware_pins.py'),None),'bom':(py('build_bom.py'),None),'cal':(py('calc.py'),None)}
os.environ['UYUM']=V+'/Mechanical/CARRIER_PIN_MATCH_36.csv'
with cf.ThreadPoolExecutor(2) as ex: R=dict(zip(X,ex.map(lambda q:run(*q),X.values())))
o1=lambda k:(R[k][1].strip().splitlines() or [''])[0]
add('Netlist = bagimsiz datasheet tablosu','fark yok',o1('net'),R['net'][0]==0,'Electrical/netlist.txt'); a=J(V+'/Electrical/audit.json')
for k,v in (a['kontroller'] if a else {}).items():
    if v['durum']!='BILGI': add('Bakir: '+k,v['beklenen'],v['elde'],v['durum']=='GECTI','Electrical/audit.json')
if not a: add('Bakir denetimi','calisir',None,None,'-')
add('Serigrafi denetleyicisi oz sinavi','11 GECTI',f"{R['st'][1].count('GECTI ')} GECTI",R['st'][0]==0,'-'); s=J(V+'/Mechanical/SILKSCREEN_VIAS.csv.json') if R['silk'][0] in(0,1) else None
for f in 'FB':
    q=s and s[f]; add(f'{f}: yazi-gecis cakismasi (kaynak+Gerber)',0,q and q['cakisma']+q['gerber_cakisma'],q and q['cakisma']+q['gerber_cakisma']==0,'Mechanical/SILKSCREEN_VIAS.csv'); add(f'{f}: 0.12 mm altinda yazi cizgisi',0,q and q['ince_cizgi'],None if not q else q['ince_cizgi']==0,'Mechanical/SILKSCREEN_VIAS.csv'); n=q and q['bosluk_ihlali']+q['gerber_bosluk_ihlali']+q['pad_ihlali']+q['gerber_maske_ihlali']; add(f'{f}: 0.20 mm gecis / 0.15 mm pad boslugu ihlali',0,n,None if n is None else n==0,'Mechanical/SILKSCREEN_VIAS.csv'); add(f'{f}: pin etiketi kurali','36/36',q and q['etiket'],q and q['etiket']=='36/36','Mechanical/SILKSCREEN_VIAS.csv')
m=re.search(r'SONUC.*',R['gb'][1]); add('Bagimsiz Gerber/delik denetimi','SONUC GECTI',m and m[0],R['gb'][0]==0 if m else None,'Mechanical/gerber_audit.txt'); add('Footprint - uretici olculeri','0 fark',o1('fp'),' 0 fark' in o1('fp'),'Mechanical/FOOTPRINT_CHECK.csv'); add('Yazilim pin seti = 31 GPIO','AYNI',o1('fw'),R['fw'][0]==0,'-'); add('BOM = CPL, stok yeterli','fark yok',(re.findall(r'CPL.*',R['bom'][1]) or [None])[0],R['bom'][0]==0 and 'YETERSIZ' not in open(ROOT+'/Manufacturing/BOM/ORDER_EKOM.csv',encoding='utf-8-sig').read()+open(ROOT+'/Manufacturing/BOM/ORDER_OZDISAN.csv',encoding='utf-8-sig').read(),'Manufacturing/BOM')
os.makedirs(V+'/_c',exist_ok=True); rc,o=run(py('build_carrier.py',V+'/_c',P),'Mechanical/carrier_match.txt'); add('Tasiyici footprint uyumu','36/36',(re.findall(r'\d+/36',o) or [None])[0],rc==0 if '/36' in o else None,'Mechanical/CARRIER_PIN_MATCH_36.csv'); import shutil; shutil.rmtree(V+'/_c',ignore_errors=True)
if '--hizli' not in sys.argv:
    import tempfile; t=tempfile.mkdtemp()+'/n'; run(py('test_negative.py',P,t),'Electrical/negative_tests.txt'); n=J(t+'/negatif.json'); add('Bilerek bozulan kopyalar yakalandi','9/9',n and f"{sum(q['yakalandi'] for q in n)}/{len(n)}",n and all(q['yakalandi'] for q in n) and len(n)==9,'Electrical/negative_tests.txt')
add('Kontroller PCB dosyasini degistirmedi','ayni SHA-256',h()[:12],h()==h0,'-')
bad=[c for c in C if c['durum']!='GECTI']; json.dump(dict(proje='MakerNano32',revizyon='rev1.2',kicad=subprocess.run([KC,'version'],capture_output=True,text=True).stdout.strip(),zaman=datetime.datetime.now().astimezone().isoformat(timespec='seconds'),pcb_sha256=h0,ozet=f'{len(C)-len(bad)}/{len(C)} GECTI',fiziksel_test='YAPILMADI',kontroller=C),open(V+'/checks.json','w',encoding='utf8'),ensure_ascii=False,indent=1); print(f'\n{len(C)-len(bad)}/{len(C)} GECTI'); sys.exit(bool(bad))
