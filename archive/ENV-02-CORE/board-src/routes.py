from lay import *
tr=[]
def line(net,w,xy,layer=0):
 tr.append(dict(n=net,w=w,xy=xy,l=layer))
line('USB_DP',.17,[(.25,37.88),(.25,38.8),(.05,39),(-.55,39),(-.75,38.8),(-.75,37),(-.95,36.8),(-.95,32.35)])
line('USB_DM',.17,[(-.25,37.88),(-.25,36.95),(-.05,36.75),(.55,36.75),(.75,36.95),(.75,37.88)])
line('USB_DM',.17,[(.55,36.75),(.95,36.35),(.95,32.35)])
# offset curves USB pair, TOP
for s,n in [(-1,'USB_DP'),(1,'USB_DM')]:
 p=[(s*.95,32.35),(s*.95,31.4),(s*.2,30.65)]
 # elbow, clear WA1
 p=[(s*.95,32.35),(s*.95,31.75)]
 endx=-21.1-.65*s
 p+=[(-.85,30.98-.2*s),(-4.5,30.98-.25*s),(-11.8+.25*s,23.68),(-11.8+.25*s,-9.5),(-18.8,-16.5-.25*s),(-20,-16.5-.25*s),(-21.1-.25*s,-15.4),(-21.1-.25*s,-14), (endx,-13.55),(endx,-12.35)]
 # stay away from pin 2 of d304
 p[1:3]=[(s*.95,31.9 if s<0 else 31.38),(-1.7,31.23) if s<0 else (.36,30.79)]
 line(n,.18,p)
 line(n.replace('USB','MCU'),.2,[(endx,-10.85),(endx,-8.9)])
# broad bus at rear of connector across VBUS pins
line('VBUS_RAW',.32,[(-2.4,37.88),(-2.4,38.565),(-1.93,39.035),(-1.93,39.65),(-1.53,40.05),(1.53,40.05),(1.93,39.65),(1.93,39.035),(2.4,38.565),(2.4,37.88)])
# supply breakout
line('VBUS_RAW',.30,[(11,29.235),(13,29.235)])
line('SYS_5V',.30,[(11,28.735),(13,28.735)])
# Reserve margin near speaker hole, rails, stud etc
obs=[(x,y,d/2+.23 if i>=4 else 2.8) for i,(x,y,d) in enumerate(holes)]
obs+=[(*polar(44.3,a),4) for a in [60,150,245]]
json.dump(dict(pads=pads,tr=tr,obs=obs),open('in.json','w'))

