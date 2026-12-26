from flat import *
import json, math
r={}
# Main contacts initially touch at +0.80. Soft pads assumed compliant. Cap unpowered.
r['path_deg_lift_volumes']=[]
for t,h in [(4,z) for z in [2.1,1.8,1.5,1,.84,.8,.5,.2,.14,.05,0]] + [(a/4,-.08) for a in range(16,-1,-1)]+[(a/4,0) for a in range(16,-1,-1)]:
    vv=[max(0,round(rot(part,t).translate((0,0,h)).intersect(deck).Volume(),7)) for part in [panel,cap]]
    r['path_deg_lift_volumes'].append([t,h,*vv])
r['anti_index']={str(t):round(rot(panel,t).translate((0,0,.8)).intersect(deck).Volume(),6) for t in [0,64,124,184,244,304]}
r['locked_blockage_lift_05']=round(panel.translate((0,0,.5)).intersect(deck).Volume(),4)
r['tip_crown_clearance_lid']=round(S+1.40-B-F,3)
r['sweep_4deg']=6*math.radians(4)
r['nominal_miss']=12*math.sin(math.radians(1))
r['arc_budget_mm']=.20+.08+.08+.05+.04
r['worst_edge_mm']=1.26-.465-r['arc_budget_mm']-12*math.sin(math.radians(1.15))
r['board_A_top']=A
r['board_B_top']=B
r['working_pin_height']=K-B
r['pin_height_at_stop']=round(K-B-.14,2)
r['cover_thickness']=3.5
r['module_datum_z']=S
r['total_height']=Z
r['wire_length']=run
r['samples']=len(r['path_deg_lift_volumes'])
print(r['samples'],max(max(l[2:]) for l in r['path_deg_lift_volumes']),r['anti_index'],r['worst_edge_mm'],r['locked_blockage_lift_05'],flush=True)
Path('check.json').write_text(json.dumps(r,indent=2))
assert max(max(l[2:]) for l in r['path_deg_lift_volumes'])<1e-6
assert r['worst_edge_mm']>.1 and min(r['anti_index'].values())>0
