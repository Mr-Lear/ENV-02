from fp import *
import sys,math,os
sys.path.insert(0,'lib')
from shapely import Point,box,LineString,union_all,Polygon
from math import cos,sin,pi,atan2,hypot
from pathlib import Path
def polar(r,a):return (r*cos(a*pi/180),r*sin(a*pi/180))
mic=polar(38.8,-65)
outline=Point(0,0).buffer(42,128).union(box(-6,-44.8,6,44.8)).difference(box(-50,-10,-38.5,10))
for a in [60,150,245]:outline=outline.difference(Point(*polar(44.3,a)).buffer(3.8,32))
for y in [-3.6,3.6]:outline=outline.difference(LineString([(34.6,y),(45,y)]).buffer(.6,16))
holes=[(*polar(35,a),2.4) for a in [42,132,222,318]]+[(i*2.90,39.15,.6) for i in [-1,1]]+[(*mic,.5)]
pts={};pads=[]
def put(r,x,y,a=0):
 assert r not in pts
 pts[r]=[x,y,a]
 if r=='J201':z=[(str(i+1),2.54*i,0,1.8,1.8,0) for i in range(6)]
 elif r.startswith('TP'):z=[('1',0,0,1,1,0)]
 elif r.startswith('SJ'):z=[('1',-.55,0,.9,1.25,0),('2',.55,0,.9,1.25,0)]
 elif r.startswith('WA'):z=[('1',0,0,1.9,1.9,0)]
 else:
  f=FP[foot[r]];z=[]
  for p in f:
   if 'path' in p['defaultPad']:
    t=[d*.0254 for d in p['defaultPad']['path'] if isinstance(d,(int,float))]
    X,Y=t[::2],t[1::2]
    z.append((p['num'],round(.5*(max(X)+min(X)),3),round(.5*(max(Y)+min(Y)),3),round(max(X)-min(X),3),round(max(Y)-min(Y),3),0))
   else:z.append(geom(p))
  if r=='MIC61':z=[p for p in z if p[0]!=str(3)]+[('3',0,-.814,1.6,1.6,0)]
 for pin,u,v,w,h,b in z:
  c,s=polar(1,a);xx=round(x+u*c-v*s,4);yy=round(y+u*s+v*c,4)
  if (a+b)%180:w,h=h,w
  n=nets[r][pin]
  if n=='NC':n='NC_'+r+'_'+pin
  drill=1 if r=='J201' or r.startswith('WA') else .8 if r=='J301' and len(pin)==1 else 0
  pads.append(dict(r=r,p=pin,x=xx,y=yy,w=w,h=h,n=n,drill=drill))
foot['D304']=foot['U801'];foot['R317']=foot['R318']=foot['R301']
put('J301',0,40.356,180);put('U201',-28,0,90);put('U52',0,-43.5,180);put('MIC61',mic[0],mic[1]+.814);put('U51',39.5,0);put('U53',0,0)
for i in range(5):put('WA'+str(i+1),3*i-6,27.5)
for line in """
D304 0 33.5
R317 -20.45 -11.6 90
R318 -21.75 -11.6 90
D301 3.5 36.1
D303 -3.7 36.1 180
R301 4 34.5
R302 -5 34.5 180
R311 5 32.8
R312 7.8 32.8
C304 8 34.4
R313 -6 32.8 180
R314 -9 32.8 180
C305 -9 34.4 180
TP301 6.3 39.4
D302 9.8 37
U301 12 29 270
C301 13.6 31.8
C302 10.7 31.8 180
C303 9.2 26.5 180
R310 9.2 28 180
R305 13.8 34
R306 17 34
R307 16.5 31.8
R308 19.4 31.8
R309 7 30.9 180
TP303 7 29.2
TP302 10 24.8
R315 8 24.4 180
R316 8 22.9 180
C306 8 21.4 180
SJ301 14 25
U401 16 18
C402 19 19 270
C401 21 19.3 270
C403 16 15.7
L401 21.15 13
R401 12.7 19 180
R402 12.7 17.5
C404 23 8 180
C405 23 5.8 180
SJ201 26.4 10
TP401 13 16
TP402 26.5 7
SJ302 -1 23.6 180
U801 -6 20 180
C801 -3.5 23.9 180
C802 -3.6 22.5 180
C803 -7 23.7 180
D801 -7.8 25.9
R801 -6 16.8 270
R802 -8.5 20.6 90
R803 -8.5 17.1 270
R804 -8.4 14
TP801 -4.5 16
TP802 -6 13
TP803 -8.5 12.5
U701 1.5 16.6
C701 -2.2 19.4 180
C702 -2.2 17.9 180
D701 2 24.1 180
R701 5.3 18 90
SJ701 4.8 21.7
R702 3.5 11 90
R703 5.5 11 90
R704 -.5 11 90
R705 -2.2 11 90
R706 1.5 11 270
R707 8 18.6
R708 8 17
D702 6.5 25.5
R51 6 4
R52 6 2.5
TP51 8 4
TP52 8 2.5
C53 3 0 270
C54 1 -3 180
C52 1 -40.8
C51 35.6 -1 180
R53 35.6 1.2 180
R61 19 -28 270
C61 17 -31.6 180
R62 13.3 -34 180
D61 16 -30 180
R64 13 -32 180
R63 -32 -11.5 180
TP61 19 -30
TP62 21 -30
C201 -36.4 -12.4 270
C202 -34.5 -11.5 270
C203 -32.5 -13.5 180
R201 -32.5 -15
R202 -20 11.5
R203 -16.7 -7
R204 -16.7 7
R205 -34 11.5 180
J201 -29 15.5
""".strip().splitlines():
 k,*args=line.split();put(k,*map(float,args))
assert not set(nets)-set(pts),set(nets)-set(pts)
def rect(p):
 x,y,w,h=(p[k] for k in 'xywh')
 if (p['r']=='J201' and p['p']!='1') or p['r'].startswith(('WA','TP','MIC')) and w==h:return Point(x,y).buffer(w/2,32)
 return box(x-w/2,y-h/2,x+w/2,y+h/2)
def check():
 for i,p in enumerate(pads):
  g=rect(p);k=p['r']+'.'+p['p']
  if not outline.buffer(-.25).covers(g):print('edge',k,p['x'],p['y'])
  for j,(x,y,d) in enumerate(holes):
   if j==6 and k=='MIC61.3':continue
   if g.distance(Point(x,y))< (2.8 if j<4 else .2+d/2):print('hole',j,k)
  for q in pads[:i]:
   if abs(p['x']-q['x'])>6 or abs(p['y']-q['y'])>6:continue
   if g.distance(rect(q))<(.14 if p['r']==q['r'] else .34): print('gap',k,q['r'],q['p'],round(g.distance(rect(q)),3))
if __name__=='__main__':check();print(len(pads),len(nets));print([p for p in pads if p['r']=='MIC61'])

