from stack import *
Hport=A+1.7
r=40
radius=2
theta=acos(1-(Hport-radius)/(2*r))
endY=74+2*r*sin(theta)
def cable():
    boot=cq.Workplane(obj=rect(0,(45.45+64)/2,12,64-45.45,Hport-3,Hport+3)).edges('|Y').fillet(1.5).val()
    tail=cq.Solid.makeCone(2.91,2.25,10,(0,64,Hport),(0,1,0))
    def pt(t):return cq.Vector(0,74+r*sin(t),Hport-r*(1-cos(t)))
    def sec(t):return cq.Vector(0,endY-r*sin(t),radius+r*(1-cos(t)))
    arc=cq.Edge.makeThreePointArc
    path=cq.Wire.assembleEdges([arc(pt(0),pt(theta/2),pt(theta)),arc(sec(theta),sec(theta/2),sec(0)),cq.Edge.makeLine(sec(0),cq.Vector(0,265,radius))])
    line=cq.Workplane('XZ',origin=pt(0)).circle(radius).sweep(path).val()
    return {'USB_overmold':(boot,'383e44',10),'USB_tail':(tail,'474e55',10),'USB_cable':(line,'333941',10)}

