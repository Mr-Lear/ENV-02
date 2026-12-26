"""A07 nominal placement envelope, not supplier production 3D models."""
from build import *
import cadquery as cq
app=cq.Assembly(name='ENV02-A07')
board=cq.Workplane('XY',origin=(0,0,10.2)).polyline(list(outline.simplify(.008).exterior.coords)[:-1]).close().extrude(1.6).val()
tools=[]
for x,y,d,slot in list(t[:4] for t in holes)+[(x,y,d,0)for x,y,d in m['npth']]:
 if slot:tools.append(cq.Workplane('XY',origin=(x,y,9.5)).slot2D(slot,d,90).extrude(3).val())
 else:tools.append(cq.Solid.makeCylinder(d/2,3,(x,y,9.5)))
board=board.cut(*tools)
assert board.isValid() and len(board.Solids())==1
app.add(board,name='A07',color=cq.Color(.05,.34,.27))
models={}
for r,t in parts.items():
 if r=='J201':continue
 k=t['k'];w,d,h={'usb':(9,7.45,3.4),'ldo':(6.5,7.1,1.85),'c3':(18,20,3.4),'th':(3,3,1.1),'imu':(3,2.5,1),'mic':(2.65,3.5,.98),'als':(6.8,2.35,3.0),'tan':(3.2,1.6,1.85),'10u':(2,1.25,1.4)}.get(k,(1.6,.8,.9))
 if t['a']%180:w,d=d,w
 x=t['x'];y=t['y'] if k!='usb' else 41.725
 so=cq.Solid.makeBox(w,d,h,(x-w/2,y-d/2,11.8))
 for name,old in models.items():
  assert so.intersect(old).Volume()<1e-6,(name,r)
 models[r]=so
 color=(.68,.73,.74) if k in ('c3','usb') else (.82,.69,.38) if r[0]=='C' else (.12,.15,.18)
 app.add(so,name=r,color=cq.Color(*color))
app.save(str(out/'A07-PCBA.step'))
path=out.parents[1]/'archive'/'ENV-02-CORE'/'A04/Release/Mechanical/REFERENCE/M11-Base.step'
sleeves=cq.importers.importStep(str(path)).val().Solids()
shell=next(so for so in sleeves if abs(so.BoundingBox().zmin-4.5)<.01 and abs(so.BoundingBox().zmax-19.5)<.01)
overlaps={r:round(so.intersect(shell).Volume(),6)for r,so in models.items()}
optic=next(so for so in sleeves if abs(so.BoundingBox().ymin+47.2)<.02 and abs(so.BoundingBox().ymax+46.4)<.02)
overlaps['light_vs_window']=round(models['U52'].intersect(optic).Volume(),6)
overlaps['A07']=round(board.intersect(shell).Volume(),6)
test=cq.importers.importStep(str(out/'A07-PCBA.step')).val()
assert test.isValid() and len(test.Solids())==32
print('M11 sleeve interference, mm3',overlaps)
textfile(out/'fit.json',json.dumps(dict(source=path.name,check='nominal bounding boxes vs sleeve, not full assembly',solids=32,overlap_mm3=overlaps),indent=2))
