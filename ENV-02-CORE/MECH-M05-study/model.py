"""ENV-02 concept M04. Coordinates in mm, +Y rear, +Z up."""
import json, math, sys, os
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root)
sys.path.insert(0,str(root.parents[1]/'tmp/cadlib'))
import cadquery as cq
import ezdxf
from math import cos,sin,radians
cfg=json.loads(Path('dimensions.json').read_text(encoding='utf-8-sig'))
R=cfg['diameter']/2
ri=R-cfg['wall']
S=cfg['seat_z']
A=34 if os.environ.get('M05_OLD')=='1' else cfg['board_A_top']
At=cfg['board_A_thickness']
Ab=A-At
B=S-cfg['seat_to_B']
Bt=cfg['board_B_thickness']
H=cfg['working_height']
F=cfg['free_height']
T=S-8.5
K=B+H
C=cfg['guide_clearance']
assert 0<C<0.4 and Ab-5.6>8.5 and A+9<T and T<B-Bt<B<K<S
for folder in ('step','dxf','stl'): Path(folder).mkdir(exist_ok=True)
def cyl(r,a,b,x=0,y=0):
    return cq.Solid.makeCylinder(r,b-a,(x,y,a))
def ring(r,i,a,b):
    return cyl(r,a,b).cut(cyl(i,a-1,b+1))
def rect(x,y,w,d,a,b):
    return cq.Solid.makeBox(w,d,b-a,(x-w/2,y-d/2,a))
def rot(p,deg):
    return p.rotate((0,0,0),(0,0,1),deg)
def pos(r,deg):
    return r*cos(radians(deg)),r*sin(radians(deg))
def capsule(w,h,z,y0,y1):
    r=h/2
    sh=rect(0,(y0+y1)/2,w-h,y1-y0,z-r,z+r)
    return sh.fuse(*[cq.Solid.makeCylinder(r,y1-y0,(x,y0,z),(0,1,0)) for x in (r-w/2,w/2-r)]).clean()
def holes(part,xy,r,z0,z1):
    return part.cut(*[cyl(r,z0,z1,x,y) for x,y in xy])
def polyxz(points,depth):
    return cq.Workplane('XZ').polyline(points).close().extrude(depth/2,both=True).val()
parts={}
def add(tag,shape,color,group,stl=False):
    solid=shape.clean()
    assert solid.isValid() and len(solid.Solids())==1, (tag,len(solid.Solids()))
    parts[tag]=(solid,color,group)
    if stl and A<20:
        solid.exportStl('stl/'+tag+'.stl',tolerance=.025,angularTolerance=.1,relative=False)
    return solid
white='eeeae2';silver='afb9bf';ink='293c48';gold='daa24b';green='128476'
rails=[pos(ri-1.7,a) for a in (60,150,245)]
studs=[pos(35,a) for a in (42,132,222,318)]
bp=[(x,y) for x in (-11,11) for y in (-5,5)]
pins=[(x,0) for x in (-6,-3,0,3,6)]
wb=[(x,5) for x,y in pins]
mic_angle=-65
mic=pos(38.8,mic_angle)
mz=Ab-3.2
# Lower shell and removable board carrier
bottom=cyl(R,1,8).fuse(ring(ri-.3,ri-1.9,8,10.5))
bottom=holes(bottom,rails,3.65,8,11)
for x,y in studs:
    bottom=bottom.fuse(cyl(3.2,8,Ab,x,y)).cut(cyl(.85,Ab-8,Ab+1,x,y))
bottom=holes(holes(bottom,rails,1.2,0,10),rails,2.25,0,3.4)
base_original=bottom
if A<20:
    bottom=bottom.cut(rot(rect(45,0,4,8,8,11),-65))
