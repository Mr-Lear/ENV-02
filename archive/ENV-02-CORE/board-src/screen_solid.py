from assembly import *
sys.path.insert(0,'../../tmp/cadlib')
import cadquery as cq
hdefault={'J301':3.4,'U201':3.55,'MIC61':.98,'U52':3.,'U51':1.2,'U53':1.2,'L401':3.5,'U701':2.,'D302':2.5}
ec={}
for r,g in B.items():
 if r.startswith(('TP','WA','SJ')):continue
 x,y,u,v=g.bounds
 ec[r]=cq.Solid.makeBox(u-x,v-y,hdefault.get(r,1.8),(x,y,11.8))
f=cq.importers.importStep('../MECH-M11-Print/CAD/M11-Base.step').val()
for i,t in enumerate(f.Solids()):
 b=t.BoundingBox()
 if b.zmin>=15.35 or b.zmax<=11.801:continue
 if i not in [2,3,36,37,38,39,60,61,62,63,64]:continue
 for r,e in ec.items():
  j=e.BoundingBox()
  if any(getattr(j,k+'min')>=getattr(b,k+'max')+.30 or getattr(j,k+'max')<=getattr(b,k+'min')-.30 for k in 'xyz'):continue
  d=e.distance(t)
  if d<.3: print(i,r,d,e.intersect(t).Volume())
