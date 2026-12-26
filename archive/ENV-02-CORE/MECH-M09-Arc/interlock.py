"""Optional power interlock layout. Not a live insertion qualification."""
from tracks import *
radius=25.6
sensors=[-100,-80]
# Bottom-loaded PCB in underside mill. T=20.5. Envelope only.
opt_board=wedge(22.3,29.4,21.9,22.7,-110,-70)
seat=deck.cut(wedge(22.1,29.6,20.2,22.7,-110.5,-69.5))
# Cut first, machine sensor pockets from underside. A small clearance over the fork.
opt={'Sense_PCB':(opt_board,'1b6661',6)}
for i,t in enumerate(sensors):
    seat=seat.cut(anglebox(t,radius,6.2,4.7,22.2,27.25))
    fork=rect(radius,0,5.5,4,22.7,26.7).cut(rect(radius,0,3,5,23.9,27))
    opt['Fork_'+str(i)]=(rot(fork,t),'252e35',6)
# optical skirt and guide. Excludes the circular pilot and all three datum stops
seat=seat.cut(wedge(radius-1.05,radius+1.05,24.25,30,-123.4,-59.8)).clean()
flag=wedge(radius-.5,radius+.5,24.7,30.85,-122,-81.05)
hot=passive.fuse(flag).clean()
hotHard=hard.fuse(flag).clean()
def powered():
    d=full()
    d.update(opt,**up,Body=(hot,'e6e1d9',7))
    d['05_Lid']=(seat,white,6)
    return d
if __name__=='__main__':
    a=powered()
    for k,p in [('M09-sense-seat',seat),('M09-sense-module',hot)]:
        print(k,p.isValid(),len(p.Solids()))
        assert p.isValid() and len(p.Solids())==1
        p.exportStep(str(out/(k+'.step')))
        p.exportStl(str(out/(k+'.stl')),relative=False,tolerance=.016,angularTolerance=.065)
    print('interlock',check(a),flush=True)
    export('M09-sense-assembly',a)
    a=unit()
    a.update(opt)
    a['05_Lid']=(seat,white,6)
    print('cap',check(a),flush=True)
