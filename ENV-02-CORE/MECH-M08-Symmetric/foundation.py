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
# Angles CCW from +X. Unlock by +20 degrees viewed from above.
travel=20
axes=[(0,12),(120,9),(240,9)]
det=[-90,90]
deck=parts['05_Lid'][0]
ears=[]
for u,width in axes:
    lo=u-width/2
    hi=u+width/2
    stem=wedge(33.8,35.8,24.1,29.65,lo,hi)
    toe=wedge(33.8,38,22.95,25.10,lo,hi)
    ears.append(stem.fuse(toe).clean())
    # bottom stop is exact; insertion window has +/- 0.55 degrees play
    slot=wedge(33.5,36.1,22.6,30,lo,hi+travel+.55)
    pocket=wedge(33.5,38.3,22.6,25.2,lo,hi+travel+.55)
    throat=wedge(33.5,38.3,22.6,30,lo+travel-.55,hi+travel+.55)
    deck=deck.cut(slot.fuse(pocket,throat).clean())
def export(name,d):
    obj=cq.Assembly(name=name)
    for key,(s,c,g) in d.items():
        obj.add(s,name=key,color=cq.Color(*[v/255 for v in bytes.fromhex(c)]))
    path=str(out/(name+'.step'))
    obj.export(path)
    back=cq.importers.importStep(path).val()
    assert back.isValid() and len(back.Solids())==len(d),(name,len(back.Solids()),len(d))
    print(name,len(d),'solids passed',flush=True)
