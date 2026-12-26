from flat import *
import struct, csv, sys, math, json
from collections import Counter
from pathlib import Path
base=Path('../Release/Mechanical')
for folder in ['STL','STEP','REFERENCE','SOFT']:
    (base/folder).mkdir(exist_ok=True, parents=True)
pitch=22
def mark(part,zlo,zhi,entry=False):
    # Dot marks insertion point, full line marks locked.
    r=part.cut(anglebox(90,48, .70,1,zlo,zhi))
    if entry:
        q=cq.Solid.makeCylinder(.57,1,(0,47.60,(zlo+zhi)/2),(0,1,0))
        r=r.cut(rot(q,4))
    return r.clean()
deck=mark(deck,T+1,S-1.1,True)
cap=mark(cap,S-.3,Z-1.1)
parts['05_Lid']=(deck,white,6)
# Seal empty top completely. Same female recess as cap to avoid loading exposed probes.
top=deck.fuse(rect(0,0,28.7,16.7,T,S-.4)).clean()
deck=holes(deck,studs,2.45,T-3,S+1).clean()
parts['05_Lid']=(deck,white,6)
cup=slots(cyl(R,S,S+3.5).cut(cyl(10,S-.2,S+1.40)))
cup=cup.fuse(ring(R,ri,S+3,S+pitch+T-S))
for x,y in rails:
    cup=cup.fuse(cyl(3.25,S+3,T+pitch,x,y)).cut(cyl(.80,14+pitch,T+pitch+1,x,y))
cup=mark(cup,S-.2,S+3)
def shift(p):return p.translate((0,0,pitch))
upper=shift(top)
def asm(empty):
    a=full();a.update(pads)
    for i,(x,y) in enumerate(pins):
        a[f'J70{i+1}']=(pogo(x,F),gold,5)
    if empty:
        a['UpperShell']=(cup,white,8)
        a['UpperLock']=(upper,white,8)
        for k,(p,c,g) in list(a.items()):
            if k.startswith(('TPE_','Screw_Top')):
                a['Upper_'+k]=(shift(p),c,8)
    a['Cap']=(shift(cap) if empty else cap,silver,8)
    return a
def validate_stl(fn):
    data=fn.read_bytes()
    n=struct.unpack_from('<I',data,80)[0]
    assert len(data)==84+n*50
    edges=Counter()
    volume=0
    for face in struct.iter_unpack('<12fH',data[84:]):
        p,q,r=face[3:6],face[6:9],face[9:12]
        edges.update([(p,q),(q,r),(r,p)])
        volume+=(p[0]*(q[1]*r[2]-q[2]*r[1])-p[1]*(q[0]*r[2]-q[2]*r[0])+p[2]*(q[0]*r[1]-q[1]*r[0]))/6
    bad=sum(1 for a,b in edges if edges[a,b]!=1 or edges[b,a]!=1 or a==b)
    return {'triangles':n,'bad_edges':bad,'volume_mm3':round(volume,2)}
def printpart(label,shape,soft=False):
    assert shape.isValid() and len(shape.Solids())==1,label
    bb=shape.BoundingBox()
    centered=shape.translate((-(bb.xmin+bb.xmax)/2,-(bb.ymin+bb.ymax)/2,-bb.zmin))
    stl=base/('SOFT' if soft else 'STL')/(label+'.stl')
    step=base/('SOFT' if soft else 'STEP')/(label+'.step')
    centered.exportStl(str(stl),relative=False,tolerance=.012,angularTolerance=.055,parallel=False)
    centered.exportStep(str(step))
    test=cq.importers.importStep(str(step)).val()
    assert test.isValid() and len(test.Solids())==1 and abs(test.Volume()-centered.Volume())<.01,label
    result=validate_stl(stl)
    result.update({"bbox_mm":[round(h,3) for h in (bb.xlen,bb.ylen,bb.zlen)]})
    print(label,result,flush=True)
    assert result['volume_mm3']>0 and abs(result['volume_mm3']-shape.Volume())<max(.05,shape.Volume()*.003) and not result['bad_edges'],label
    return result
def generate():
    outitems={'01_Base':bottom,'02_Sleeve':body,'03_Deck':deck,'04_BoardB_clamp':tray,'05_Cap':cap,
             '06_Mic_duct':duct,'07_Clear_window':parts['04_Optical_window'][0],
             '08_Upper_cup':cup,'09_Upper_deck':upper}
    softitems={'10_Feet_x1':parts['02_Rubber_foot'][0],'11_Ring_x6':ring(2.95,1.5,0,1.40),'12_Mic_PCB_seal_x1':seat,'13_Mic_wall_seal_x1':face}
    checks={n:printpart(n,p) for n,p in outitems.items()}
    checks.update({n:printpart(n,p,True) for n,p in softitems.items()})
    (base/'REFERENCE'/'mesh.json').write_text(json.dumps(checks,indent=2))
def pose():
    def touch(s,t):
        return round(max(0,s.intersect(t).Volume()),7)
    data=[]
    for t,h in [(4,z) for z in [2.1,1.8,1.5,1,.84,.8,.5,.2,.14,.05,0]] + [(a/4,-.08) for a in range(16,-1,-1)]+[(a/4,0) for a in range(16,-1,-1)]:
        vv=[touch(rot(part,t).translate((0,0,h)),deck) for part in [cup,cap]]
        data.append([t,h,*vv])
    print('poses',len(data),max(max(l[2:]) for l in data),flush=True)
    assert max(max(l[2:]) for l in data)<1e-6
    blockage={str(t):touch(rot(cup,t).translate((0,0,.8)),deck) for t in [0,64,124,184,244,304]}
    hold=touch(cup.translate((0,0,.5)),deck)
    assert min(blockage.values())>0 and hold>0
    checks=dict(deg_lift_cup_cap_mm3=data,wrong_angles_mm3=blockage,locked_lift_0p5_mm3=hold,cap_tip_nominal_mm=round(S+1.4-B-F,2),nominal_loom_mm=round(run,3))
    (base/'REFERENCE'/'poses.json').write_text(json.dumps(checks,indent=2))
def whole():
    checks={}
    for extra in [False,True]:
        d=asm(extra)
        name='M11-Stack' if extra else 'M11-Base'
        overlaps=check(d)
        print(name,'interference',overlaps,flush=True)
        assert not overlaps
        export(name,d)
        (base/'REFERENCE'/(name+'.step')).write_bytes((out/(name+'.step')).read_bytes())
        checks[name]=dict(solids=len(d),intersections_mm3=overlaps)
    # Remove cap and deck for programming, test space for temporary straight fixture.
    fixture=rect(-22.65,15.5,16.5,4,A+.05,36)
    bodies={k:v for k,v in asm(False).items() if v[2] in (1,2,3) and not k.startswith('J201')}
    hits=[k for k,(part,col,group) in bodies.items() if fixture.intersect(part).Volume()>1e-6]
    assert not hits,hits
    checks['J201_fixture_open_deck']={'dimensions_xy_mm':[16.5,4],'intersections':hits}
    pcba.exportStep(str(base/'REFERENCE'/'PCB-A04.step'))
    for lift in [1,2,3]:
        d=full(lift)
        overlaps=check(d)
        print(lift,overlaps,flush=True)
        checks['lift_'+str(lift)]=overlaps
        assert not overlaps
    (base/'REFERENCE'/'assemblies.json').write_text(json.dumps(checks,indent=2))
if __name__=='__main__':
    for opt,fn in [('parts',generate),('pose',pose),('asm',whole)]:
        if len(sys.argv)==1 or opt in sys.argv:fn()

