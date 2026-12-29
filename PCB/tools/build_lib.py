"""MakerNano32 rev1.2 yerel sembol/footprint/3B kutuphanesi. KiCad 10 standart kutuphanelerinden + tek geometri kaynagi GEO'dan uretir."""
import os,sys,csv,json,shutil,zlib,math
from sx import *
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\','/'); KI=os.path.join(os.path.dirname(os.path.dirname(sys.executable)),'share','kicad')
HW=os.environ.get('MN_HW',ROOT).replace('\\','/'); SRC=ROOT+'/Documentation/source'
FPD=HW+'/Libraries/Footprints/MakerNano32.pretty'; SYF=HW+'/Libraries/Symbols/MakerNano32.kicad_sym'; MDD=HW+'/Libraries/3DModels'; MURI='${KIPRJMOD}/Libraries/3DModels/'
GEO=dict(W=28.54,H=50.8,T=1.0,ROW=25.4,Y1=1.60,PITCH=2.54,PTH_HOLE=1.0,PTH_PAD=1.5,CAST_HOLE=.6,CAST_X=1.1,CAST_Y=1.1)
GEO.update(json.loads(os.environ.get('MN_GEO','{}')))   # yalniz alternatif karsilastirmasi icin
L_FP='L_Murata_DFE252012P'
SY={'ESP32-S3-WROOM-1':'RF_Module','D_Schottky':'Device','D_Zener':'Device','USBLC6-2SC6':'Power_Protection','LED':'Device','TP4056-42-ESOP8':'Battery_Management','WS2812B':'LED','Q_PMOS_GSD':'Transistor_FET','Conn_01x02':'Connector_Generic','Polyfuse':'Device','C':'Device','R':'Device','L':'Device','SW_Push':'Switch','USB_C_Receptacle_USB2.0_16P':'Connector','GND':'power','+3V3':'power','PWR_FLAG':'power'}
SOP='SOIC-8-1EP_3.9x4.9mm_P1.27mm_EP2.41x3.3mm'; RGB='LED_WS2812B_PLCC4_5.0x5.0mm_P3.2mm'; XH='XH2.54_SMD_1x02_Horizontal'
FP={'ESP32-S3-WROOM-1':'RF_Module',SOP:'Package_SO',RGB:'LED_SMD','SOT-23':'Package_TO_SOT_SMD','SOT-583-8':'Package_TO_SOT_SMD','SOT-23-6':'Package_TO_SOT_SMD','D_PowerDI-123':'Diode_SMD','D_SOD-323_TI_DYF':'Diode_SMD','LED_0603_1608Metric':'LED_SMD','Fuse_1206_3216Metric':'Fuse','USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal':'Connector_USB','SW_SPST_B3U-1000P':'Button_Switch_SMD','C_0402_1005Metric':'Capacitor_SMD','C_0805_2012Metric':'Capacitor_SMD','R_0402_1005Metric':'Resistor_SMD',L_FP:'Inductor_SMD'}
# serigrafide kalan tek sey: kutup / pin-1 isareti (x,y,tur)
MARK={'SOT-583-8':[(-.74,-1.27)],'SOT-23-6':[(-1.1375,-1.55)],SOP:[(-3.0,-2.65)],RGB:[(-2.45,-2.45)]}
# baslik kutusu: sema ve PCB ayni kaynaktan
BLOK=dict(title='MakerNano32 - ESP32-S3 Geliştirme Kartı',company='Hamza Deniz Yılmaz',rev='rev1.2',date='2026-12-29',yorum=['Design By: Hamza Deniz Yılmaz','www.hamzadenizyilmaz.com.tr','Sponsor By: Vega PCB','4 katman, 28,54 x 50,8 x 1,0 mm, ENIG, siyah maske'])
def pinrows(): return list(csv.DictReader(open(SRC+'/site_pinout_rev0.1.csv',encoding='utf-8-sig')))
def pinmap():
    m={}
    for r in pinrows():
        nm=r['Name'].strip(); m[(r['HeaderSide'][:2],int(r['HeaderPin']))]={'3V3':'+3V3','GND':'GND','5V / VBUS':'SYS_5V','EN / RESET':'EN'}.get(nm,nm)
    return m
