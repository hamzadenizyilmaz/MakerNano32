"""BOM ve siparis dosyalari. Kaynak: Documentation/source/parts.json + sourcing.json (satici sayfasinda gorulen degerler)."""
import json,csv,math,sys,os
from build_lib import ROOT
D=json.load(open(ROOT+'/Documentation/source/parts.json',encoding='utf8')); V={r['mpn']:r for r in json.load(open(ROOT+'/Documentation/source/sourcing.json',encoding='utf8'))}; O=ROOT+'/Manufacturing/BOM/'; os.makedirs(O,exist_ok=True)
n=lambda r:(r.rstrip('0123456789'),int(''.join(c for c in r if c.isdigit()))); rows={}
for p in D['parts']: r=rows.setdefault(p['mpn'],dict(p,refs=[],vals=[])); r['refs']+=p['refs']; r['vals'].append(p['value'])
L=sorted(rows.values(),key=lambda r:(r['mount']!='SMD',n(sorted(r['refs'],key=n)[0]))); VAL=lambda r:'B3U-1000P (SW1 RESET, SW2 BOOT)' if r['refs'][0]=='SW1' else ' / '.join(dict.fromkeys(r['vals'])); FP=lambda r:'MakerNano32_Edge_1x18_J1 / _J2' if r['refs'][0]=='J1' else r['fp']; BUY=lambda r:1 if r['mpn'].startswith('DS1021') else len(r['refs'])
def w(name,H,R,d=';'):
    with open(O+name,'w',encoding='utf-8-sig',newline='') as f: c=csv.writer(f,delimiter=d); c.writerow(H); c.writerows(R)
w('BOM_rev1.2.csv',['RefDes','Adet','Deger','Uretici','MPN','Footprint','Montaj','Yuz','Satici','SKU','URL','Gorunen stok','MOQ','Birim fiyat','Para','Kontrol zamani','Datasheet','Secim nedeni'],[[','.join(sorted(r['refs'],key=n)),len(r['refs']),VAL(r),r['mfr'],r['mpn'],FP(r),r['mount'],'ALT' if r['refs'][0]=='J4' else 'Ust' if r['mount']=='SMD' else 'THT (alttan)',V[r['mpn']]['vendor'],V[r['mpn']]['sku'],V[r['mpn']]['url'],V[r['mpn']]['stock'],V[r['mpn']]['moq'],V[r['mpn']]['price'],V[r['mpn']]['currency'],V[r['mpn']]['checked_at'],r['ds'],r['why']] for r in L])
w('BOM_JLC_FORMAT_rev1.2.csv',['Comment','Designator','Footprint','MPN'],[[VAL(r),','.join(sorted(r['refs'],key=n)),r['fp'],r['mpn']] for r in L if r['mount']=='SMD'],',')
T=0
for fn,k in(('ORDER_OZDISAN.csv','zdisan'),('ORDER_EKOM.csv','EKOM')):
    R=[]
    for r in L:
        v=V[r['mpn']]
        if k not in v['vendor']: continue
        need=BUY(r); q=max(v['moq'] or 1,need); T+=need*(v['price'] or 0); R.append([v['sku'],r['mpn'],','.join(sorted(r['refs'],key=n)),need,v['moq'],q,v['price'],v['currency'],v['stock'],'YETERLI' if (v['stock'] or 0)>=q else 'YETERSIZ',v['url']])
    w(fn,['SKU','MPN','RefDes','Kart basi','MOQ','1 kart icin siparis','Birim fiyat','Para','Gorunen stok','Durum','URL'],R); print(fn,len(R),'kalem; yetersiz:',[x[1] for x in R if x[9]!='YETERLI'])
S=[r for r in L if r['mount']=='SMD']; json.dump(dict(benzersiz=len(L),smd_benzersiz=len(S),smd_adet=sum(len(r['refs']) for r in S),kart_basi_malzeme_TRY=round(T,2),en_dusuk_stok=min((V[r['mpn']]['stock'],r['mpn']) for r in L)),open(O+'summary.json','w'),indent=1); print(open(O+'summary.json').read())
# CPL: KiCad ciktisi -> yaygin dizgi formati
src=ROOT+'/Manufacturing/CPL/CPL_KiCad_rev1.2.csv'
if os.path.exists(src):
    P=list(csv.DictReader(open(src,encoding='utf8'))); ref={x for r in S for x in r['refs']}; got={p['Ref'] for p in P}; print('CPL',len(P),'BOM SMD',len(ref),'fark',ref^got)
    with open(ROOT+'/Manufacturing/CPL/CPL_rev1.2.csv','w',newline='',encoding='utf8') as f:
        c=csv.writer(f); c.writerow(['Designator','Mid X','Mid Y','Layer','Rotation']); [c.writerow([p['Ref'],f"{float(p['PosX']):.3f}mm",f"{float(p['PosY']):.3f}mm",'Top' if p['Side']=='top' else 'Bottom',p['Rot']]) for p in P]
    sys.exit(bool(ref^got))
