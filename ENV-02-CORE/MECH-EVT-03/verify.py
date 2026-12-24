from model import *
from itertools import combinations
def check(mode):
    assembly=build(mode) if mode!="gauge" else {}
    if mode=='gauge':
        assembly={k:v for k,v in parts.items()}
    doc=cq.Assembly(name='ENV02_M03_'+mode)
    for k,(s,c,g) in assembly.items():
        assert s.isValid() and len(s.Solids())==1
        doc.add(s,name=k,color=cq.Color(*[v/255 for v in bytes.fromhex(c)]))
    out='step/ENV02_M03_'+mode+'.step'
    doc.save(out)
    reloaded=cq.importers.importStep(out).val()
    assert reloaded.isValid() and len(reloaded.Solids())==len(assembly)
    collisions=[]
    for (n,(p,_,_)),(m,(q,_,_)) in combinations(assembly.items(),2):
        u,v=p.BoundingBox(),q.BoundingBox()
        if any(getattr(u,a+'max')<getattr(v,a+'min')+1e-6 or getattr(v,a+'max')<getattr(u,a+'min')+1e-6 for a in 'xyz'):continue
        vol=p.intersect(q).Volume()
        if vol>1e-5:collisions.append([n,m,round(vol,5)])
    result=dict(solids=len(assembly),height=round(reloaded.BoundingBox().zlen,4),overlap_mm3=collisions)
    if mode!='gauge':
        cap=assembly['Cover_'+mode][0]
        cap.exportStep('step/Cap_'+mode+'.step')
        cap.exportStl('stl/Cap_'+mode+'.stl',tolerance=.02,angularTolerance=.07,relative=False)
        result.update(volume_cm3=round(cap.Volume()/1000,3),tip_gap=[round(cap.distance(assembly[f'J70{i}'][0]),4) for i in range(1,6)])
    print(mode,result,flush=True)
    return result
def generate():
    record={mode:check(mode) for mode in ['A','gauge']}
    Path('checks.json').write_text(json.dumps(record,indent=2))
    assert all(not v['overlap_mm3'] for v in record.values())
if __name__=='__main__':generate()

