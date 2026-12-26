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
        bottom=a-travel-1.78
        throat=wedge(P-w-.28,P+w+.28,S-.3,S+2.23,bottom,a-travel+1.78)
        neck=wedge(P-1.36,P+1.36,S-.3,S+2.23,bottom,a+1.35)
        roof=wedge(P-w-.28,P+w+.28,S+.9,S+2.23,bottom,a+1.35)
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
