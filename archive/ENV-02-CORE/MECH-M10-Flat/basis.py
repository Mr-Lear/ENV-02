"""ENV-02 M07 / locked nominal pose. All lengths in mm."""
from stack import *
from pathlib import Path
import json
out=Path('CAD')
out.mkdir(exist_ok=True)
def wedge(r0,r1,z0,z1,u,v):
    return rot(cq.Workplane('XZ').polyline([(r0,z0),(r1,z0),(r1,z1),(r0,z1)]).close().revolve(v-u,(0,0),(0,1)).val(),u)
def anglebox(a,r,w,d,z0,z1):
    return rot(rect(r,0,w,d,z0,z1),a)
def export(name,d):
    obj=cq.Assembly(name=name)
    for key,(s,c,g) in d.items():
        obj.add(s,name=key,color=cq.Color(*[v/255 for v in bytes.fromhex(c)]))
    path=str(out/(name+'.step'))
    obj.export(path)
    back=cq.importers.importStep(path).val()
    assert back.isValid() and len(back.Solids())==len(d),(name,len(back.Solids()),len(d))
    print(name,len(d),'solids passed',flush=True)
