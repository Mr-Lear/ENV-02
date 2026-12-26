from wire import *
from itertools import combinations
assert Hport==13.5
asm=full()
asm.update(cable())
def check(items):
    issues=[]
    bb={k:s.BoundingBox() for k,(s,_,_) in items.items()}
    for n,m in combinations(items,2):
        u,v=bb[n],bb[m]
        if any(getattr(u,i+'max')<getattr(v,i+'min')+1e-6 or getattr(v,i+'max')<getattr(u,i+'min')+1e-6 for i in 'xyz'):continue
        vol=items[n][0].intersect(items[m][0]).Volume()
        if vol>1e-5:issues.append([n,m,round(vol,5)])
    return issues
out={'height':Z,'seat':S,'port_z':Hport,'A_top':A,'B_top':B,'A_B_gap':B-Bt-A,'pin_clearance':Z-2-B-F}
for name,items in [('low',asm),('service6',full(6)),('mated',full(gauge=True))]:
    out[name]=check(items)
    print(name,out[name],flush=True)
for h in [1,2,3,4,5]:out['wire'+str(h)]=check(full(h))
orig=base_original.intersect(parts['Acoustic_path_REF'][0]).Volume()
out.update(duct_overlap_before=orig,duct_base_clear=bottom.distance(parts['Acoustic_path_REF'][0]),run=run,contact_y=endY)
for name in ('MIC_wall_gasket','U201_REF','J301_Edge_mask','U52_REF'):
    out[name]=bottom.distance(parts[name][0])
for w,h in [(12,6),(14,8)]:
    g=cq.Workplane(obj=rect(0,54.725,w,18.55,Hport-h/2,Hport+h/2)).edges('|Y').fillet(1.5).val()
    out['gauge'+str(w)]=[g.distance(body),g.distance(parts['J301_Edge_mask'][0])]
print(out,flush=True)
Path('check.json').write_text(json.dumps(out,indent=2))
assert not (out['low'] or out['service6'] or out['mated'])
for fname in ['M06-32.5','M06-contact','M06-body']:
    doc=cq.Assembly(name=fname)
    for k,(s,c,g) in asm.items():
        if fname=='M06-body' and g==10:continue
        if fname=='M06-contact' and g not in (4,5,6): continue
        assert s.isValid() and len(s.Solids())==1
        doc.add(s,name=k,color=cq.Color(*[v/255 for v in bytes.fromhex(c)]))
    doc.save(fname+'.step')
    assert cq.importers.importStep(fname+'.step').val().isValid()

