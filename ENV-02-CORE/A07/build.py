from pathlib import Path
import json,collections
out=Path(__file__).resolve().parent
p=out.parents[1]/'archive'/'ENV-02-CORE'/'A05'/'ENV02-CORE-A05'
def rows(f):
 return [tuple(map(json.loads,l.removesuffix('|').split('||',1))) for l in f.read_text('utf8').splitlines() if l and not l.endswith('|||')]
def active(f):
 vals=rows(f)
 return vals[max(j for j,(a,b) in enumerate(vals) if a['type']=='DOCHEAD'):]
f=p/'pcb/PCB2.epcb2'
s=p/'sch/Schematic2'

def docs(f):
 d={}
 for a,b in rows(f):
  if a['type']=='DOCHEAD': r=d[b['uuid']]=[]
  r.append((a,b))
 return d
D=docs(f); A=active(f); S=active(s/'P1.esch2')
def get(r,k):return [(a,b) for a,b in r if a['type']==k]
def at(r):return {b['parentId']:b['value'] for a,b in get(r,'ATTR') if b['key']=='Designator'}
def fp(r):
 key=next(k for k,v in at(A).items() if v==r)
 return next(b['value'] for a,b in get(A,'ATTR') if b['key']=='Footprint' and b['parentId']==key)

