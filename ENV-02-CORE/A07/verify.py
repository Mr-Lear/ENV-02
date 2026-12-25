"""A07 -- read the serialized EDA records back. No CAD or client automation."""
import csv,json,math,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
root=D/'ENV02-CORE-A07'
def get(path):
 docs={}
 for line in path.read_text('utf8').splitlines():
  a,b=map(json.loads,line.removesuffix('|').split('||',1));k=a['type']
  if k=='DOCHEAD':
   assert b['uuid'] not in docs
   data=docs[b['uuid']]={}
  ix=a.get('id',''); sub=data.setdefault(k,{})
  assert ix not in sub,(ix,k);sub[ix]=b
 return docs,data
def attrs(d):return {i:{a['key']:a['value'] for a in d['ATTR'].values() if a['parentId']==i} for i in d['COMPONENT']}
pcb,B=get(root/'pcb/Main.epcb2');sch,S=get(root/'sch/Core/P1.esch2')
bp,ss=map(attrs,(B,S))
assert set(v['Designator']for v in bp.values())==set(v['Designator']for v in ss.values())
assert len(ss)==len(bp)==32
assert sorted(x['layerId']for x in B['LAYER'].values() if x['layerType']=='SIGNAL' and x['use'])==[15,16]
def rc(f):return list(csv.DictReader((D/'Assembly'/f).open('r',encoding='utf-8-sig')))
cpl={x['Designator']:x for x in rc('A07-CPL.csv')}
bom={};codes=set()
for row in rc('A07-BOM.csv'):
 code=row['嘉立创元件编号'];codes.add(code)
 for r in row['Designator'].split(','):
  assert r not in bom
  bom[r]=code
assert set(bom)==set(cpl)==set(z['Designator']for z in ss.values())-{'J201'}
assert len(cpl)==31 and len(codes)==16
netS={};netP={};pos={}
labels={a['parentId']:a['value'] for a in S['ATTR'].values() if a['key']=='NET'}
stubs={(v['startX'],v['startY']):labels[v['lineGroup']] for v in S['LINE'].values()}
assert len(stubs)==len(labels)==len(S['WIRE'])
for i,ref in ss.items():
 r=ref['Designator'];sym=sch[ref['Symbol']];c=S['COMPONENT'][i]
 assert c['partId'] in sym['PART']
 if r!='J201':assert ref['Supplier Part']==bom[r]
 for ident,pt in sym['PIN'].items():
  n=next(v['value']for v in sym['ATTR'].values() if v['key']=='Pin Number' and v['parentId']==ident)
  netS[r,n]=stubs.pop((pt['x']+c['x'],pt['y']+c['y']),'NC_'+r+'_'+n)
