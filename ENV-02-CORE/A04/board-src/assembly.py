from lay import *
from shapely.affinity import rotate
from itertools import combinations
import json
out=Path('../Release/PCB-A')
out.mkdir(exist_ok=True,parents=True)
D={'U201':(25.5,18),'MIC61':(2.65,3.50),'U52':(6.8,2.35),'U53':(3,2.5),'U51':(3.,3.),'J301':(9.2,7.35),'D302':(5.2,2.6),'U301':(2.,2.),'U401':(2.8,2.9),'L401':(7.,6.6),'U701':(4.9,6.0),'D701':(2.9,2.5),'U801':(2.9,2.8),'D304':(2.9,2.8)}
def body(r):
 x,y,a=pts[r]
 if r=='J201':return box(x-1.27,y-1.27,x+13.97,y+1.27)
 if r.startswith(('TP','SJ','WA')):return union_all([rect(p)for p in pads if p['r']==r]).convex_hull
 if r in D:w,h=D[r]
 elif r.startswith('D'):w,h=1,.6
 elif r in ('C404','C405','C201','C401','R701'):w,h=3.2,1.6
 elif r in ('C51','C803'):w,h=2,1.25
 else:w,h=1.6,.8
 if r=='U201': x=-31.75
 elif r=='MIC61': y-=.104
 elif r=='U52':y-=.4
 elif r=='J301':y+=.67
 elif a%180:w,h=h,w
 return box(x-w/2,y-h/2,x+w/2,y+h/2)
B={r:body(r) for r in pts if r not in ('R203','R204','D61')}
def check_bodies():
 close=[]
 for a,b in combinations(B,2):
  d=B[a].distance(B[b])
  if d<.3:close.append((round(d,3),a,b,round(B[a].intersection(B[b]).area,5)))
 print('body gaps',sorted(close))
 top=[(round(Point(x,y).distance(g),3),r)for x,y,d in holes[:4]for r,g in B.items()]
 print('screws',sorted(top)[:5])
 print('outermost',sorted([(round(max(hypot(*p) for p in g.exterior.coords),3),r)for r,g in B.items()])[-5:])
 for k,g in B.items():
  for p in pads:
   if k==p['r']:continue
   if g.intersects(rect(p)):print('intrusion',k,p['r'],p['p'],round(g.intersection(rect(p)).area,4))
if __name__=='__main__':check_bodies()

