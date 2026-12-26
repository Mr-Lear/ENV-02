from review import *
from shutil import copyfile
from shapely.geometry.polygon import orient
import itertools,zipfile
assert not res['fails']
out=Path('../Release/PCB-A');out.mkdir(exist_ok=True,parents=True)
dst=Path('Gerber');dst.mkdir(exist_ok=True)
plate=[p for p in pads if p['drill']]
for t in tr:
 if t['n']=='3V3_REG' and t['xy'][0]==[11.95,19]:
  t['xy']=[(11.95,19),(11,18.05),(11,15.25),(16.9,9.35),(23.25,9.35),(24.6,8)]
  t['w']=.22
vias.extend([dict(n='3V3',x=27.9,y=9.25),dict(n='VBUS_RAW',x=7.05,y=38.55)])
for n,w,l,xy2 in [('VBUS_RAW',.65,1,[(2.4,36.8),(1.65,36.75)]),('VBUS_RAW',.65,1,[(6.3,38.35),(7.05,38.55)]),('VBUS_RAW',.65,0,[(7.05,38.55),(7.6,38),(7.6,37)]),('3V3',.55,0,[(27.9,9.25),(27.15,10),(27.8,10)])]:
 tr.append(dict(n=n,w=w,l=l,xy=xy2))
shapes=layer(0)
for t in tr[:]:
 if t['l']==0 and t['n'] in ('SYS_5V','VBUS_RAW') and t['w']==.30 and len(t['xy'])>2:
  for a,b in zip(t['xy'],t['xy'][1:]):
   line=LineString([a,b]);width=min(.65,min(line.distance(g)*2-.30 for g,n,r in shapes if n!=t['n']))
   width=math.floor(width/.025)*.025
   if width>.45:tr.append(dict(t,xy=[a,b],w=width))
def copper(p):
 if p['r']=='J301' and p['drill']:
  a=p['w']/2;b=p['h']/2-a
  return LineString([(p['x'],p['y']-b),(p['x'],p['y']+b)]).buffer(a,16)
 return rect(p)
# fiducials
def fid(a):
 for t in range(24):
  x,y=polar(37.5,a+t);x=round(x,2);y=round(y,2);pt=Point(x,y)
  if pt.distance(outline.boundary)>2 and all(pt.distance(g)>1.25 for g,n,r in layer(0)) and all(hypot(x-i,y-j)>4 for i,j,d in holes):
   if abs(x)>34 and y<16:continue
   return x,y
 raise AssertionError()
fids=[fid(a) for a in [115,-123,-44]]
def viafig():
 return [(Point(v['x'],v['y']).buffer(.25,16),v['n']) for v in vias]+[(copper(p),p['n']) for p in plate]
def plane(n):
 pl=outline.buffer(-.45)
 for i,(x,y,d) in enumerate(holes):pl=pl.difference(Point(x,y).buffer(d/2+(.4 if i>=4 else 1.5),24))
 pl=pl.difference(union_all([g.buffer(.21) for g,m in viafig() if m!=n]))
 pl=pl.buffer(-.085,join_style=1).buffer(.085,join_style=1).simplify(.002,preserve_topology=True)
 if pl.geom_type=='MultiPolygon':pl=max(pl.geoms,key=lambda p:p.area)
 assert all(pl.intersects(g) for g,m in viafig() if m==n)
 return orient(pl,sign=1.)
planes={'GND':plane('GND'),'3V3':plane('3V3')}
def xy(x,y):
 return 'X%dY%d'%(round((50+x)*1e6),round((50+y)*1e6))
class File:
 def __init__(self,ext):self.ext=ext;self.aps={};self.ops=['%LPD*%'];self.sel=None
 def ap(self,w,style='C',h=None):
  k=style+',%.6f'%w+('X%.6f'%h if h else '')
  if k not in self.aps:self.aps[k]=10+len(self.aps)
  if self.sel!=k:self.ops.append('D%d*'%self.aps[k]);self.sel=k
 def flash(self,x,y,w,style='C',h=None):self.ap(w,style,h);self.ops.append(xy(x,y)+'D03*')
 def path(self,coords,w=None):
  if w:self.ap(w)
  self.ops.extend(xy(x,y)+('D01*' if i else 'D02*') for i,(x,y) in enumerate(coords))
 def area(self,g):
  self.ap(.1);self.ops.append('G36*');self.path(g.coords);self.ops.append('G37*')
 def save(self):
  txt=['G04 ENV02 CORE-A04 '+self.ext+'*','%FSLAX46Y46*%','%MOMM*%']+['%ADD'+str(i)+k+'*%' for k,i in self.aps.items()]+['G01*']+self.ops+['M02*']
  (dst/('CORE-A04.'+self.ext)).write_text('\n'.join(txt)+'\n',encoding='ascii')