def flat(lib,name):
    t=parse(open(os.path.join(KI,'symbols',lib+'.kicad_sym'),encoding='utf8').read()); syms={s[1]:s for s in find(t,'symbol')}; s=syms[name]; e=one(s,'extends')
    if e:
        b=parse(dump(syms[e[1]])); old=b[1]; b[1]=Q(name)
        for u in find(b,'symbol'): u[1]=Q(u[1].replace(old,name,1))
        pr={p[1]:p for p in find(s,'property')}
        for i,x in enumerate(b):
            if isinstance(x,list) and x[0]=='property' and x[1] in pr: b[i]=pr[x[1]]
        s=b
    for q in find(s,'property'):
        if q[1]=='Footprint' and q[2]: q[2]=Q('MakerNano32:'+q[2].split(':')[-1])
    return s
def prop(k,v,x,y,hide=False):
    p=['property',Q(k),Q(v),['at',str(x),str(y),'0'],['effects',['font',['size','1.27','1.27']]]]
    if hide: p.append(['hide','yes'])
    return p
def box(name,ref,w,pins,desc):
    ys=[p[4] for p in pins]; T=max(ys)+2.54; B=min(ys)-2.54
    s=['symbol',Q(name),['pin_names',['offset','0.762']],['exclude_from_sim','no'],['in_bom','yes'],['on_board','yes'],prop('Reference',ref,0,T+1.27),prop('Value',name,0,B-1.27),prop('Footprint','',0,0,True),prop('Datasheet','',0,0,True),prop('Description',desc,0,0,True)]
    s.append(['symbol',Q(name+'_0_1'),['rectangle',['start',str(-w/2),str(T)],['end',str(w/2),str(B)],['stroke',['width','0.254'],['type','default']],['fill',['type','background']]]])
    u=['symbol',Q(name+'_1_1')]
    for n,nm,t,x,y,a in pins: u.append(['pin',t,'line',['at',str(x),str(y),str(a)],['length','2.54'],['name',Q(nm),['effects',['font',['size','1.27','1.27']]]],['number',Q(str(n)),['effects',['font',['size','1.27','1.27']]]]])
    s.append(u); return s
def ln(l,x1,y1,x2,y2,w): return ['fp_line',['start',f'{x1:.3f}',f'{y1:.3f}'],['end',f'{x2:.3f}',f'{y2:.3f}'],['stroke',['width',str(w)],['type','solid']],['layer',Q(l)]]
def frect(l,x1,y1,x2,y2,w): return ['fp_rect',['start',f'{x1:.3f}',f'{y1:.3f}'],['end',f'{x2:.3f}',f'{y2:.3f}'],['stroke',['width',str(w)],['type','solid']],['fill','no'],['layer',Q(l)]]
def model(b,off=(0,0,0),rot=(0,0,0)): return ['model',Q(MURI+b),['offset',['xyz',*map(str,off)]],['scale',['xyz','1','1','1']],['rotate',['xyz',*map(str,rot)]]]
def edge_fp(name,side):
    """1x18: 18 tam PTH + ayni satirda kart kenarinda 18 yarim delik; ayni pad numarasi = ayni net. side=-1 sol, +1 sag"""
    g=GEO; c=side*(g['W']/2-g['ROW']/2); f=['footprint',Q(name),['version','20241229'],['generator',Q('makernano32')],['layer',Q('F.Cu')],['descr',Q('MakerNano32 kenari: 18 tam PTH + 18 kaplamali yarim delik, 2.54 mm')],['attr','through_hole']]
    pr=lambda k,v,y,l:['property',Q(k),Q(v),['at','0',str(y),'0'],['layer',Q(l)],['uuid',Q('00000000-0000-0000-0000-0000000000%02d'%(zlib.crc32((name+k).encode())%90+10))],['effects',['font',['size','1','1'],['thickness','0.15']]]]
    f+=[pr('Reference','REF**',-.9,'F.Fab'),pr('Value',name,44.1,'F.Fab')]
    for i in range(18):
        y=f"{i*g['PITCH']:.2f}"
        f.append(['pad',Q(str(i+1)),'thru_hole','circle',['at','0',y],['size',str(g['PTH_PAD']),str(g['PTH_PAD'])],['drill',str(g['PTH_HOLE'])],['layers',Q('*.Cu'),Q('*.Mask')]])
        f.append(['pad',Q(str(i+1)),'thru_hole','rect',['at',f'{c:.3f}',y],['size',str(g['CAST_X']),str(g['CAST_Y'])],['drill',str(g['CAST_HOLE'])],['property','pad_prop_castellated'],['layers',Q('*.Cu'),Q('*.Mask')]])
    f.append(frect('F.Fab',-1.27,-1.27,1.27,44.45,.1))
    # courtyard: ust yuzde yalniz lehim halkalari + yarim delik vardir (baslik govdesi alt yuzde), pay 0.10 mm
    a,b=sorted((-side*(g['PTH_PAD']/2+.1),c)); f.append(frect('F.CrtYd',a,-.85,b,44.03,.05)); f.append(frect('B.CrtYd',min(-1.35,c),-1.35,max(1.35,c),44.53,.05))
    m='PinHeader_1x18_P2.54mm_Vertical.step'; shutil.copyfile(os.path.join(KI,'3dmodels','Connector_PinHeader_2.54mm.3dshapes',m),MDD+'/'+m); f.append(model(m,(0,0,-g['T']),(0,180,0)))
    open(f'{FPD}/{name}.kicad_mod','w',encoding='utf8',newline='\n').write(dump(f)+'\n')
