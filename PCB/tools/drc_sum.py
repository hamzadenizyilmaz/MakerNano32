import json,collections,sys
e=json.load(open(sys.argv[1],encoding='utf8')); V=e['violations']; n=int(sys.argv[2]) if len(sys.argv)>2 else 25
print(collections.Counter((v['severity'],v['type']) for v in V),'baglanmamis',len(e['unconnected_items']),'parite',len(e.get('schematic_parity',[])))
for v in ([v for v in V if v['severity']=='error']+[v for v in V if v['severity']!='error']+e.get('schematic_parity',[]))[:n]: print(v['type'],v['description'][:100],[(i['description'][:55],round(i['pos']['x'],2),round(i['pos']['y'],2)) for i in v['items']])
