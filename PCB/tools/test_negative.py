"""Denetim araclarini bilerek bozulmus kopyalarla sinar. test_negative.py <temiz.kicad_pcb> <gecici dizin>. Kopyalar yalniz gecici dizinde kalir."""
import sys,os,subprocess,json,shutil,pcbnew as K
SRC,TMP=sys.argv[1:3]; T=os.path.dirname(os.path.abspath(__file__)); shutil.rmtree(TMP,ignore_errors=True); os.makedirs(TMP); mm=K.FromMM; R=[]
def pads(b,r,n): return [p for p in b.FindFootprintByReference(r).Pads() if p.GetNumber()==n]
def refill(b): b.BuildConnectivity(); K.ZONE_FILLER(b).Fill(b.Zones())
def swap_usb(b):
    a,c=pads(b,'U1','13')[0],pads(b,'U1','14')[0]; na,nc=a.GetNet(),c.GetNet(); A={'/USB_D_N':nc,'/USB_D_P':na}; pr=[t for t in b.GetTracks() if t.GetNetname() in A]
    for t in pr: t.SetNet(A[t.GetNetname()])
    a.SetNet(nc); c.SetNet(na)
    for r in('R3','R4'):
        for p in b.FindFootprintByReference(r).Pads():
            if p.GetNetname() in A: p.SetNet(A[p.GetNetname()])
def swap_pad(b):
    a,c=pads(b,'U1','13')[0],pads(b,'U1','14')[0]; a.SetNumber('14'); c.SetNumber('13')
def swap_hdr(b):
    P,Q=pads(b,'J1','4'),pads(b,'J1','5'); n,m=P[0].GetNet(),Q[0].GetNet(); y1,y2=P[0].GetPosition().y,Q[0].GetPosition().y
    for p in P: q=p.GetPosition(); p.SetPosition(K.VECTOR2I(q.x,y2))
    for p in Q: q=p.GetPosition(); p.SetPosition(K.VECTOR2I(q.x,y1))
    for p in P: p.SetNumber('5')
    for p in Q: p.SetNumber('4')
def cut_half(b):
    p=[p for p in pads(b,'J2','8') if p.GetProperty()==K.PAD_PROP_CASTELLATED][0]; n=p.GetNetname(); y=p.GetPosition().y
    for t in [t for t in b.GetTracks() if t.GetNetname()==n and t.Type()!=K.PCB_VIA_T and abs(t.GetStart().y-y)<9 and abs(t.GetEnd().y-y)<9 and abs(abs(t.GetStart().x-t.GetEnd().x)-mm(1.02))<mm(.02)]: b.Delete(t)
def iso41(b):
    p=[p for p in pads(b,'U1','41') if not p.GetDrillSizeX()][0]; c=p.GetPosition(); z=K.ZONE(b); z.SetIsRuleArea(True); z.SetLayer(K.F_Cu); z.SetDoNotAllowZoneFills(True); z.SetDoNotAllowTracks(False); z.SetDoNotAllowVias(False); z.SetDoNotAllowPads(False); z.SetDoNotAllowFootprints(False); o=z.Outline(); o.NewOutline()
    for dx,dy in((-1,-1),(1,-1),(1,1),(-1,1)): o.Append(c.x+mm(.68)*dx,c.y+mm(.68)*dy)
    b.Add(z)
    for q in [q for q in pads(b,'U1','41') if q.GetDrillSizeX() and abs(q.GetPosition().x-c.x)<mm(.75) and abs(q.GetPosition().y-c.y)<mm(.75)]: b.FindFootprintByReference('U1').Delete(q)
    refill(b)
def label(b): [t.SetText('7') for t in b.GetDrawings() if t.Type()==K.PCB_TEXT_T and t.GetText()=='5' and t.GetLayer()==K.B_SilkS]
def del_gnd(b):
    y=pads(b,'J1','18')[0].GetPosition().y
    for p in pads(b,'J1','18'): p.SetLocalZoneConnection(K.ZONE_CONNECTION_NONE)
    for t in [t for t in b.GetTracks() if t.GetNetname()=='GND' and abs(t.GetStart().y-y)<9 and t.Type()!=K.PCB_VIA_T]: b.Delete(t)
    refill(b)
def via_txt(b): t=[t for t in b.GetDrawings() if t.Type()==K.PCB_TEXT_T and t.GetText()=='15' and t.GetLayer()==K.B_SilkS][0]; v=K.PCB_VIA(b); v.SetPosition(t.GetBoundingBox().Centre()); v.SetWidth(mm(.5)); v.SetDrill(mm(.3)); v.SetNet(b.FindNet('GND')); b.Add(v)
def pol(b): t={x:[q for q in b.GetDrawings() if q.Type()==K.PCB_TEXT_T and q.GetLayer()==K.B_SilkS and q.GetText()==x][0] for x in '+-'}; t['+'].SetText('-'); t['-'].SetText('+')
for n,f,tool in(('pil kutup yazisi ters',pol,'audit'),('D+/D- net adi ters',swap_usb,'audit'),('U1 pad 13/14 ters',swap_pad,'audit'),('iki header pini yer degistirmis',swap_hdr,'audit'),('kopmus yarim delik',cut_half,'audit'),('pad 41 adasi izole',iso41,'audit'),('yanlis GPIO etiketi',label,'silk'),('GND baglantisi silinmis',del_gnd,'audit'),('yazi ustu gecis',via_txt,'silk')):
    b=K.LoadBoard(SRC); f(b); p=os.path.join(TMP,'bozuk.kicad_pcb'); K.SaveBoard(p,b)
    c=[sys.executable,'-X','utf8',os.path.join(T,'audit.py'),p,os.path.join(TMP,'o')] if tool=='audit' else [sys.executable,'-X','utf8',os.path.join(T,'check_silk_vias.py'),p,'-',os.path.join(TMP,'s.csv')]
    r=subprocess.run(c,capture_output=True,text=True,encoding='utf8',cwd=T); d=[l for l in r.stdout.splitlines() if l.startswith('KALDI')] if tool=='audit' else [l for l in r.stdout.splitlines() if 'etiket' in l or 'OVERLAP_B' in l]; ok=r.returncode==1
    R.append(dict(bozukluk=n,yakalandi=ok,kanit=d[:3])); print('GECTI' if ok else 'KALDI',n,'->',' | '.join(d[:3])[:170] or r.stderr[-200:])
json.dump(R,open(os.path.join(TMP,'negatif.json'),'w',encoding='utf8'),ensure_ascii=False,indent=1); sys.exit(not all(q['yakalandi'] for q in R))
