import json,os,sys
from build_lib import ROOT,HW
old=json.load(open(os.path.join(ROOT,'Documentation/source/base.kicad_pro'),encoding='utf8')); d=old
d['meta']={'filename':'MakerNano32.kicad_pro','version':d.get('meta',{}).get('version',3)}
b=d.setdefault('board',{}); ds=b.setdefault('design_settings',{}); r=ds.setdefault('rules',{})
r.update(min_clearance=.15,min_track_width=.15,min_via_diameter=.5,min_via_annular_width=.1,min_through_hole_diameter=.3,min_hole_to_hole=.25,min_hole_clearance=.2,min_copper_edge_clearance=.3,min_connection=.15,min_silk_clearance=0.0,min_text_height=.8,min_text_thickness=0.0,min_resolved_spokes=1,solder_mask_to_copper_clearance=0.0)
ds['rule_severities']={k:'warning' for k in('missing_courtyard','track_not_centered_on_via','tuning_profile_track_geometries','footprint_filters_mismatch','footprint_type_mismatch')}; ds['drc_exclusions']=[]
def nc(n,c,t,pr,vd=.5,vh=.3,dg=.15,dw=.22): return dict(name=n,clearance=c,track_width=t,via_diameter=vd,via_drill=vh,microvia_diameter=.3,microvia_drill=.1,diff_pair_gap=dg,diff_pair_width=dw,diff_pair_via_gap=.25,wire_width=6,bus_width=12,line_style=0,pcb_color='rgba(0, 0, 0, 0.000)',schematic_color='rgba(0, 0, 0, 0.000)',priority=pr)
ns=d.setdefault('net_settings',{}); ns['classes']=[nc('Default',.15,.15,2147483647),nc('Power',.15,.5,0),nc('USB',.15,.22,1)]
ns['netclass_patterns']=[dict(netclass='Power',pattern=p) for p in('GND','+3V3','SYS_5V','/USB_VBUS','/VBUS_F','/SW')]+[dict(netclass='USB',pattern='/USB_CONN_*'),dict(netclass='USB',pattern='/USB_D_*')]
ns['netclass_assignments']=None
e=d.setdefault('erc',{}); e['rule_severities']={**e.get('rule_severities',{}),**{k:'warning' for k in('footprint_filter','four_way_junction','simulation_model_issue','single_global_label')}}; e['erc_exclusions']=[]
d['sheets']=[]; d.setdefault('libraries',{'pinned_footprint_libs':[],'pinned_symbol_libs':[]})
json.dump(d,open(os.path.join(HW,'MakerNano32.kicad_pro'),'w',encoding='utf8'),indent=2); print('pro ok',{k:v for k,v in e['rule_severities'].items() if v=='ignore'})

open(os.path.join(HW,'MakerNano32.kicad_dru'),'w',encoding='utf8',newline='\n').write("""(version 1)
# GCT USB4105 cizimi (rev B4): A1/B12 ve A12/B1 padleri ile 0.65 mm konum deligi arasi, ureticinin kendi
# land pattern'inde 0.194 mm. Yalniz J3'un kendi ic geometrisi icin 0.19 mm; diger her yerde 0.20 mm gecerli.
(rule "J3_uretici_land_pattern"
  (condition "A.memberOfFootprint('J3') && B.memberOfFootprint('J3')")
  (constraint hole_clearance (min 0.19mm)))
# 90 ohm USB cifti yan GND 0.20 mm ile hesaplandi; genel GND dolgu boslugu 0.15 mm.
(rule "USB_GND_0.20"
  (condition "A.NetClass == 'USB' && B.Type == 'Zone' && B.NetName == 'GND'")
  (constraint clearance (min 0.2mm)))
""")
