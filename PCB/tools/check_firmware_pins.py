import re,csv,os,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
h=open(R+'/Firmware/hardware-test/MakerNano32_HWTest/board_pins.h',encoding='utf8').read()
pairs=[int(x) for p in re.findall(r'\{(\d+),(\d+)\}',h) for x in p]; st=[int(x) for x in re.search(r'STRAP_PINS\[\] = \{([\d,]+)\}',h)[1].split(',')]; led=int(re.search(r'LED_USER = (\d+)',h)[1])
allp=pairs+st+[led]; site={int(r['GPIO'][4:]) for r in csv.DictReader(open(R+'/Documentation/source/site_pinout_rev0.1.csv',encoding='utf-8-sig')) if r['GPIO']}
ok=len(allp)==len(set(allp)) and set(allp)==site; print('firmware pin seti',len(set(allp)),'site',len(site),'AYNI' if ok else 'FARKLI'); sys.exit(not ok)
