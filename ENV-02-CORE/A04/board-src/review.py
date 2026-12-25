from lay import *
from shapely import STRtree
from collections import defaultdict
res=json.load(open('out.json'));tr=res['tr'];vias=res['vias']
def layer(l):
 parts=[]
 for p in pads:
  if l==0 or p['drill']:
   parts.append((rect(p),p['n'],p['r']+'.'+p['p']))
 for v in vias:parts.append((Point(v['x'],v['y']).buffer(.25,16),v['n'],'via'))
 for i,t in enumerate(tr):
  if t['l']==l:parts.append((LineString(t['xy']).buffer(t['w']/2),t['n'],'t'+str(i)))
 return parts
def verify():
 for l in [0,1]:
  parts=layer(l);tree=STRtree([x[0] for x in parts]);mn=1
  for i,(g,n,k) in enumerate(parts):
   for j in tree.query(g.buffer(.3)):
    if i>=j:continue
    h,m,r=parts[j]
    if n==m:continue
    d=g.distance(h);mn=min(d,mn)
    if d<.126:print('ERR gap',round(d,3),n,k,m,r)
   if not outline.contains(g):print('ERR out',n,k)
   if g.distance(outline.boundary)<.23:print('ERR edge',n,k)
  print('clearance',l,mn)
 for v in vias:
  pt=Point(v['x'],v['y'])
  for p in pads:
   if abs(p['x']-v['x'])<3 and abs(p['y']-v['y'])<3 and pt.distance(rect(p))<.32:print('ERR padvia',v,p['r'])
 for t in tr:
  if t['n'] in ['VBUS_RAW','SYS_5V','SW','BUCK_IN','3V3_REG']:print(t['n'],t['l'],t['w'],t['xy'][:2],t['xy'][-2:])
if __name__=='__main__':verify()

