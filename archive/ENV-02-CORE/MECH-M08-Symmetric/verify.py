from symmetric import *
import math
from itertools import combinations
def check(items):
    bad=[]
    for (k,(s,_,_)),(m,(t,_,_)) in combinations(items.items(),2):
        b,c=s.BoundingBox(),t.BoundingBox()
        if any(getattr(b,i+'max')<=getattr(c,i+'min')+1e-6 or getattr(c,i+'max')<=getattr(b,i+'min')+1e-6 for i in 'xyz'):continue
        v=s.intersect(t).Volume()
        if v>1e-5:bad.append([k,m,v])
    return bad
r={'assembly_collisions':check(unit()),'rigid_path':[]}
print('unit',r,flush=True)
for t,h in [(20,q) for q in [6.1,5,4,3,2,1,.5,.2]]+[(q,0) for q in [*range(20,3,-2),3,2.5,2,1.8,1.5,1,.5,0]]:
    rigid=rot(fixed,t).translate((0,0,h))
    collision=round(rigid.intersect(deck).Volume(),6)
    angle=math.radians(t-1.8)
    b=43.30*math.sin(angle)
    delta=0 if abs(b)>2.05 else max(0,41.55-(43.30*math.cos(angle)-math.sqrt(2.05**2-b*b)))
    nose=cq.Compound.makeCompound([tip(a+t,delta).translate((0,0,h)) for a in det])
    excess=round(nose.intersect(deck).Volume(),6)
    r['rigid_path'].append(dict(deg=t,lift=h,flex_required=round(delta,4),hard_collision=collision,tip_after_radial_shift=excess))
    if collision or excess: print(r['rigid_path'][-1])
r['locked_lift_1_overlap_mm3']=round(cap.translate((0,0,1)).intersect(deck).Volume(),5)
r['flex_nominal_peak_mm']=max(p['flex_required'] for p in r['rigid_path'])
r['free_pin_to_cap_mm']=round(30.5-B-F,3)
r['height']=cap.BoundingBox().zmax
r['band_top_mm']=32.5-29
r['band_bottom_mm']=4.5-1
r['gap_top_mm']=round(29-28.6,3)
r['gap_bottom_mm']=round(4.9-4.5,3)
Path('fit.json').write_text(json.dumps(r,indent=2))
print(len(r['rigid_path']),list(r.items())[2:])
