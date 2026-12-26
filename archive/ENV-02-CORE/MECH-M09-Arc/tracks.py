"""M09, lower-board top view, copper on BOTTOM of upper module."""
from pairs import *
rad=1.20
def path(x):
    a=180 if x<0 else 0
    return (a-22,a+2)
def trace(x):
    if not x:return cyl(rad,K,K+.035)
    a,b=path(x)
    r=abs(x)
    return wedge(r-rad,r+rad,K,K+.035,a,b).fuse(*[cyl(rad,K,K+.035,*pos(r,t)) for t in (a,b)]).clean()
pads={'J70%d_'%(i+1)+nets[i]+'_mate':(trace(x),gold,7) for i,(x,y) in enumerate(pins)}
# Single D board. One round hole and one elongated alignment slot.
pcb=cyl(14,K+.035,K+1.035).cut(rect(0,14.5,30,6,27,31))
slot=cq.Workplane('XY').center(10,0).slot2D(2.3,1.7,0).extrude(2).val().translate((0,0,27.8))
pcb=pcb.cut(cyl(.85,27,31,-10,0),slot).clean()
# Module underside sample, OD96. Boss, support shoulder and location features molded in.
blank=cyl(48,32,38).fuse(ring(48,45.6,30,32.3),ring(15,8,29.035,32.3)).cut(cyl(8,31,39))
# annular seat backs the D board. No edge at pad level.
blank=blank.cut(rect(0,14.55,31,6,28.8,30.65))
for x in [-10,10]:blank=blank.fuse(cyl(.775,28.35,29.25,x,0))
# provide one positive flat index inside cap and leave x/y space for PCB
blank=blank.fuse(rect(0,12.9,8,2.4,28.8,32.2))
def body(s):
    s=s.cut(cyl(17,28.1,34))
    s=s.fuse(blank,ring(21.82,18.25,25.35,30.65)).clean()
    return s.cut(cyl(8,28,39)).clean()
passive=body(cap)
hard=body(fixed)
up={'Module_board':(pcb,green,7),**pads}
def saveDXF(flip):
    doc=ezdxf.new('R2010');doc.units=4
    sp=doc.modelspace()
    def new(k,c):
        doc.layers.add(k,color=c);return {'layer':k}
    def pt(x,y):return (-x if flip else x,y)
    edge=new('BOARD',7)
    a=math.degrees(math.asin(11.5/14));q=math.sqrt(14**2-11.5**2)
    sp.add_arc((0,0),14,180-a,360+a,dxfattribs=edge)
    sp.add_line((-q,11.5),(q,11.5),dxfattribs=edge)
    holes=new('NPTH',4)
    sp.add_circle(pt(-10,0),.85,dxfattribs=holes)
    xx=pt(10,0)[0]
    for yy in [-.85,.85]:sp.add_line((xx-.3,yy),(xx+.3,yy),dxfattribs=holes)
    sp.add_arc((xx-.3,0),.85,90,270,dxfattribs=holes)
    sp.add_arc((xx+.3,0),.85,270,450,dxfattribs=holes)
    for i,(x,y) in enumerate(pins):
        layer=new('P%d_'%(i+1)+nets[i],[1,3,2,5,6][i])
        if not x:
            sp.add_circle((0,0),rad,dxfattribs=layer);continue
        lo,hi=path(x);r=abs(x)
        if flip:lo,hi=180-hi,180-lo
        for b in (r-rad,r+rad):sp.add_arc((0,0),b,lo%360,hi%360,dxfattribs=layer)
        for ang,off in [(lo,-180),(hi,0)]:sp.add_arc(pos(r,ang),rad,(ang+off)%360,(ang+off+180)%360,dxfattribs=layer)
    f=out/('bottom-view-X-mirrored.dxf' if flip else 'assembly-XY.dxf')
    doc.saveas(str(f))
    assert len(ezdxf.readfile(str(f)).modelspace())==24
if __name__=='__main__':
    for f in (0,1):saveDXF(f)
    export('M09-land-board',up)
    for k,p in [('M09-cold-module',passive),('M09-board-blank',pcb)]:
        print(k,p.isValid(),len(p.Solids()))
        assert p.isValid() and len(p.Solids())==1
        p.exportStep(str(out/(k+'.step')))
        p.exportStl(str(out/(k+'.stl')),relative=False,tolerance=.016,angularTolerance=.065)
    base=full()
    base.update(up,Body=(passive,white,7))
    print('cold seated conflicts',check(base))
    export('M09-cold-assembly',base)