assert not stubs
for i,ref in bp.items():
 r=ref['Designator'];c=B['COMPONENT'][i];fp=pcb[ref['Footprint']];dev=pcb[ref['Device']]['META']['META']['attributes']
 assert c['attrs']['Unique ID']==next(a['Unique ID'] for a in ss.values() if a['Designator']==r)
 assert dev['Footprint']==ref['Footprint'] and dev['Supplier Part']==bom.get(r,'')
 x,y=c['x']*.0254,c['y']*.0254
 if r in cpl:
  row=cpl[r];assert row['Layer']=='T' and c['layerId']==1 and abs(x-float(row['Mid X']))<.001 and abs(y-float(row['Mid Y']))<.001 and c['angle']==float(row['Rotation'])
 for ident,pad in fp['PAD'].items():
  n=pad['num'];key=json.dumps(['PAD_NET',i,n,ident],separators=(',',':'))
  net=B['PAD_NET'][key]['padNet']
  assert netP.setdefault((r,n),net)==net
  u,v=pad['centerX']*.0254,pad['centerY']*.0254
  for _ in range(c['angle']//90):u,v=-v,u
  pos.setdefault((r,n),[]).append((x+u,y+v))
assert netS==netP
pinRows=rc('Pins.csv')
for row in pinRows:
 k=row['Reference'],row['Pin'];assert netP[k]==row['Net']
 pt=(float(row['Pad X']),float(row['Pad Y']))
 val=min(pos[k],key=lambda v:math.dist(v,pt))
 assert math.dist(pt,val)<.001,(pt,val)
 pos[k].remove(val)
assert all(not x for x in pos.values())
# Physical pin controls are independent of the generated symbols.
for ref,expected in [('U201','3V3 EN PDM_RX CLK_SRC SDA SCL STR8 BOOT GND INT1 RX TX DM DP - STR2 - - GND'),('U301','GND 3V3 VBUS5'),('U51','- 3V3 SCL SDA GND -'),('U52','SCL 3V3 GND SDA'),('U53','GND GND GND INT1 3V3 GND GND 3V3 - - - 3V3 SCL SDA'),('MIC61','MIC_DATA GND GND MIC_CLK 3V3'),('R63','CLK_SRC MIC_CLK'),('R64','PDM_RX MIC_DATA'),('J201','GND 3V3 TX RX BOOT EN')]:
 for i,n in enumerate(expected.split(),1):
  if n!='-':assert netP[ref,str(i)]==n
for n,t in {'A6':'USB_DP','B6':'USB_DP','A7':'USB_DM','B7':'USB_DM','A5':'CC1','B5':'CC2'}.items():assert netP['J301',n]==t
for r,n in [('R317','DP'),('R318','DM')]:
 assert netP[r,'1']==n and netP[r,'2']=='USB_'+n
# Nominal M11 targets explicitly retained to make the ZIP reproducible.
fixed={'J201':(-29,15.5,0),'J301':(0,40.356,180),'U51':(39.5,0,0),'U52':(0,-43.5,180),'U53':(0,0,0),'MIC61':(16.397589,-34.454742,0),'U201':(-34.5,0,90)}
for r,(x,y,a) in fixed.items():
 b=next(B['COMPONENT'][key]for key,ref in bp.items()if ref['Designator']==r)
 assert math.dist((x,y),(b['x']*.0254,b['y']*.0254))<.001 and a==b['angle']
def padpos(r,k):
 return [(float(u['Pad X']),float(u['Pad Y'])) for u in pinRows if u['Reference']==r and u['Pin']==str(k)]
for k,p in [(1,(-37.4,-8.75)),(9,(-25.4,-8.75)),(18,(-37.4,8.75))]:assert math.dist(p,padpos('U201',k)[0])<.001
x,y,_=fixed['MIC61']
for k,dx,dy in [(1,-.8375,1.364),(2,-.8375,.542),(4,.8375,.542),(5,.8375,1.364)]:
 assert math.dist((x+dx,y+dy),padpos('MIC61',k)[0])<.001
assert len(B['POURED'])==2 and len(B['PAD'])==7
hp=[(p['centerX']*.0254,p['centerY']*.0254,p['hole']['width']*.0254)for p in B['PAD'].values() if not p['plated']]
assert len(hp)==7
for p in [(x,y-.710,.5),(-2.9,39.15,.60),(2.9,39.15,.60)]:assert min(math.dist(p,h) for h in hp)<.001
for r,code,net1,net2 in [('R301','C23186','CC2','GND'),('R302','C23186','CC1','GND'),('R51','C23162','SCL','3V3'),('R52','C23162','SDA','3V3'),('R201','C25804','EN','3V3'),('R202','C25804','STR8','3V3'),('R203','C25804','BOOT','3V3'),('R204','C25804','STR2','3V3'),('C203','C15849','EN','GND')]+[('C30'+str(i),'C7171','3V3','GND') for i in (2,3,4)]:
 assert bom[r]==code and netP[r,'1']==net1 and netP[r,'2']==net2
assert netP['J301','A4B9']==netP['J301','B4A9']=='VBUS5'
assert all(netP['J301',n]=='GND'for n in ['A1B12','B1A12','1','2','3','4'])
report=dict(revision='A07 R1',status='engineering review only',components=len(bp),fit_per_board=len(cpl),lines=len(codes),logic_pins=len(netP),physical_pads=len(pinRows),vias=len(B['VIA']),tracks=len(B['LINE']),schematic_pcb='match',pcb_cpl='match',lib_pin_vs_pad='match',eda_drc='pending',jlc_dfm='pending',coupon='unconfirmed',price='not quoted',hardware='untested')
print(report)
(D/'verification.json').write_text(json.dumps(report,indent=2),encoding='utf8')

