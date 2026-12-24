from interlock import *
from itertools import combinations
# Place the rotating components in global coordinates and test a path with the
# flexure ends moved inward by the theoretical radial clearance demand.
result={}
static=powered()
result['sense_pairs']=check(static)
d=full();d.update(up,Body=(passive,white,7))
result['cold_pairs']=check(d)
d=unit();d.update(opt);d['05_Lid']=(seat,white,6)
result['cap_pairs']=check(d)
gap=min(p.distance(q) for (p,c,g),(q,_,_) in combinations(pads.values(),2))
result['pads_gap']=round(gap,6)
fixed_seat=cq.Compound.makeCompound([seat,*[s[0] for s in opt.values()]])
results=[]
for t,h in [(20,q) for q in [6.1,5,4,3,2,1,.9,.8,.5,.2]]+[(q,0) for q in [20.55,*range(20,3,-2),3,2.5,2,1.8,1.5,1.05,1,.5,.1,0]]:
    angle=math.radians(t-1.8)
    b=43.30*math.sin(angle)
    delta=0 if abs(b)>2.05 else max(0,41.55-(43.30*math.cos(angle)-math.sqrt(2.05**2-b*b)))
    rigid=cq.Compound.makeCompound([hotHard,pcb,*[tip(a,delta) for a in det],*[s[0] for s in pads.values()]])
    u=rot(rigid,t).translate((0,0,h))
    residual=u.intersect(fixed_seat).Volume()
    results.append([t,h,round(delta,6),round(residual,6)])
    if residual>1e-5:print('hit',results[-1],flush=True)
result['theta_lift_deflection_overlap']=results
result['wrong_angle_at_first_pin_contact_mm3']={str(i):round(rot(passive,i).translate((0,0,.8)).intersect(deck).Volume(),4) for i in [0,60,90,140,180,260]}
result['axial_overlap_at_locked_plus_1mm']=round(passive.translate((0,0,1)).intersect(deck).Volume(),6)
# Support pilot play, lower/upper true position and copper boundary variation.
tol=.18+.12+.12+.10+.05
worst=20
for x,_ in pins:
    a,b=path(x)
    for i in range(-200,2201):
        q=i/100
        local=(180 if x<0 else 0)-q
        dc=math.dist(pos(abs(x),local),pos(abs(x),min(b,max(a,local))))
        worst=min(worst,rad-.465-tol-dc)
result['coverage_min_mm']=round(worst,4)
result['samples']=5*2401
print({k:v for k,v in result.items() if k!='theta_lift_deflection_overlap'},flush=True)
Path('check.json').write_text(json.dumps(result,indent=2))
assert not any(result[p] for p in ('sense_pairs','cold_pairs','cap_pairs'))
assert max(row[-1] for row in results)<.00001 and min(result['wrong_angle_at_first_pin_contact_mm3'].values())>0 and worst>.15 and gap>.599