def flash(f,p,e):
 x,y,w,h=p['x'],p['y'],p['w']+2*e,p['h']+2*e
 if p['r']=='J201':
  if p['p']=='1':f.flash(x,y,w,'R',h)
  else:f.flash(x,y,w)
 elif p['r'].startswith(('TP','WA')) or p['r']=='MIC61' and p['p']=='3':f.flash(x,y,w)
 elif p['drill']:f.flash(x,y,w,'O',h)
 else:f.flash(x,y,w,'R',h)
for l,ext in enumerate(['GTL','GBL']):
 f=File(ext);m=File('GBS' if l else 'GTS');st=File('GTP')
 if not l:
  for x,y in fids:f.flash(x,y,1);m.flash(x,y,2)
 for p in plate if l else pads:
  flash(f,p,0);flash(m,p,.04)
  if not p['drill'] and not p['r'].startswith(('SJ','TP')) and p['r'] not in ('R203','R204','D61'):
   if p['r']=='MIC61' and p['p']=='3':
    for i in range(4):
     mpts=[(p['x']+r*cos((90*i+j)*pi/180),p['y']+r*sin((90*i+j)*pi/180)) for r,seq in [(0.76,range(6,85,3)),(.5,range(84,5,-3))] for j in seq]
     st.area(Polygon(mpts).exterior)
   else:flash(st,p,-.017)
 for t in tr:
  if l==t['l']:f.path(t['xy'],t['w'])
 for v in vias:f.flash(v['x'],v['y'],.5)
 if not l:
  f.ops.append('%LPC*%');f.flash(*mic,.95);f.ops.append('%LPD*%')
  m.ops.append('%LPC*%');m.flash(*mic,.87);m.ops.append('%LPD*%')
 f.save();m.save()
 if not l:st.save()
for n,ext in [('GND','G1'),('3V3','G2')]:
 f=File(ext);pl=planes[n];f.area(pl.exterior)
 f.ops.append('%LPC*%')
 for hole in pl.interiors:f.area(hole)
 f.ops.append('%LPD*%')
 for p in plate:flash(f,p,0)
 for v in vias:f.flash(v['x'],v['y'],.5)
 f.save()
f=File('GKO');f.path(outline.exterior.coords,.05);f.save()
def drill(holes,name):
 lines=['M48',';FILE_FORMAT=3:4','METRIC'];dct=defaultdict(list)
 for x,y,d,*slot in holes:dct[d].append((x,y,slot[0] if slot else 0))
 for k,d in enumerate(dct,1):lines.append('T%02dC%.4f'%(k,d))
 lines+=['G90','%','G05']
 for k,d in enumerate(dct,1):
  lines.append('T%02d'%k)
  for x,y,slot in dct[d]:
   line='X%.4fY%.4f'%(50+x,50+y-slot/2)
   if slot:lines.extend(['G00'+line,'M15','G01X%.4fY%.4f'%(50+x,50+y+slot/2),'M16','G05'])
   else:lines.append(line)
 lines+=['M30'];(dst/(name+'.drl')).write_text('\n'.join(lines)+'\n',encoding='ascii')
drill(holes,'NPTH')
drill([(v['x'],v['y'],.25) for v in vias]+[(p['x'],p['y'],p['drill'],(.7 if p['p'] in ('1','4') else .4) if p['r']=='J301' else 0) for p in plate],'PTH')
with (out/'pad.csv').open('w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['Ref','Pad','Net','X','Y','Layers'])
 for p in pads:w.writerow([p['r'],p['p'],p['n'],'%.4f'%(50+p['x']),'%.4f'%(50+p['y']),'TB' if p['drill'] else 'T'])
copyfile('../Release/Circuit/PCB-A-BOM.csv',out/'PCB-A-BOM.csv')
with (out/'PCB-A-CPL.csv').open('w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['Designator','Mid X','Mid Y','Layer','Rotation'])
 refs={r['Ref'] for r in csv.DictReader(open('../Release/Circuit/PinMap.csv',encoding='utf-8-sig')) if r['PCB']=='PCB-A' and r['Fit']=='YES'}
 assert len(refs)==82
 for r in sorted(refs):
  x,y,a=pts[r]
  if r=='U201':x=-31.75
  w.writerow([r,'%.4fmm'%(50+x),'%.4fmm'%(50+y),'Top',int(a)])
def pack():
 with zipfile.ZipFile(out/'CORE-A04-Gerber.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
  for name in ['CORE-A04.'+ext for ext in 'G1 G2 GTL GBL GKO GTS GBS GTO GTP'.split()]+['NPTH.drl','PTH.drl']:z.write(dst/name,name)
if __name__=='__main__':pack();print('done',fids,len(tr))

