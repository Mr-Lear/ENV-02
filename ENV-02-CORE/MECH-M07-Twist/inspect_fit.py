from twist import *
from motion import center
from itertools import combinations
def hit(s,t):
    if not s.BoundingBox().isOut(t.BoundingBox()) if hasattr(s.BoundingBox(),'isOut') else True:
        return max(0,s.intersect(t).Volume())
    return 0
def overlaps(a):
    bb={k:s.BoundingBox() for k,(s,_,_) in a.items()}
    errs=[]
    for i,j in combinations(a,2):
        if not any(getattr(bb[i],v+'max')<=getattr(bb[j],v+'min')+.000001 or getattr(bb[j],v+'max')<=getattr(bb[i],v+'min')+.000001 for v in 'xyz'):
            vol=hit(a[i][0],a[j][0])
            if vol>1e-5:errs.append([i,j,round(vol,6)])
    return errs
r={}
for m in (False,True):
    key='module' if m else 'cap'
    r[key]=overlaps(stack7(m))
    print(key,r[key],flush=True)
r['poses']=[]
# spherical tangency with the socket lip
for theta,dz in [(20,z) for z in (6.1,5,4,3,2,1,.5,.2)]+[(a,0) for a in [*range(20,1,-2),1.5,1,.75,.5,.25,.1,0]]:
    row={'deg_from_lock':theta,'lift':dz}
    z=center(theta,dz)
    spheres=cq.Compound.makeCompound([ball(1.5,z,a) for a in det])
    for name,p in [('cap',cap),('collar',collar)]:
        move=rot(p,theta).translate((0,0,dz))
        row[name+'_mm3']=round(hit(deck,move)+hit(spheres,move),6)
        if name=='collar':
            row['stationary_mm3']=round(hit(rot(p,theta),gauge)+hit(rot(p,theta),core)+hit(deck,core.translate((0,0,dz))),6)
    r['poses'].append(row)
    print(theta,dz,list(row.values())[2:],flush=True)
r['axial_lift_mm']={'ear_to_roof':.10,'core_to_collar':.10,'max_before_tolerances':.20,'contact_compression_seated':.8,'remaining_after_lift':.6}
r['vertical_blocking_mm3_at_lift_1_locked']=round(hit(deck,collar.translate((0,0,1))),4)
r['wrong_index_120_mm3']=round(hit(deck,rot(collar,140)),4)
r['wrong_index_240_mm3']=round(hit(deck,rot(collar,260)),4)
Path('fit.json').write_text(json.dumps(r,indent=2))
print(list(r.items())[-3:])
