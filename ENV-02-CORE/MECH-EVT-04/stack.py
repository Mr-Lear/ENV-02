"""M04 assembly in mm. Component shapes & fasteners are engineering envelopes."""
from model import *
import csv
from math import pi, acos, degrees
with open('../CORE-EVT-A/PinMap.csv',encoding='utf-8-sig') as f: netrows=list(csv.DictReader(f))
def net(ref):
    values={p['Net'] for p in netrows if p['Ref']==ref}
    assert len(values)==1
    return values.pop()
nets=[]
for i in range(1,6):
    n=net(f'WA{i}')
    assert n==net(f'WB{i}')==net(f'J70{i}')
    nets.append(n)
# Reference bodies of secondary parts for reservation only.
blocks={'U301':(0,34,2,2,1),'U401':(-11,30,3,3,1.3),
        'L401':(-16.8,29.5,7,6.6,3.5),'U701':(13,22,5,6.2,2)}
for tag,(x,y,w,d,h) in blocks.items():
    add(tag+'_REF',rect(x,y,w,d,A,A+h),'485159' if tag=='L401' else ink,2)
tp=[(-6.35+i*2.54,-18) for i in range(6)]
for i,(x,y) in enumerate(tp):
    add(f'TP{205+i}',cyl(.5,A,A+.035,x,y),gold,2)
# L-shaped insulating edge mask, outside soldered tails
mask=rect(0,45.025,12,.45,Ab-.4,A-.1).fuse(rect(0,44.375,12,.95,Ab-.4,Ab))
add('J301_Edge_mask',mask,'1c2529',2,True)
# Slotted port is checked with the envelope of a moulded plug boot only.
plug=capsule(12,6,A+1.7,ri-.55,R+12)
plug_big=capsule(14,8,A+1.7,ri-.55,R+12)
# Acoustic duct: conformable gasket at wall and planar gasket against PCB.
seat=rect(38.8,0,4.4,4.4,Ab-.45,Ab).cut(cyl(.85,Ab-1,Ab+1,38.8,0))
face=rect(46.1,0,2,5.6,mz-2.35,mz+2.35).intersect(cyl(ri,0,A))
face=face.cut(cq.Solid.makeCylinder(1.2,5,(44,0,mz),(1,0,0)))
add('MIC_PCB_gasket',rot(seat,mic_angle),'aab7c1',2,True)
add('MIC_wall_gasket',rot(face,mic_angle),'aab7c1',2,True)
parts['Acoustic_path_REF'][0].exportStl('stl/MIC_duct.stl',relative=False,tolerance=.02)
# Heads with pilot-diameter cores, no simulated threads.
def screw(x,y,z,direction,length):
    a,b=sorted([z,z+direction*length])
    c,d=sorted([z,z-direction*1.6])
    return cyl(.8,a,b,x,y).fuse(cyl(2,c,d,x,y))
for label,xy,z,d,l,group in [('A',studs,A,-1,8,2),('B',bp,B-Bt-2,1,6,5),
                               ('Bottom',rails,3.4,1,10,1),('Top',rails,S-2.8,-1,12,6)]:
    for i,(x,y) in enumerate(xy):
        add('Screw_'+label+str(i+1),screw(x,y,z,d,l),silver,group)
# Solder envelopes around each plated wire hole, on opposite faces.
for i,(x,y) in enumerate(wa):
    add(f'WA{i+1}',cyl(1.05,Ab-.95,Ab,x,y),'b6c2cb',2)
    add(f'WB{i+1}',cyl(1.05,B,B+1,x,5),'b6c2cb',5)
# Two tangent arcs and three straight runs, equal centreline length in each pose.
bend=4.5
dy=wa[0][1]-wb[0][1]
run=B-Bt-A+dy+(pi-4)*bend
def profile(lift):
    def solve(t):
        line=(dy-2*bend*(1-cos(t)))/sin(t)
        tails=run-line-2*bend*t
        return tails+line*cos(t)+2*bend*sin(t)-(B-Bt-A+lift),line,tails
    lo,hi=radians(49),pi/2
    assert solve(lo)[0]>0 and solve(hi)[0]<.0001
    for _ in range(45):
        t=(lo+hi)*.5
        if solve(t)[0]>0:lo=t
        else:hi=t
    _,line,tails=solve(t)
    z=B-Bt+lift
    a=z-(tails-1.5)
    assert z-a>2
    def curve(u):return (5+bend*(1-cos(u)),a-bend*sin(u))
    p=curve(t)
    q=(p[0]+line*sin(t),p[1]-line*cos(t))
    def last(u):return (q[0]+bend*(cos(t-u)-cos(t)),q[1]-bend*(sin(t)-sin(t-u)))
    assert math.dist(last(t),(27.5,A+1.5))<1e-6
    return [(5,z),(5,a),curve(t/2),p,q,last(t/2),last(t),(27.5,A)]
def loom(x,r,lift):
    p=profile(lift)
    vec=lambda i:cq.Vector(x,*p[i])
    line=lambda i,j:cq.Edge.makeLine(vec(i),vec(j))
    arc=lambda i,j,k:cq.Edge.makeThreePointArc(vec(i),vec(j),vec(k))
    path=cq.Wire.assembleEdges([line(0,1),arc(1,2,3),line(3,4),arc(4,5,6),line(6,7)])
    assert abs(path.Length()-run)<1e-5
    return cq.Workplane('XY',origin=vec(0)).circle(r).sweep(path).val()
def full(lift=0,gauge=False):
    a=build('A') if not gauge else dict(parts)
    if lift:
        a={k:(s.translate((0,0,lift)) if g in (4,5,6) else s,c,g)
           for k,(s,c,g) in a.items() if not k.startswith('Screw_Top') and g!=8}
    for i,(x,y) in enumerate(wb):
        a[f'W{i+1}_'+nets[i]]=(loom(x,.65 if i<2 else .5,lift),
                              ['cc5037','273e48','259e95','dab048','987abb'][i],9)
    return a


if __name__=='__main__':
    cap=cover('A')
    cap.exportStl('stl/Cap_A.stl',relative=False,tolerance=.02,angularTolerance=.1)
    cap.exportStep('step/Cap_A.step')
    for name in ['U52_REF','U201_REF','U51_REF','J301_REF','L401_REF']:
        a=parts[name][0]
        print(name, 'wall',round(a.distance(body),3),'window',round(a.distance(parts['04_Optical_window'][0]),3),'head', round(min(a.distance(v[0]) for k,v in parts.items() if k.startswith('Screw_A')),3))
    for tag in ['04_Optical_window','02_Rubber_foot']:
        parts[tag][0].exportStl('stl/'+tag+'.stl',relative=False,tolerance=.02,angularTolerance=.1)
