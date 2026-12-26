"""ENV-02 M10. Locked pose, +Y towards rear type-C port, dimensions mm."""
from pairs import *
P=38.0
angles=[90,210,330]
travel=4.0
# Radially elongated T-stud above the deck. Receiving pocket is wholly recessed.
def male(i):
    a=angles[i];W=2.85 if i==0 else 2.35
    stem=wedge(P-1.12,P+1.12,S-.50,S+1.35,a-1.35,a+1.35)
    head=wedge(P-W,P+W,S+.90,S+1.85,a-1.35,a+1.35)
    return stem.fuse(head).clean()
def slots(s):
    for i,a in enumerate(angles):
        w=2.85 if i==0 else 2.35
        bottom=a-travel-1.64
        throat=wedge(P-w-.18,P+w+.18,S-.3,S+2.1,bottom,a-travel+1.64)
        neck=wedge(P-1.24,P+1.24,S-.3,S+2.1,bottom,a+1.35)
        roof=wedge(P-w-.18,P+w+.18,S+.9,S+2.1,bottom,a+1.35)
        s=s.cut(roof.fuse(throat,neck).clean())
    return s.clean()
deck=parts['05_Lid'][0].fuse(*[male(i) for i in range(3)]).clean()
pads={}
for i,a in enumerate(angles):
    x,y=pos(38,a+10)
    pad=ring(2.95,1.5,S-.85,S).translate((x,y,0))
    pads['TPE_%s'%i]=(pad,'99a7a1',6)
    deck=deck.cut(ring(3.05,1.43,S-.85,S+.3).translate((x,y,0)))
    deck=deck.fuse(cyl(1.43,S-.49,S-.14,x,y))
deck=deck.clean()
parts['05_Lid']=(deck,white,6)
# Thin decoration cap including narrow clearance for unloaded pins.
cap=slots(cyl(48,S,Z).cut(cyl(10,S-.1,S+1.4)))
# A 2.8mm interface coupon, flat underside, contact discs recessed 0.04.
# Five isolated T inserts in matching plastic, exposed wipe faces only.
panel=slots(cyl(48,S,S+2.8))
coins={}
for i,(x,y) in enumerate(pins):
    cx,cy=pos(x,-2)
    panel=panel.cut(cyl(1.295,S-.2,K+.56,cx,cy),cyl(.59,K+.55,S+3,cx,cy))
    contact=cyl(1.26,K,K+.55,cx,cy).fuse(cyl(.53,K+.5,S+3.3,cx,cy)).clean()
    coins['J70%d_%s_land'%(i+1,nets[i])]=(contact,'d5ab69',7)
panel=panel.clean()
def assembly(extra=False):
    d=full(); d.update(pads)
    if extra:
        d.update(coins,Underside=(panel,white,7))
    else:
        for i,(x,y) in enumerate(pins):d['J70'+str(i+1)]=(pogo(x,F),gold,5)
        d.update(Cap=(cap,silver,7))
    return d
if __name__=='__main__':
    for n,p in [('A_deck',deck),('B_cap',cap),('C_module_bottom',panel),('D_contact',list(coins.values())[0][0]),('E_pad_compressed',pads['TPE_0'][0])]:
        print(n,p.isValid(),len(p.Solids()),flush=True)
        assert p.isValid() and len(p.Solids())==1
        p.exportStep(str(out/(n+'.step')))
        p.exportStl(str(out/(n+'.stl')),relative=False,tolerance=.015,angularTolerance=.06)
    for e in [False,True]:
        obj=assembly(e)
        print('overlap',e,check(obj),flush=True)
        export('M10-module' if e else 'M10-base',obj)
    export('M10-flat-face',{**coins,'panel':(panel,white,7)})
