"""M08 direct bayonet. Units mm. Locked orientation, no separate detent components."""
from foundation import *
# Lower cover is the integral seat. No spring pockets or holes through the deck.
channel=deck
bumps=[]
for a in det:
    channel=channel.cut(wedge(39.2,42.9,25.0,29.5,a-3,a+43))
    bumps.append(cyl(1,25.0,28.6,*pos(43.30,a+1.8)))
plain=channel.clean()
deck=plain.fuse(*bumps).clean()
# Same 96-mm OD, 3.5-mm visible bands; recessed seam near the upper end.
flat=cyl(48,30.5,32.5).fuse(ring(48,45.6,29,30.6),ring(46.5,45.6,28.75,29.2),
    ring(30.2,27.8,29,30.6),ring(38.35,33.45,29,30.6),ring(21.55,19.65,25.65,30.6))
fixed=flat.fuse(*ears).clean()
for a in det:
    anchor=wedge(39.9,41.9,25.4,30.65,a+18,a+22)
    arm=wedge(40.0,41.8,25.4,29.4,a-1,a+20)
    fixed=fixed.fuse(arm.fuse(anchor).clean()).clean()
def tip(a,stroke=0):
    return cyl(1.05,25.4,29.4,*pos(41.55-stroke,a))
cap=fixed.fuse(*[tip(a) for a in det]).clean()
parts['05_Lid']=(deck,white,6)
def unit():
    a=full()
    for i,(x,y) in enumerate(pins):a['J70'+str(i+1)]=(pogo(x,F),gold,5)
    a['Cap']=(cap,silver,8)
    return a
if __name__=='__main__':
    for k,p in [('A-seat',deck),('B-cap',cap)]:
        print(k,len(p.Solids()),p.isValid(),flush=True)
        assert len(p.Solids())==1 and p.isValid()
        p.exportStep(str(out/(k+'.step')))
        p.exportStl(str(out/(k+'.stl')),relative=False,tolerance=.016,angularTolerance=.065)
    export('M08-fit',{'seat':parts['05_Lid'],'cover':(cap,silver,8)})
    export('M08-unit',unit())
