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
track=41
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
def ball(r,z,a):
    x,y=pos(track,a)
    return cq.Solid.makeSphere(r,(x,y,z),angleDegrees1=-90)
# replaceable spring plungers shown as travel envelopes, not purchased parts
hardware={}
for j,a in enumerate(det):
    x,y=pos(track,a)
    deck=deck.cut(cyl(2.1,21.9,30,x,y))
    hardware['socket'+str(j)]=(ring(2.0,1.57,22.0,28.5).translate((x,y,0)),'555e68',6)
    hardware['ball'+str(j)]=(ball(1.5,27.98,a),'cca052',6)
# Alignment ticks at entry and lock
for a in (-90,-70):
    deck=deck.cut(anglebox(a,47.94,.50,.82,26.0,28.85))
deck=deck.clean()
parts['05_Lid']=(deck,white,6)
def apply_lock(s,h):
    s=s.fuse(*ears)
    for a in det:
        s=s.cut(ball(1.8,27.68,a))
    return s.cut(anglebox(-90,47.95,.52,.88,28.9,h)).clean()
# Plain cap, no key and no conductive contact.
cap=cyl(48,30.5,32.5).fuse(ring(48,45.6,29,30.6),ring(30.2,27.8,29,30.6),ring(42.95,39,29,30.6),ring(38.35,33.45,29,30.6),ring(21.55,19.65,25.65,30.6))
cap=apply_lock(cap,32.7)
# Fixed core, with radial tongue, stationary contact landings and axial flange.
core=cyl(32.45,29,31).fuse(cyl(29.95,30.75,35.8),cyl(13,K+.15,29.35),ring(21.85,18.15,25.3,29.45),rect(0,23,5,5,25.3,29.45)).clean()
# Captured ring, the key core and the sensor shell stay still.
collar=ring(48,32.75,29,35.5).fuse(ring(33.0,30.25,31.1,35.5))
# Integral pin on upper gauge in a blind sector. Clearance beyond nominal stops.
collar=collar.cut(wedge(33.6,36.4,32,36,38.0,62.0))
collar=apply_lock(collar,35.7)
gauge=cyl(48,35.8,38.6).fuse(cyl(1,32.4,36,*pos(35,60))).clean()
# Three core fixing bores. Gauge screw heads on fixture side.
for a in [15,135,255]:
    x,y=pos(26,a)
    core=core.cut(cyl(1.05,30,36,x,y))
    gauge=gauge.cut(cyl(1.35,35,39,x,y),cyl(2.4,37,39,x,y))
pads={'Pad'+str(i):(cyl(1.1,K,K+.15,x,y),gold,7) for i,(x,y) in enumerate(pins)}
def stack7(module=True):
    d=full()
    d.update(hardware)
    if module:
        d.update(pads,Core=(core,'d9d6ce',7),Ring=(collar,'437d78',7),Gauge=(gauge,white,7))
    else:
        d.update(Cap=(cap,silver,8))
        for i,(x,y) in enumerate(pins):
            d['J70'+str(i+1)]=(pogo(x,F),gold,5)
    return d
def export(name,d):
    obj=cq.Assembly(name=name)
    for key,(s,c,g) in d.items():
        obj.add(s,name=key,color=cq.Color(*[v/255 for v in bytes.fromhex(c)]))
    path=str(out/(name+'.step'))
    obj.export(path)
    back=cq.importers.importStep(path).val()
    assert back.isValid() and len(back.Solids())==len(d),(name,len(back.Solids()),len(d))
    print(name,len(d),'solids passed',flush=True)
if __name__=='__main__':
    for name,shape in [('A-seat',deck),('B-cap',cap),('C-collar',collar),('D-core',core),('E-gauge',gauge)]:
        assert len(shape.Solids())==1 and shape.isValid(),name
        shape.exportStep(str(out/(name+'.step')))
        shape.exportStl(str(out/(name+'.stl')),relative=False,tolerance=.018,angularTolerance=.07)
    export('M07-cap',stack7(False))
    export('M07-module',stack7(True))