add('01_Base',bottom,silver,1,True)
add('02_Rubber_foot',ring(39,34,0,1),'36424a',1)
# One-piece sleeve. Three longitudinal rails are continuous with the wall.
body=ring(R,ri,8,T).cut(ring(R+1,R-1.5,7.9,8.4))
for x,y in rails:
    body=body.fuse(cyl(3.25,8,T,x,y)).cut(cyl(.85,7,17,x,y),cyl(.85,T-9,T+1,x,y))
if A<20:
    opening=cq.Workplane(obj=rect(0,47,15.4,5,A+1.7-4.7,A+1.7+4.7)).edges('|Y').fillet(2.2).val()
    body=body.cut(opening)
else:body=body.cut(capsule(15,7,A+1.7,ri-1,R+1))
body=body.cut(capsule(10,7.6,A+1.25,-R-1,-ri+1))
body=body.cut(rot(cq.Solid.makeCylinder(1.2,7,(ri-2,0,mz),(1,0,0)),mic_angle))
# Real through vents around isolated temperature/humidity island
for angle in (-9,-6,-3,0,3,6,9):
    body=body.cut(rot(rect(ri+1,0,5,1.2,A-5,A+6),angle))
add('03_Sleeve',body,white,3,True)
add('04_Optical_window',capsule(9.6,7.2,A+1.25,-R+.8,-R+1.6),'507885',3)
# Upper cover, location groove, 3 datum stops and spring pin board recess
lid=cyl(R,T,S-.4).fuse(ring(ri-.3,ri-1.9,T-2.5,T))
lid=holes(lid,rails,3.65,T-3,T)
lid=holes(holes(lid,rails,1.2,T-1,S+1),rails,2.25,S-2.8,S+1)
lid=lid.cut(cyl(18,S-1.65,S+1),ring(22,18,S-4.7,S+1),
            rect(0,23,5+2*C,6,S-4.7,S+1))
for a in (90,210,330):
    lid=lid.fuse(cyl(3.1,S-.4,S,*pos(cfg['stop_radius'],a)))
lid=lid.cut(rect(0,0,28.6,16.6,T-1,B))
lid=holes(holes(lid,bp,.85,B-.5,S-2.35),pins,1.25,B-.1,S+1)
# Latch slots with an undercut for the paired, axial snap hooks
for a in (0,180):
    lid=lid.cut(rot(rect(32,0,3.4,7,T-1,S+1),a),
                rot(rect(34.1,0,3.2,7,T-1,S-5.2),a))
lid=lid.cut(rect(0,5,16,3.6,B-.05,B+1.5))
add('05_Lid',lid,white,6,True)
# Main PCB with connector tongues, rail reliefs and a pair of slots at U51
pcb=cyl(cfg['board_A_diameter']/2,Ab,A)
for y in [ri-3.5,-ri+3.5]:
    pcb=pcb.fuse(rect(0,y,12,4.6,Ab,A))
pcb=holes(holes(pcb,rails,3.8,Ab-1,A+1),studs,1.2,Ab-1,A+1)
for y in (-3.6,3.6):
    pcb=pcb.cut(rect(39,y,10,1.2,Ab-1,A+1))
pcb=pcb.cut(rect(-42,0,7,20,Ab-1,A+1))
pcb=pcb.cut(cyl(.25,Ab-1,A+1,*mic))
wa=[(x,27.5) for x,y in wb]
pcb=holes(pcb,wa,.5,Ab-1,A+1)
usb0=ri-.55-200.547*.0254
for side in [-1,1]:
    pcb=pcb.cut(cyl(.30,Ab-1,A+1,side*2.90,usb0-1.206))
    for off,len_y in [(-1.706,1.5),(2.474,1.2)]:
        slot=cq.Workplane("XY").center(side*4.325,usb0+off).slot2D(len_y,.8,90).extrude(At+2).val()
        pcb=pcb.cut(slot.translate((0,0,Ab-1)))