def step_boxes(path,boxes,name):
    """kutulardan AP214 STEP (mm); her kutu ayri kati. Yalniz dis olcu modeli icin."""
    L=[]; n=lambda s:(L.append(s),len(L))[1]; f_=lambda v:('%.4f'%v).rstrip('0') if '.' in '%.4f'%v else '%.1f'%v
    pt=lambda p:n('CARTESIAN_POINT(\'\',(%s,%s,%s))'%tuple(map(f_,p))); dr=lambda d:n('DIRECTION(\'\',(%s,%s,%s))'%tuple(map(f_,d)))
    ax=lambda p,z,x:n('AXIS2_PLACEMENT_3D(\'\',#%d,#%d,#%d)'%(pt(p),dr(z),dr(x)))
    app=n("APPLICATION_CONTEXT('automotive design')"); n("APPLICATION_PROTOCOL_DEFINITION('international standard','automotive_design',2000,#%d)"%app)
    pc=n("PRODUCT_CONTEXT('',#%d,'mechanical')"%app); pr=n("PRODUCT('%s','%s','',(#%d))"%(name,name,pc)); pf=n("PRODUCT_DEFINITION_FORMATION('','',#%d)"%pr); dc=n("PRODUCT_DEFINITION_CONTEXT('part definition',#%d,'design')"%app); pd=n("PRODUCT_DEFINITION('design','',#%d,#%d)"%(pf,dc)); ps=n("PRODUCT_DEFINITION_SHAPE('','',#%d)"%pd)
    lu=n('(LENGTH_UNIT() NAMED_UNIT(*) SI_UNIT(.MILLI.,.METRE.))'); au=n('(NAMED_UNIT(*) PLANE_ANGLE_UNIT() SI_UNIT($,.RADIAN.))'); su=n('(NAMED_UNIT(*) SI_UNIT($,.STERADIAN.) SOLID_ANGLE_UNIT())'); un=n("UNCERTAINTY_MEASURE_WITH_UNIT(LENGTH_MEASURE(1.E-05),#%d,'distance_accuracy_value','')"%lu)
    cx=n("(GEOMETRIC_REPRESENTATION_CONTEXT(3) GLOBAL_UNCERTAINTY_ASSIGNED_CONTEXT((#%d)) GLOBAL_UNIT_ASSIGNED_CONTEXT((#%d,#%d,#%d)) REPRESENTATION_CONTEXT('',''))"%(un,lu,au,su)); S=[ax((0,0,0),(0,0,1),(1,0,0))]; ST=[]
    for x1,y1,z1,x2,y2,z2,c in boxes:
        C=[(x,y,z) for x in(x1,x2) for y in(y1,y2) for z in(z1,z2)]; vx=[n("VERTEX_POINT('',#%d)"%pt(p)) for p in C]; ed={}
        def edge(a,b_):
            k=(min(a,b_),max(a,b_))
            if k not in ed: p,q=C[k[0]],C[k[1]]; d=[q[i]-p[i] for i in range(3)]; l=sum(abs(v) for v in d); ln_=n("LINE('',#%d,#%d)"%(pt(p),n("VECTOR('',#%d,1.)"%dr([v/l for v in d])))); ed[k]=n("EDGE_CURVE('',#%d,#%d,#%d,.T.)"%(vx[k[0]],vx[k[1]],ln_))
            return n("ORIENTED_EDGE('',*,*,#%d,%s)"%(ed[k],'.T.' if a<b_ else '.F.'))
        F=[]
        for q,z,x in(((0,1,3,2),(-1,0,0),(0,0,1)),((4,6,7,5),(1,0,0),(0,1,0)),((0,4,5,1),(0,-1,0),(1,0,0)),((2,3,7,6),(0,1,0),(0,0,1)),((0,2,6,4),(0,0,-1),(0,1,0)),((1,5,7,3),(0,0,1),(1,0,0))):
            lp=n("EDGE_LOOP('',(%s))"%','.join('#%d'%edge(q[i],q[(i+1)%4]) for i in range(4))); F.append(n("ADVANCED_FACE('',(#%d),#%d,.T.)"%(n("FACE_BOUND('',#%d,.T.)"%lp),n("PLANE('',#%d)"%ax(C[q[0]],z,x)))))
        b_=n("MANIFOLD_SOLID_BREP('',#%d)"%n("CLOSED_SHELL('',(%s))"%','.join('#%d'%q for q in F))); S.append(b_)
        ST.append(n("STYLED_ITEM('',(#%d),#%d)"%(n('PRESENTATION_STYLE_ASSIGNMENT((#%d))'%n('SURFACE_STYLE_USAGE(.BOTH.,#%d)'%n("SURFACE_SIDE_STYLE('',(#%d))"%n('SURFACE_STYLE_FILL_AREA(#%d)'%n("FILL_AREA_STYLE('',(#%d))"%n("FILL_AREA_STYLE_COLOUR('',#%d)"%n("COLOUR_RGB('',%s)"%','.join(c.split())))))))),b_)))
    sr=n("ADVANCED_BREP_SHAPE_REPRESENTATION('',(%s),#%d)"%(','.join('#%d'%q for q in S),cx)); n('SHAPE_DEFINITION_REPRESENTATION(#%d,#%d)'%(ps,sr)); n("MECHANICAL_DESIGN_GEOMETRIC_PRESENTATION_REPRESENTATION('',(%s),#%d)"%(','.join('#%d'%q for q in ST),cx))
    open(path,'w',newline='\n').write("ISO-10303-21;\nHEADER;\nFILE_DESCRIPTION(('box model'),'2;1');\nFILE_NAME('%s','2026-12-29T00:00:00',(''),(''),'makernano32','makernano32','');\nFILE_SCHEMA(('AUTOMOTIVE_DESIGN { 1 0 10303 214 1 1 1 1 }'));\nENDSEC;\nDATA;\n"%name+''.join('#%d = %s;\n'%(i+1,s) for i,s in enumerate(L))+'ENDSEC;\nEND-ISO-10303-21;\n')