from copy import deepcopy
import csv, math, hashlib, itertools, html, sys, zipfile
from shapely.geometry import Point,box,LineString,Polygon
from shapely.ops import unary_union
import shapely as sh
from pathlib import Path
release=out/'Assembly'
release.mkdir(exist_ok=True)
proj=out/'ENV02-CORE-A07'
(proj/'pcb').mkdir(exist_ok=True,parents=True)
(proj/'sch'/'Core').mkdir(exist_ok=True,parents=True)
m=json.loads((p.parent/'reference/mechanical.json').read_text('utf8'))
outline=Polygon(m['outline']).buffer(0)
elec=json.loads((p.parent/'reference/electrical.json').read_text('utf8'))
G,V,F='GND','3V3','VBUS5'
def fmt(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def uid(t):return hashlib.sha256(('ENV02CORE07R1_'+t).encode()).hexdigest()[:16]
def mil(n):return round(n/0.0254,5)
def mm(n):return round(n*0.0254,4)
def rot(x,y,a):
 for _ in range(a//90):x,y=-y,x
 return x,y
parts={};pads=[];holes=[];tracks=[];vias=[]
spec={
'als':('VEML7700-TR','C504893','SMD-4','VEML7700'),
'imu':('LSM6DS3TR-C','C967633','LGA-14','LSM6DS3TR-C'),
'mic':('MSM261DDB020','C27636198','LGA-5','MSM261DDB020'),
'c3':('ESP32-C3-WROOM-02-N4','C2934560','C3-WROOM-02','BLE + USB'),
'ldo':('AMS1117-3.3','C6186','SOT-223','3.3V'),
'usb':('TYPE-C-31-M-12','C165948','USB-C-16P','USB-C'),
'th':('AHT20','C2757850','3x3-6P','AHT20'),
'jig':('UART-1x6-2.54','','P2.54','Pogo only'),
'r10':('0603WAF1002T5E','C25804','R0603','10k'),
'r22':('0603WAF220JT5E','C23345','R0603','22R'),
'r51':('0603WAF5101T5E','C23186','R0603','5.1k'),
'r47':('0603WAF4701T5E','C23162','R0603','4.7k'),
'100n':('CC0603KRX7R9BB104','C14663','C0603','100nF'),
'1u':('CL10A105KB8NNNC','C15849','C0603','1uF'),
'4u7':('CL10A475KO8NNNC','C19666','C0603','4.7uF'),
'10u':('CL21A106KAYNNNE','C15850','C0805','10uF'),
'tan':('TAJA106K016RNJ','C7171','CASE-A-3216','10uF +')}
def part(r,k,x,y,a,nets,names=None):
 mpn,code,pack,value=spec[k]
 if isinstance(nets,str):nets=nets.split()
 if isinstance(nets,list):nets={str(i+1):v for i,v in enumerate(nets)}
 if isinstance(names,str):names=dict(zip(nets,names.split()))
 names=names or {i:i for i in nets}
 assert names.keys()==nets.keys()
 parts[r]=dict(k=k,x=x,y=y,a=a,mpn=mpn,code=code,pack=pack,value=value,nets=nets,names=names)
def inherit(r,k):
 x,y,a=m['fixed'][r];pin=elec[r]['pins']
 part(r,k,x,y,a,{i:{'VBUS_RAW':F,'V_AHT':V,'SENSOR_SDA':'SDA','SENSOR_SCL':'SCL'}.get(t,t) for i,(n,t) in pin.items()},{i:n for i,(n,t) in pin.items()})
inherit('J301','usb');inherit('U51','th')
part('U201','c3',-34.5,0,90,'3V3 EN PDM_RX CLK_SRC SDA SCL STR8 BOOT GND INT1 RX TX DM DP NC STR2 NC NC GND','3V3 EN IO4 IO5 IO6 IO7 IO8 IO9 GND IO10 RXD TXD IO18 IO19 IO3 IO2 IO1 IO0 EP')
part('J201','jig',-29,15.5,0,'GND 3V3 TX RX BOOT EN','GND REF TX RX BOOT EN')
part('U301','ldo',10.3,30,180,'GND 3V3 VBUS5','GND OUT IN')
part('R301','r51',-2.503,35,180,'CC2 GND')
part('R302','r51',2.003,35,0,'CC1 GND')
part('C301','4u7',7,35.5,180,'VBUS5 GND')
for i in range(3):part('C30'+str(i+2),'tan',15.9,26.6+2.6*i,0,'3V3 GND','+ -')
part('R317','r22',-31.4,11.05,90,'DP USB_DP')
part('R318','r22',-29.9,11.05,90,'DM USB_DM')
part('C201','10u',-34.9,-13.35,0,'3V3 GND')
part('C202','100n',-37.4,-11,270,'3V3 GND')
part('R201','r10',-35.9,-10.9,270,'EN 3V3')
part('C203','1u',-34.4,-10.9,270,'EN GND')
part('R202','r10',-28.4,-11,270,'STR8 3V3')
part('R203','r10',-26.9,-11,270,'BOOT 3V3')
part('R204','r10',-34.4,11.1,90,'STR2 3V3')
part('R51','r47',16,-9.247,90,'SCL 3V3')
part('R52','r47',16,-13.753,270,'SDA 3V3')
part('C51','10u',36.0,0,0,'3V3 GND')
inherit('U52','als')
inherit('U53','imu')
parts['U53']['nets']['4']='INT1'
# MSM261DDB020 DS-042 p9. Body origin is 0.710 mm above acoustic center.
mx,my,_=m['npth'][6]
part('MIC61','mic',mx,my+.710,0,'MIC_DATA GND GND MIC_CLK 3V3','DATA LR GND CLK VDD')
part('C52','100n',0,-40.85,0,'3V3 GND')
part('C53','100n',3.1,0,90,'3V3 GND')
part('C54','100n',.2,-3,0,'3V3 GND')
part('C61','100n',17.94,-31.6,0,'3V3 GND')
part('R63','r22',-32.32,-11,270,'CLK_SRC MIC_CLK')
part('R64','r22',13.65,-33.09,0,'PDM_RX MIC_DATA')
# Dedicated mic footprint: DS-042 contacts and four ground sectors.
miclib=deepcopy(D[fp('MIC61')])
miclib[0][1]['uuid']=uid('mic61R1')
miclib[1][1].update(title='MSM261DDB020_A07R1',source='',description='Bottom port 0.71 below center')
miclib=[(a,b) for a,b in miclib if a['type'] not in ['FILL','POLY','ATTR','ELE_PLACEHOLDER']]
for a,b in get(miclib,'PAD'):
 n=b['num']
 if n!='3':
  b.update(centerX=mil(.8375 if n in '45' else -.8375),centerY=mil(1.364 if n in '15' else .542))
 else:
  dy=32.06-mil(.71)
  b['centerY']+=dy
  pp=b['defaultPad']['path']
  for ii in [1,*range(4,len(pp),2)]:pp[ii]+=dy
# Electrical source of truth. Pad positions below are local, unrotated, y up.
def geom(r):
 t=parts[r];k=t['k']; l=[]
 def add(n,x,y,w,h,shape='RECT',drill=0,slot=0):
  l.append((str(n),x,y,w,h,shape,drill,slot))
 if k=='c3':
  for i in range(9):
   for j,x in [(1+i,-8.75),(18-i,8.75)]:add(j,x,round(2.9-1.5*i,3),1.5,.9)
  for x in [-.14,.91,2.06]:
   for y in [.8,-.3,-1.4]:add(19,x,y-3,.7,.7)
 elif k=='ldo':
  for n,x in enumerate([-2.3,0,2.3]):add(n+1,x,-3.15,1.3,2.0)
  add(2,0,3.15,3.8,2.0)
 elif k=='tan':
  add(1,-1.25,0,1.4,1.8);add(2,1.25,0,1.4,1.8)
 else:
  ref={'als':'U52','imu':'U53','mic':'MIC61','usb':'J301','jig':'J201','th':'U51','C0603':'C202','R0603':'R201','C0805':'C51'}.get(k) or {'C0603':'C202','R0603':'R201','C0805':'C51'}[t['pack']]
  for a,b in get(miclib if k=='mic' else D[fp(ref)],'PAD'):
   pp=b['defaultPad'];hh=b['hole'] or dict(height=0,holeType='');n=b['num']
   w,h=(.6,1.30) if pp['padType']=='POLYGON' else (mm(pp['width']),mm(pp['height']))
   add(n,mm(b['centerX']),mm(b['centerY']),w,h,'RECT' if pp['padType']=='POLYGON' else pp['padType'],mm(hh['height']),mm(hh['width']) if hh['holeType']=='SLOT' else 0)
 return l
for r,t in parts.items():
 t['pads']=geom(r)
 assert {z[0] for z in t['pads']}==set(t['nets']),r
 for i,(n,x,y,w,h,shape,d,sl) in enumerate(t['pads']):
  dx,dy=rot(x,y,t['a']);x=round(t['x']+dx,5);y=round(t['y']+dy,5)
  if t['a']%180:w,h=h,w
  net=t['nets'][n];net=net if net!='NC' else 'NC_'+r+'_'+n
  g=box(x-w/2,y-h/2,x+w/2,y+h/2)
  if shape=='ELLIPSE':g=Point(x,y).buffer(w/2)
  if shape=='OVAL':g=LineString([(x,y-(h-w)/2),(x,y+(h-w)/2)]).buffer(w/2)
  if r=='MIC61' and n=='3':
   path0=get(miclib,'PAD')[i][1]['defaultPad']['path']
   pp=[q*.0254 for q in path0 if type(q)!=str]
   g=Polygon([(t['x']+xx,t['y']+yy)for xx,yy in zip(pp[::2],pp[1::2])])
   w,h=round(g.bounds[2]-g.bounds[0],5),round(g.bounds[3]-g.bounds[1],5)
  pads.append(dict(ref=r,pin=n,xy=(x,y),net=net,g=g,drill=d,slot=sl,w=w,h=h,shape=shape))
  if d:holes.append((x,y,d,sl,net))
def P(r,p=1):return next(o['xy'] for o in pads if o['ref']==r and o['pin']==str(p))
def trace(net,*pts,w=.21,l=1):
 for a,b in zip(pts,pts[1:]):
  if math.dist(a,b)>.0001:tracks.append((net,l,w,a,b))
def via(n,xy,diam=.6):vias.append((n,*xy,diam));return xy
def stub(r,i,x,y,w=.32):
 n=parts[r]['nets'][str(i)];trace(n,P(r,i),via(n,(x,y)),w=w)
# USB-C receptacle. Keep D+ and D- on layer 1 and over GND.
def J(p):return P('J301',p)
trace(F,J('B4A9'),(-2.4,38.56),(-2.10,38.86),(-2.03,39.94),(-1.57,40.4),(1.57,40.4),(2.03,39.94),(2.10,38.86),(2.4,38.56),J('A4B9'),w=.34)
trace(F,J('A4B9'),(2.4,36.67),(3.12,35.95),(5.1,35.95),(5.75,36.6),(7.4,36.6),(8,36),(8,33.15),w=.48)
trace(F,P('C301'),(8,35.5),w=.45)
stub('C301',2,6.3,34.45)
for n,x in [('B1A12',-3.2),('A1B12',3.2)]:stub('J301',n,x,36.91,.32)
for p1,r in [('B5','R301'),('A5','R302')]:trace(parts[r]['nets']['1'],J(p1),P(r))
stub('R301',2,-4.25,35);stub('R302',2,3.75,35)
trace('USB_DP',J('A6'),(.25,36.96),(.05,36.76),(-.55,36.76),(-.75,36.96),J('B6'),w=.17)
trace('USB_DM',J('A7'),(-.25,38.81),(-.05,39.01),(.55,39.01),(.75,38.81),J('B7'),w=.17)
trace('USB_DP',(-.75,36.96),(-.75,36.22),(-.2,35.67),(-.2,26.8),(-14,13),(-30.6,13),(-31.4,12.2),P('R317',2),w=.19)
trace('USB_DM',J('B7'),(.75,36.22),(.2,35.67),(.2,26.635),(-13.835,12.6),(-29.5,12.6),(-29.9,12.2),P('R318',2),w=.19)
trace('DP',P('R317'),P('U201',14));trace('DM',P('R318'),P('U201',13))
# LDO, thermal vias outside the paste aperture.
stub('U301',1,13.95,33.15,.6)
trace(V,P('U301',2),(10.3,26.85),w=1.05)
for y in (28.5,29.45,30.4,31.35):
 via(V,(10.3,y))
for x in (8.85,11.75):
 trace(V,(x,26.85),via(V,(x,25.15)),w=.55)
trace(V,(10.3,26.85),(14.65,26.85),w=.7)
trace(V,(14.65,26.6),(14.65,31.8),w=.75)
for j in range(3):stub('C30'+str(2+j),2,18.55,round(26.6+j*2.6,2),.45)
# Radio, boot and UART.
trace(V,P('U201',1),P('C202'),w=.48)
stub('U201',1,-37.4,-7.38,.39)
trace(G,P('C202',2),via(G,(-37.4,-12.65)))
trace('EN',P('U201',2),P('R201'),P('C203'))
trace(V,P('R201',2),P('C201'));stub('C201',1,-35.9,-14.55)
trace(G,P('C203',2),(-34.4,-12.85),P('C201',2));stub('C201',2,-32.85,-13.35)
for i,j,n in [(7,'R202','STR8'),(8,'R203','BOOT'),(16,'R204','STR2')]:
 trace(n,P('U201',i),P(j));x,y=P(j,2);stub(j,2,x,round(y+(.96 if y>0 else -.96),4))
stub('U201',9,-24.25,-8.75,.42)
for y in (-.14,.91,2.06):trace(G,(-32.3,y),(-30.1,y),w=.45)
trace(G,(-31.2,-1.25),(-31.2,3.2),w=.48);via(G,(-31.2,-1.25));via(G,(-31.2,3.2))
trace('TX',P('U201',12),via('TX',(-28.4,10.25)))
trace('TX',(-28.4,10.25),(-28.4,11.02),P('J201',3),l=2)
trace('RX',P('U201',11),via('RX',(-26.9,10.25)))
trace('RX',(-26.9,10.25),(-26.63,10.25),P('J201',4),l=2)
trace('BOOT',P('U201',8),via('BOOT',(-26.9,-7.45)))
trace('BOOT',(-26.9,-7.45),(-18.84,.61),P('J201',5),l=2)
trace('EN',P('U201',2),via('EN',(-35.9,-7.4)))
trace('EN',(-35.9,-7.4),(-34.75,-8.55),(-26.2,-8.55),(-24.8,-7.15),(-22.2,-7.15),(-16.3,-1.25),P('J201',6),l=2)
# I2C and thermally separated probe.
trace('SDA',P('U201',5),(-31.4,-12),(-28.9,-14.5),(14,-14.5),(16,-12.5),(18,-12.5),(32.3,1.8),(37.7,1.8),P('U51',4))
trace('SCL',P('U201',6),(-29.9,-12.1),(-28.3,-13.7),(13.2,-13.7),(16,-10.9),(18.8,-10.9),(32.2,2.5),(39.45,2.5),(40.5,1.45),P('U51',3))
trace('SDA',(16,-12.5),P('R52'))
trace('SCL',(16,-10.9),P('R51'))
stub('R51',2,16,-7.5);stub('R52',2,16,-15.5)
trace(G,P('U51',5),P('C51',2));stub('C51',2,37,-1.35)
stub('U51',2,39.5,0,.24);stub('C51',1,35,-1.35,.25)

# Optical port: SCL crosses SDA on layer 4, returning above the light window.
trace('SCL',via('SCL',(-3,-13.7)),via('SCL',(-3,-15.65)),l=2)
trace('SCL',(-3,-15.65),(-3,-40.45),(-1.905,-41.545),P('U52',1))
trace('SDA',(3.2,-14.5),(3.2,-40.25),(1.905,-41.545),P('U52',4))
for j,i,u in [(2,1,-.7),(3,2,.7)]:
 trace(V if i==1 else G,P('U52',j),P('C52',i))
 stub('C52',i,u,-39.7)
# Inertial sensor at the mechanical origin. No vias under package.
trace('SDA',via('SDA',(-6.8,-14.5)),(-6.8,-1.2),via('SDA',(-3,2.6)),l=2)
trace('SDA',(-3,2.6),(-1.15,2.6),(-.5,1.95),P('U53',14),w=.17)
trace('SCL',(6,-13.7),(6,1.7),(4.5,3.2),(.4,3.2),(0,2.8),P('U53',13),w=.17)
trace(V,P('U53',12),(.5,1.83),via(V,(1.15,2.48)),w=.17)
trace(G,P('U53',1),(-2,.7501),(-2,-.2499),P('U53',3),w=.2)
stub('U53',2,-2.8,.25,.2)
trace(V,P('U53',5),P('C54',1),w=.19)
stub('C54',1,-1.6,-3)
trace(G,P('U53',6),(0,-1.85),(.5,-1.85),P('U53',7),w=.18)
trace(G,(.5,-1.85),(.9,-2.25),P('C54',2),w=.18)
stub('C54',2,2,-3)
trace(V,P('U53',8),P('C53',1),w=.2)
stub('C53',1,4.3,-.7)
stub('C53',2,4.3,.7)
trace('INT1',P('U201',10),(-21.15,8.75),(-11.65,-.75),P('U53',4),w=.17)
# PDM CLK near the source, DATA near the microphone. Receiver IO4, clock IO5.
trace('CLK_SRC',P('U201',4),(-32.9,-9.62),P('R63'),w=.17)
trace('PDM_RX',P('U201',3),(-34.4,-8.9),(-33.55,-9.75),via('PDM_RX',(-33.55,-10.82)),w=.16)
trace('PDM_RX',(-33.55,-10.82),(-33.55,-13.95),(-28.7,-18.8),(-1.6,-18.8),(10,-30.4),via('PDM_RX',(11.45,-30.4)),l=2)
trace('PDM_RX',(11.45,-30.4),(11.45,-31.64),P('R64',1))
trace('MIC_DATA',P('R64',2),P('MIC61',1))
trace('MIC_CLK',P('R63',2),(-32.32,-12.45),(-27.97,-16.8),via('MIC_CLK',(-10,-16.8)))
trace('MIC_CLK',(-10,-16.8),(6.6,-16.8),(19.95,-30.15),via('MIC_CLK',(19.95,-33.91)),l=2)
trace('MIC_CLK',(19.95,-33.91),P('MIC61',4))
trace(V,P('MIC61',5),P('C61',1));stub('C61',1,17.24,-30.5)
stub('C61',2,18.64,-30.5)
stub('MIC61',2,14.52,-34.13,.18)
# Tie all four ground ring sectors without crossing the acoustic opening.
mx,my,_=m['npth'][6]
for sign in (-1,1):
 x=mx+sign*.64
 trace(G,(x,my+.33),(x,my-.33),w=.17)
trace(G,(mx-.33,my-.64),(mx+.33,my-.64),w=.17)
trace(G,(mx-.64,my-.33),(mx-1.35,my-.33),via(G,(mx-1.62,my-.06)),w=.2)
# Bare copper connectivity and DFM audit (same units as project, in mm).
features=[]
for o in pads:
 features.append((o['net'],{1,2} if o['drill'] else {1},o['g'],o['ref']+'.'+o['pin']+str(o['xy'])))
for n,l,w,a,b in tracks:features.append((n,{l},LineString([a,b]).buffer(w/2),str(a)+'>'+str(b)))
for n,x,y,d in vias:features.append((n,{1,2},Point(x,y).buffer(d/2),'via'+str((x,y))))
errors=[];clearance=1;edgeClear=10
def fail(*m):errors.append(' '.join(map(str,m)))
for a,(n,l,g,q) in enumerate(features):
 if not outline.buffer(-.25).covers(g):fail('edge',q,n,round(outline.exterior.distance(g),3))
 edgeClear=min(edgeClear,outline.exterior.distance(g))
 for x,y,d in m['npth']:
  if g.distance(Point(x,y))<d/2+.18:fail('hole',q,x,y)
 for n2,l2,g2,q2 in features[:a]:
  if not(l&l2) or n==n2:continue
  gap=g.distance(g2);clearance=min(clearance,gap)
  if gap<.1499:fail('gap',n,q,n2,q2,round(gap,3))
for a,b in itertools.combinations(pads,2):
 if a['g'].distance(b['g'])<.149:fail('pad gap',a['ref'],a['pin'],b['ref'],b['pin'])
for n,x,y,d in vias:
 for o in pads:
  if o['g'].distance(Point(x,y))<.25:fail('via to opening',n,x,y,o['ref'],o['pin'])
for n in set(a[0] for a in features):
 groups=[]
 for nn,l,g,q in features:
  if nn!=n:continue
  tag={q}
  if l=={1,2} and n in [G,V]:tag.add('plane')
  for k in groups.copy():
   if k[0]&tag or any(ll&l and gg.distance(g)<1e-5 for ll,gg in k[1]):
    tag.update(k[0]);groups.remove(k)
  groups.append((tag,[(ll,gg) for nn,ll,gg,qq in features if nn==n and qq in tag]))
 if len(groups)!=1:fail('open',n,[list(k[0])[:2] for k in groups])
print('checks',len(errors),'pads',len(pads),'vias',len(vias),'segments',len(tracks),'edge',edgeClear,'gap',clearance)
for e in errors[:24]:print(e)

# Model both signal-independent internal planes and check antipads at each hole.
planes={}
keep=outline.buffer(-.38,join_style='round')
for n in [G,V]:
 cuts=[Point(x,y).buffer(d/2+.31) for x,y,d in m['npth']]
 cuts += [g.buffer(.22) for nn,l,g,q in features if l=={1,2} and nn!=n]
 plane=keep.difference(unary_union(cuts))
 if plane.geom_type!='Polygon':fail('split plane',n)
 for nn,l,g,q in features:
  if l=={1,2} and nn==n and not plane.covers(g.centroid):fail('isolated',n,q)
 planes[n]=plane
for n,x,y,d in vias:
 for m1,x1,y1,d1 in vias:
  if (x,y)!=(x1,y1) and math.dist((x,y),(x1,y1))<.62:fail('drill gap',n,x,y)
assert not errors,errors
def textfile(file,txt):file.write_text(txt,encoding='utf8')
def savecsv(name,rr,sep=','):
 with (release/name).open('w',encoding='utf8',newline='') as ff:csv.writer(ff,delimiter=sep).writerows(rr)
groups=collections.defaultdict(list)
for r,t in parts.items():
 if t['code']:groups[t['k']].append(r)
savecsv('A07-BOM.csv',[['Comment','Designator','Footprint','嘉立创元件编号']]+[[spec[k][0],','.join(v),spec[k][2],spec[k][1]] for k,v in groups.items()])
savecsv('A07-CPL.csv',[['Designator','Mid X','Mid Y','Layer','Rotation']]+[[r,round(t['x'],4),round(t['y'],4),'T',t['a']] for r,t in parts.items() if t['code']])
savecsv('Pins.csv',[['Reference','Pin','Name','Net','Pad X','Pad Y','mm width','mm height']]+[[o['ref'],o['pin'],parts[o['ref']]['names'][o['pin']],o['net'],*o['xy'],o['w'],o['h']] for o in pads])
# Current project format from the local 4.1 library. New identifiers for all edited resources.
import time
now=int(time.time()*1000)
def item(typ,ident,b):
 a={'type':typ,'ticket':1}
 if ident is not None:a['id']=ident
 return (a,b)
def first(typ,id,b):return [item('DOCHEAD',None,dict(docType=typ,client=uid('local'),uuid=id,updateTime=now,version=str(now),editVersion='4.1.128',user={})),item('META','META',b)]
def tmpl(src,k,i=0,**kw):return dict(deepcopy(get(src,k)[i][1]),**kw)
def writeeda(path,series):
 lines=[]
 for doc in series:
  for i,(a,b) in enumerate(doc):
   lines.append(fmt(dict(a,ticket=i+1))+'||'+fmt(b))
 textfile(path,'|\n'.join(lines))
def polygonpath(pts):
 pts=list(pts)
 return [*map(mil,pts[0]),'L',*[mil(z) for q in pts[1:] for z in q]]
def libfp(r,t):
 key=t['k'];pack=t['pack']
 orig={'als':'U52','imu':'U53','mic':'MIC61','usb':'J301','th':'U51','jig':'J201','R0603':'R201','C0603':'C202','C0805':'C51'}.get(key) or {'R0603':'R201','C0603':'C202','C0805':'C51'}.get(pack)
 src=D[fp(orig or 'R201')]
 if key=='mic':return deepcopy(miclib)
 if key=='usb':
  new=deepcopy(src)
  new[0][1]['uuid']=uid('usbR1')
  new[1][1].update(title='USB_C_31_M_12_R1',source='')
  return [(a,b)for a,b in new if not(a['type']=='FILL' and b['layerId']==12)]
 if orig:return deepcopy(src)
 doc=first('FOOTPRINT',uid('fp'+key),dict(title='ENV07R1_'+pack,description=t['mpn'],tags=[],source=''))
 doc+=deepcopy([(a,b) for a,b in src if a['type'] in ['LAYER','CANVAS','LAYER_PHYS','ACTIVE_LAYER','PRIMITIVE']])
 for z,(num,x,y,w,h,shape,dr,slot) in enumerate(t['pads']):
  doc.append(item('PAD','p'+str(z+1),tmpl(src,'PAD',num=num,centerX=mil(x),centerY=mil(y),defaultPad=dict(padType='RECT',width=mil(w),height=mil(h),radius=0),padOffsetX=0,padOffsetY=0,relativeAngle=0,topPasteExpansion=0,topSolderExpansion=mil(.045),zIndex=z+1)))
 def silk(u,v):
  doc.append(item('LINE','q'+str(len(doc)),tmpl(A,'LINE',netName='',layerId=3,width=mil(.15),startX=mil(u[0]),startY=mil(u[1]),endX=mil(v[0]),endY=mil(v[1]))))
 if key=='c3':
  original=silk
  def silk(a,b): original((a[0],a[1]-3),(b[0],b[1]-3))
  silk((-7.6,-7),(7.6,-7));silk((-7.6,6.92),(7.6,6.92));silk((-7.6,6.92),(-7.6,5.55));silk((-7.6,5.55),(-7.05,6.1))
 if key=='tan':
  silk((-2.26,-.8),(-2.26,.8));silk((-1.95,1.12),(1.8,1.12));silk((-1.95,-1.12),(1.8,-1.12))
 if key=='ldo':
  silk((-3.5,-1.86),(-3.5,1.86));silk((3.5,-1.86),(3.5,1.86));silk((-3.5,-1.86),(-2.9,-1.86))
 return doc
# Named pin symbols. Floating NC pins have neither wires nor hidden power connections.
sym0=next(x for x in D.values() if x[0][1]['docType']=='SYMBOL' and '0603' in str(x[1][1]['title']))
def sym(r,t):
 k=t['k']; name='A07_'+k; pId=name+'.1'
 pins=list(t['nets']); a=(len(pins)+1)//2; h=a*10; w=45 if len(pins)>2 else 10
 pts={}
 for j,pin in enumerate(pins):
  sign=-1 if j<a else 1
  pts[pin]=[sign*(w+15),h-10-(j%a)*20,sign]
 doc=first('SYMBOL',uid('sym'+k),dict(title=name,description=t['mpn'],tags=[],docType=2,source=''))
 doc+=[item('CANVAS','CANVAS',dict(originX=0,originY=0,yAxisDirection='up')),item('PART',pId,dict(BBOX=[-w,-h,w,h],title=pId))]
 for key,val in [('Symbol',name),('Designator',r[0]+'?'),('Name',t['value'])]:
  doc.append(item('ATTR','e'+str(len(doc)),tmpl(sym0,'ATTR',partId=pId,key=key,value=val,zIndex=len(doc))))
 doc.append(item('RECT','box',tmpl(sym0,'RECT',partId=pId,dotX1=-w,dotX2=w,dotY1=-h if a>1 else -4,dotY2=h if a>1 else 4,zIndex=len(doc))))
 for i,(n,(xx,yy,sg)) in enumerate(pts.items()):
  pid='p'+str(i+1)
  doc.append(item('PIN',pid,tmpl(sym0,'PIN',partId=pId,x=xx,y=yy,rotation=180 if sg==1 else 0,length=15,zIndex=len(doc))))
  for key,val,dx,dy,aa in [('Pin Number',n,w+7,2,'CENTER_BOTTOM'),('Pin Name',t['names'][n],w-4,0,'LEFT_MIDDLE' if sg==-1 else 'RIGHT_MIDDLE')]:
   doc.append(item('ATTR','e'+str(len(doc)),tmpl(sym0,'ATTR',partId=pId,parentId=pid,key=key,value=val,valueVisible=a>1,x=sg*dx,y=yy+dy,align=aa,fontSize=7,zIndex=len(doc))))
 return doc,pts,h
lib={};pinsym={};FPlib={};devA={}
for r,t in parts.items():
 k=t['k']
 if k in FPlib:continue
 footprint=libfp(r,t);fid=footprint[0][1]['uuid'];FPlib[k]=footprint
 symbol,pts,hh=sym(r,t);pinsym[k]=(pts,hh)
 ats={'Symbol':uid('sym'+k),'Footprint':fid,'Designator':r[0]+'?','Name':t['value'],'Value':t['value'],'Manufacturer Part':t['mpn'],'Supplier':'LCSC' if t['code'] else '','Supplier Part':t['code'],'Add into BOM':'yes' if t['code'] else 'no','Convert to PCB':'yes'}
 devA[k]=ats
 dev=first('DEVICE',uid('dev'+k),dict(title='A07_'+k,tags=[],source='',images=[],attributes=ats))
 for doc in (footprint,symbol,dev):lib[doc[0][1]['uuid']]=doc
boardid=uid('A07');pcbid=uid('main');schid=uid('Core');pgid=uid('P1')
pcb=first('PCB',pcbid,dict(title='Main',parent='',source='',board=boardid,zIndex=None))
for a,b in A:
 if a['type'] in ('PRIMITIVE','LAYER','LAYER_PHYS','CANVAS','ACTIVE_LAYER','PREFERENCE','RULE','RULE_TEMPLATE','SILK_OPTS','PANELIZE','D3_ATTRIBUTE'):
  pcb.append(deepcopy((a,b)))
 if a['type']=='POLY':pcb.append(item('POLY',uid('outline'),b))
for i,(a,b) in enumerate(get(A,'PAD')):pcb.append(item('PAD',uid('mount'+str(i)),b))
# Explicit board NPTH for the two connector locators and the acoustic port.
for i,(x,y,d) in enumerate(m['npth'][4:]):
 h=tmpl(A,'PAD',centerX=mil(x),centerY=mil(y),plated=False)
 for k in ['hole','defaultPad']:h[k].update(width=mil(d),height=mil(d))
 pcb.append(item('PAD',uid('npth'+str(i)),h))
for n in sorted({o['net'] for o in pads}|{''}):pcb.append(item('NET',fmt(['NET',n]),tmpl(A,'NET')))
def addpcb(ty,b):pcb.append(item(ty,uid('pcb'+str(len(pcb))),b))
sch=first('SCH',schid,dict(title='Core',board=boardid,source='',zIndex=None))
sheet=first('SCH_PAGE',pgid,dict(title='P1',schematic=schid,zIndex=1,source=''))
pos={'U52':(1195,195),'C52':(1195,80),'U53':(1535,690),'C53':(1535,540),'C54':(1535,475),'MIC61':(1535,335),'C61':(1535,240),'R63':(1535,165),'R64':(1535,90),'J301':(175,665),'U301':(515,715),'U201':(855,655),'U51':(1195,700),'J201':(1195,550)}
for x,rs in [(175,'R301 R302 R317 R318'),(515,'C301 C302 C303 C304'),(855,'R201 R202 R203 R204 C201 C202 C203'),(1195,'R51 R52 C51')]:
 for i,r in enumerate(rs.split()):pos[r]=(x,430-i*65)
for r,t in parts.items():
 k=t['k'];fid=devA[k]['Footprint'];did=uid('dev'+k);cid=uid('pcb'+r);sc=uid('sch'+r);unique='CORE07'+r
 ats={'Unique ID':unique,'Reuse Block':'','Group ID':'','Channel ID':'$1I'+str(list(parts).index(r)+1),'DeviceName':fmt(dict(name='A07_'+k,source='',uuid=did))}
 comp=tmpl(A,'COMPONENT',x=mil(t['x']),y=mil(t['y']),angle=t['a'],attrs=ats,pinSwapInfo={})
 pcb.append(item('COMPONENT',cid,comp))
 for a,b in get(FPlib[k],'PAD'):
  n=b['num'];net=t['nets'][n];net=net if net!='NC' else 'NC_'+r+'_'+n
  comp['pinSwapInfo'][cid+a['id']]={'pinClass':'','differentialPairClass':''}
  pcb.append(item('PAD_NET',fmt(['PAD_NET',cid,n,a['id']]),tmpl(A,'PAD_NET',padNet=net)))
 for i,(key,val) in enumerate([('Footprint',fid),('Designator',r),('Device',did)]):
  pcb.append(item('ATTR',cid+'a'+str(i),tmpl(A,'ATTR',i,parentId=cid,key=key,value=val,x=mil(t['x']) if i==1 else None,y=mil(t['y']) if i==1 else None)))
 x,y=pos[r];pts,h=pinsym[k]
 sheet.append(item('COMPONENT',sc,tmpl(S,'COMPONENT',1,partId='A07_'+k+'.1',x=x,y=y,zIndex=len(sheet))))
 for key,val in dict(devA[k],Device=did,Designator=r,**{'Unique ID':unique}).items():
  vis=key in ['Designator','Name']
  sheet.append(item('ATTR',uid(sc+key),tmpl(S,'ATTR',key=key,value=val,parentId=sc,valueVisible=vis,keyVisible=False,fontSize=9 if vis else None,x=x if vis else None,y=(y+h+12 if key=='Designator' else y-h-12) if vis else None,rotation=0,align='CENTER_MIDDLE',zIndex=len(sheet))))
 for pin,(dx,dy,sg) in pts.items():
  n=t['nets'][pin]
  if n=='NC':continue
  wire=uid(sc+'w'+pin);a=x+dx;b=y+dy;e=a+sg*75
  sheet.append(item('WIRE',wire,dict(zIndex=len(sheet))))
  sheet.append(item('LINE',uid(wire+'l'),tmpl(S,'LINE',startX=a,startY=b,endX=e,endY=b,lineGroup=wire)))
  sheet.append(item('ATTR',uid(wire+'a'),tmpl(S,'ATTR',key='NET',value=n,parentId=wire,valueVisible=True,keyVisible=False,fontSize=8,x=(a+e)/2,y=b+1,align='CENTER_BOTTOM',zIndex=None)))
for n,l,w,(x,y),(xx,yy) in tracks:addpcb('LINE',tmpl(A,'LINE',netName=n,layerId=l,width=mil(w),startX=mil(x),startY=mil(y),endX=mil(xx),endY=mil(yy)))
for n,x,y,d in vias:addpcb('VIA',tmpl(A,'VIA',netName=n,centerX=mil(x),centerY=mil(y),viaDiameter=mil(d),holeDiameter=mil(.3)))
for i,n in enumerate([G,V]):
 ident=uid('plane'+n)
 pcb.append(item('POUR',ident,tmpl(A,'POUR',i,path=[polygonpath(keep.exterior.coords)])))
 paths=[polygonpath(ring.coords)for ring in [planes[n].exterior,*planes[n].interiors]]
 pcb.append(item('POURED',fmt(['POURED',ident]),dict(pourFill=[dict(strokeWidth=0,fill=True,path=paths,id=uid('filled'+n))])))
for x,y,sz,txt in [(-30,17.25,.78,'1  J201   UART0'),(-30,18.75,.68,'G  3V3  TX  RX  IO9  EN'),(5,16,1.55,'ENV-02   /   A07 R1'),(5,13,.87,'BLE    TH    ALS    IMU    PDM'),(-2.5,4,.7,'U53'),(-2,-38,.65,'U52'),(11,-31,.65,'MIC61'),(-26,10.75,.65,'U201'),(11.6,24.1,.85,'+'),(12.9,29,.6,'+'),(14.7,33.4,.65,'C302-4'),(7,23,.8,'3V3'),(35.4,-2.5,.6,'AHT20'),(31.5,-.5,.7,'C51'),(-5,31,.72,'USB 5V')]:
 if txt:addpcb('STRING',tmpl(A,'STRING',x=mil(x),y=mil(y),text=txt,fontSize=mil(sz),strokeWidth=mil(.13)))
for x,y in [(15.65,-32.44),(-37.97,-9.84),(41.24,-1.63),(13.8,34.4)]:
 addpcb('LINE',tmpl(A,'LINE',layerId=3,netName='',startX=mil(x),startY=mil(y),endX=mil(x+.14),endY=mil(y),width=mil(.29)))
base=json.loads((p/'ENV02-CORE-A05.eprj3').read_text('utf8'))
def entry(id,**kw):return {id:dict(uuid=id,version=str(now),updateTime=now,source='',**kw)}
base.update(name='ENV02-CORE-A07',content='A07 R1 Multisensor BLE, 4L, 1.6mm, review build',default_sheet='',created_at=time.strftime('%Y-%m-%d %H:%M:%S'),updated_at=time.strftime('%Y-%m-%d %H:%M:%S'))
base['config']['defaultSheet']=''
base['profile'].update(boards={boardid:dict(uuid=boardid,title='A07',zIndex=1)},pcbs=entry(pcbid,title='Main',board=boardid,parent_uuid=''),schematics=entry(schid,name='Core',board=boardid),sheets=entry(pgid,title='P1',schematic_uuid=schid,zIndex=1),panels={})
textfile(proj/'ENV02-CORE-A07.eprj3',json.dumps(base,indent=2,ensure_ascii=False))
writeeda(proj/'pcb/Main.epcb2',[*lib.values(),pcb])
writeeda(proj/'sch/Core/Core.ecfg',[sch])
writeeda(proj/'sch/Core/P1.esch2',[*lib.values(),sheet])
print('Wrote',len(groups),'SKUs',sum(map(len,groups.values())),'placements')