pcba=add('10_PCB_A_REF',pcb,green,2)
pcbb=rect(0,0,28,16,B-Bt,B)
pcbb=holes(holes(pcbb,bp,1.15,B-2,B+1),pins+wb,.5,B-2,B+1)
pcbb=add('11_PCB_B_REF',pcbb,green,5)
tray=holes(rect(0,0,27.8,15.8,B-Bt-2,B-Bt),bp,1.15,B-4,B+1)
tray=tray.cut(rect(0,0,16,4,B-4,B+1),rect(0,5,16,3.3,B-4,B+1))
add('12_B_Support',tray,ink,4,True)
def pogo(x,length):
    return cyl(.4,B-.9,B,x).fuse(cyl(1,B,B+3.65,x),cyl(.45,B+3.65,B+length,x))
for i,(x,y) in enumerate(pins):
    add(f'J70{i+1}',pogo(x,H),gold,5)
# These are placement envelopes, not manufacturing models
add('J301_REF',capsule(9,3.4,A+1.7,ri-8,ri-.55),silver,2)
add('U52_REF',rect(0,-ri+1.75,6.8,2.4,A,A+2.5),ink,2)
add('U51_REF',rect(39.5,0,3,3,A,A+1),white,2)
add('U53_REF',rect(0,0,3,2.5,A,A+1),ink,2)
add('MIC61_REF',rot(rect(38.8-32.06*.0254,0,3.5,2.65,A,A+.98),mic_angle),ink,2)
add('U201_REF',rect(-31.75,0,25.5,18,A,A+3.3),ink,2)
add('RF_shield_REF',rect(-28.5,0,18.5,17,A+3.3,A+3.55),silver,2)
duct=rect(40.6,0,9,5.6,mz-2.4,Ab-.45)
duct=duct.cut(cyl(.85,mz-.1,Ab+1,38.8,0),cq.Solid.makeCylinder(.85,8,(38.4,0,mz),(1,0,0)))
add('Acoustic_path_REF',rot(duct,mic_angle),'40586c',2)
# Mating gauge represents the underside of a future module, in the closed position
mate=cyl(R,S,S+4).fuse(cyl(13,K+.15,S),ring(22-C,18+C,S-3.7,S),
                       rect(0,23,5,5,S-3.7,S))
for a in (0,180):
    hook=polyxz([(31.6,S),(33.4,S),(33.4,S-4.9),(33.7,S-5.2),(34.25,S-6),
                 (33.4,S-7.6),(31.6,S-7.6)],6)
    mate=mate.fuse(rot(hook,a))
add('20_Upper_gauge',mate,'c4ced5',7,True)
for i,(x,y) in enumerate(pins):
    add('Contact_'+str(i+1),cyl(1.1,K,K+.15,x),gold,7)

Z=S+cfg['cap_height']
def cover(mode):
    assert mode=='A'
    rr=R
    top=cyl(rr,S,Z)
    top=top.cut(cyl(rr-1.8,S-1,Z-2))
    # Interior lip screens the seam without touching the deck.
    top=top.fuse(ring(rr-1.8,rr-2.7,S-.25,Z-2))
    top=top.fuse(ring(30.2,27.8,S,Z-2),ring(21.55,19.65,S-3.35,Z-2),
                 rect(0,22.85,4.7,4.9,S-3.35,Z-2))
    for angle in (0,180):
        arm=polyxz([(31.6,Z-2),(33.4,Z-2),(33.4,S-4.9),(33.7,S-5.2),
                    (34.25,S-6),(33.4,S-7.6),(31.6,S-7.6)],6)
        top=top.fuse(rot(arm,angle))
    top=top.cut(rect(0,rr-1,14,5,S-1,S+1.05))
    return top.clean()

def build(mode):
    assembly={k:(s,c,g) for k,(s,c,g) in parts.items() if g!=7}
    for i,(x,y) in enumerate(pins):
        assembly['J70'+str(i+1)]=(pogo(x,F),gold,5)
    cap=cover(mode)
    assert cap.isValid() and len(cap.Solids())==1
    assembly['Cover_'+mode]=(cap,silver,8)
    return assembly