def xh_fp():
    """2 pin XH2.54 SMD, 90 derece. Pad: JST eXH s.3 SMT deseni (pin 1.3x4.5, tutucu 1.8x3.9, toplam 11.0). Govde: Megastar ZX-XH2.54-2PWT cizimi 10.0x10.5x6.0. Fis girisi +y yonunde."""
    f=['footprint',Q(XH),['version','20241229'],['generator',Q('makernano32')],['layer',Q('F.Cu')],['descr',Q('XH2.54 (2.50 mm) 1x02 SMD yatik; JST eXH s.3, Megastar ZX-XH2.54-NPWT')],['attr','smd']]
    pr=lambda k,v,y:['property',Q(k),Q(v),['at','0',str(y),'0'],['layer',Q('F.Fab')],['effects',['font',['size','1','1'],['thickness','0.15']]]]
    f+=[pr('Reference','REF**',-6.6),pr('Value',XH,6.6)]
    for n,x in(('1',-1.25),('2',1.25)): f.append(['pad',Q(n),'smd','rect',['at',str(x),'-3.25'],['size','1.3','4.5'],['layers',Q('F.Cu'),Q('F.Paste'),Q('F.Mask')]])
    for x in(-4.45,4.45): f.append(['pad',Q('MP'),'smd','rect',['at',str(x),'3.55'],['size','1.8','3.9'],['layers',Q('F.Cu'),Q('F.Paste'),Q('F.Mask')]])
    f+=[frect('F.Fab',-4.15,-2.2,4.15,5.3,.1),frect('F.CrtYd',-5.55,-5.7,5.55,5.7,.05)]
    I='0.93 0.90 0.80'; M='0.75 0.75 0.72'   # govde: taban, sirt, iki yan, kilit yarikli tavan; pimler; tutucular
    BX=[(-4.15,-5.3,0,4.15,2.2,1.0,I),(-4.15,.9,1.0,4.15,2.2,6.0,I),(-4.15,-5.3,1.0,-3.35,.9,6.0,I),(3.35,-5.3,1.0,4.15,.9,6.0,I),(-3.35,-2.4,5.2,3.35,.9,6.0,I),(-3.35,-5.3,5.2,-2.0,-2.4,6.0,I),(2.0,-5.3,5.2,3.35,-2.4,6.0,I),(-1.57,-4.3,3.0,-.93,.9,3.64,M),(.93,-4.3,3.0,1.57,.9,3.64,M),(-1.57,2.2,0,-.93,5.2,.64,M),(.93,2.2,0,1.57,5.2,.64,M),(-1.57,2.2,.64,-.93,2.6,3.2,M),(.93,2.2,.64,1.57,2.6,3.2,M),(-5.0,-5.0,0,-4.15,-1.6,2.6,M),(4.15,-5.0,0,5.0,-1.6,2.6,M)]
    step_boxes(MDD+'/'+XH+'.step',BX,XH)
    f.append(model(XH+'.step')); open(f'{FPD}/{XH}.kicad_mod','w',encoding='utf8',newline='\n').write(dump(f)+'\n')
def layer_of(x): q=one(x,'layer'); return q[1] if q else None
def main():
    shutil.rmtree(FPD,ignore_errors=True); shutil.rmtree(MDD,ignore_errors=True)
    for d in(FPD,MDD,os.path.dirname(SYF)): os.makedirs(d,exist_ok=True)
    edge_fp('MakerNano32_Edge_1x18_J1',-1); edge_fp('MakerNano32_Edge_1x18_J2',1); xh_fp()
    lib=['kicad_symbol_lib',['version','20251024'],['generator',Q('makernano32_build_lib')],['generator_version',Q('10.0')]]
    for n,l in SY.items(): lib.append(flat(l,n))
    for s in find(lib,'symbol'):
        for q in find(s,'property'):
            if s[1]=='Conn_01x02' and q[1]=='ki_fp_filters': q[2]=Q('*1x02*')
            if s[1]=='Polyfuse' and q[1]=='ki_fp_filters': q[2]=Q('*polyfuse* *PTC* *Fuse*')
    s5=parse(dump(flat('power','+5V'))); s5[1]=Q('SYS_5V')
    for u in find(s5,'symbol'): u[1]=Q(u[1].replace('+5V','SYS_5V'))
    for q in find(s5,'property'): q[2]=Q(q[2].replace('+5V','SYS_5V'))
    lib.append(s5); pm=pinmap()
    for j in('J1','J2'): lib.append(box('HDR_'+j,'J',15.24,[(i,{'+3V3':'3V3','SYS_5V':'5V'}.get(pm[(j,i)],pm[(j,i)]),'passive',-10.16,round(21.59-2.54*(i-1),2),0) for i in range(1,19)],f'MakerNano32 {j}: 1x18 baslik + kenar yarim delikleri'))
    lib.append(box('TPS629210DRL','U',17.78,[(6,'VIN','power_in',-11.43,5.08,0),(7,'EN','input',-11.43,2.54,0),(8,'MODE/S-CONF','input',-11.43,0,0),(5,'GND','power_in',-11.43,-2.54,0),(4,'SW','output',11.43,5.08,180),(3,'VOS','input',11.43,2.54,180),(2,'PG','open_collector',11.43,0,180),(1,'FB/VSET','input',11.43,-2.54,180)],'3-17 V, 1 A senkron buck, SOT-583 (TI SLVSGE0B s.3)'))
    open(SYF,'w',encoding='utf8',newline='\n').write(dump(lib)+'\n')
    for n,l in FP.items():
        src_n={L_FP:'L_Wuerth_PMCI-252012','D_SOD-323_TI_DYF':'D_SOD-323'}.get(n,n); t=parse(open(os.path.join(KI,'footprints',l+'.pretty',src_n+'.kicad_mod'),encoding='utf8').read())
        if n=='D_SOD-323_TI_DYF':   # TI DYF0002A 4228484/D (tsd05.pdf s.19): 2x 0.9x0.5 mm, merkez araligi 2.6 mm
            t[1]=Q(n)
            for q in find(t,'property'):
                if q[1]=='Value': q[2]=Q(n)
            for q in find(t,'pad'): q[:]=[q[0],q[1],'smd','rect',['at','-1.3' if q[1]=='1' else '1.3','0'],['size','0.9','0.5'],['layers',Q('F.Cu'),Q('F.Mask'),Q('F.Paste')]]
            t[:]=[q for q in t if not(isinstance(q,list) and layer_of(q)=='F.CrtYd')]; t.append(frect('F.CrtYd',-1.85,-.75,1.85,.75,.05))
        if n==L_FP:   # Murata J(E)TE243A-9102J s.4: 2x 0.8x2.0 mm pad, 1.2 mm aralik; s.8: bobin altinda bakir/delik yok
            t[1]=Q(n)
            for q in find(t,'property'):
                if q[1]=='Value': q[2]=Q(n)
            for q in find(t,'pad'): q[:]=[q[0],q[1],'smd','rect',['at','-1' if q[1]=='1' else '1','0'],['size','0.8','2.0'],['layers',Q('F.Cu'),Q('F.Mask'),Q('F.Paste')]]
            for q in list(t):
                if isinstance(q,list) and q[0]=='descr': q[1]=Q('Murata DFE252012P/PD 2.5x2.0x1.2 mm, land: J(E)TE243A-9102J s.4')
        if n==SOP:   # EP altinda 0.3 mm termal gecisler, macun parcalarinin arasinda
            for vx,vy in((0,0),(0,1.45),(0,-1.45),(.6,0),(-.6,0)): t.append(['pad',Q('9'),'thru_hole','circle',['at',str(vx),str(vy)],['size','0.5','0.5'],['drill','0.3'],['property','pad_prop_heatsink'],['layers',Q('*.Cu')]])
        if n==SOP:
            for m in find(t,'model'): m[1]=Q('${KICAD10_3DMODEL_DIR}/Package_SO.3dshapes/SOIC-8-1EP_3.9x4.9mm_P1.27mm_EP2.29x3mm.step')
        for m in find(t,'model'):
            src=m[1].replace('${KICAD10_3DMODEL_DIR}',os.path.join(KI,'3dmodels')); b=os.path.basename(src)
            if os.path.exists(src): shutil.copyfile(src,MDD+'/'+b); m[1]=Q(MURI+b)
            else: print('3D YOK',src); t.remove(m)
        CY={'SW_SPST_B3U-1000P':(-2.2,-1.45,2.2,1.45),'USB_C_Receptacle_GCT_USB4105-xx-A_16P_TopMnt_Horizontal':(-4.97,-4.5,4.97,4.0)}.get(n)   # courtyard daraltma: pad/govde disina 0.05-0.15 mm; komsu buton padleri ayni net (GND)
        if CY: t[:]=[x for x in t if not(isinstance(x,list) and layer_of(x)=='F.CrtYd')]; t.append(frect('F.CrtYd',*CY,.05))
        t[:]=[x for x in t if not(isinstance(x,list) and x[0] in('fp_line','fp_rect','fp_poly','fp_circle','fp_arc','fp_text') and layer_of(x)=='F.SilkS')]   # govde cerceveleri F.Fab'da kalir
        if n=='D_PowerDI-123': t.append(ln('F.SilkS',-1.9,1.07,-.5,1.07,.15))   # katot tarafi, uzun kenarda
        if n=='D_SOD-323_TI_DYF': t.append(ln('F.SilkS',-1.6,-.52,-1.0,-.52,.15))
        for x,y in MARK.get(n,[]): t.append(['fp_circle',['center',str(x),str(y)],['end',str(round(x+.075,3)),str(y)],['stroke',['width','0.15'],['type','solid']],['fill','no'],['layer',Q('F.SilkS')]])
        if n=='ESP32-S3-WROOM-1':
            # KiCad courtyard'i 48x21 mm anten boslugunu parca gibi gosterir; govde+pad courtyard'i (0.10 mm, IPC-7351 L) + kartta ayri yasak bolge kullanilir
            t[:]=[x for x in t if not(isinstance(x,list) and layer_of(x)=='F.CrtYd') and not(isinstance(x,list) and x[0]=='zone')]
            t.append(['fp_poly',['pts',*[['xy',str(a),str(b)] for a,b in((-9.1,-12.85),(9.1,-12.85),(9.1,-5.81),(9.6,-5.81),(9.6,11.8),(9.1,11.8),(9.1,13.35),(-9.1,13.35),(-9.1,11.8),(-9.6,11.8),(-9.6,-5.81),(-9.1,-5.81))]],['stroke',['width','0.05'],['type','solid']],['fill','no'],['layer',Q('F.CrtYd')]])
            t[:]=[x for x in t if not(isinstance(x,list) and x[0]=='pad' and x[1] in('41',''))]
            for ix in(-1.4,0,1.4):
                for iy in(-1.4,0,1.4): t.append(['pad',Q('41'),'smd','rect',['at',f'{-1.5+ix:.2f}',f'{2.46+iy:.2f}'],['size','0.9','0.9'],['property','pad_prop_heatsink'],['layers',Q('F.Cu'),Q('F.Mask'),Q('F.Paste')]])
            for ix in(-1.4,-.7,0,.7,1.4):
                for iy in(-1.4,-.7,0,.7,1.4):
                    if (round(ix/.7)+round(iy/.7))%2: t.append(['pad',Q('41'),'thru_hole','circle',['at',f'{-1.5+ix:.2f}',f'{2.46+iy:.2f}'],['size','0.6','0.6'],['drill','0.3'],['property','pad_prop_heatsink'],['layers',Q('*.Cu')]])
        open(f'{FPD}/{n}.kicad_mod','w',encoding='utf8',newline='\n').write(dump(t)+'\n')
    open(HW+'/sym-lib-table','w',newline='\n').write('(sym_lib_table\n  (version 7)\n  (lib (name "MakerNano32")(type "KiCad")(uri "${KIPRJMOD}/Libraries/Symbols/MakerNano32.kicad_sym")(options "")(descr "MakerNano32 yerel semboller"))\n)\n')
    open(HW+'/fp-lib-table','w',newline='\n').write('(fp_lib_table\n  (version 7)\n  (lib (name "MakerNano32")(type "KiCad")(uri "${KIPRJMOD}/Libraries/Footprints/MakerNano32.pretty")(options "")(descr "MakerNano32 yerel footprintler"))\n)\n')
    print('kutuphane tamam',len(SY)+3,'sembol',len(FP)+3,'footprint')
if __name__=='__main__': main()
