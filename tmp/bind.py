import pathlib,json,zipfile,copy,collections,uuid,csv,sys,shutil
from pathlib import Path
tmp=Path('../../tmp')
src=Path('ENV02-EasyEDA-Std')
name=sys.argv[1];out=Path(name); folder=out/'sch'/name
folder.mkdir(exist_ok=True,parents=True)
for p in [*src.glob('*.eprj3'),*src.rglob('*.ecfg')]:
 dest=(out if p.suffix=='.eprj3' else folder)/(name+p.suffix)
 dest.write_text(p.read_text(encoding='utf8').replace(src.name,name),encoding='utf8')
shutil.copyfile(src/'eprj3-intro.md',out/'eprj3-intro.md')
def doc(t):
 return [tuple(map(json.loads,l.removesuffix('|').split('||',1))) for l in t.splitlines() if l]
def dump(z):return json.dumps(z,ensure_ascii=False,separators=(',',':'))
def save(rows):return '|\n'.join(dump(a)+'||'+dump(b) for a,b in rows)
def uid():return uuid.uuid4().hex[:16]
data=doc(next(src.rglob('*.esch2')).read_text(encoding='utf8'))
libs=dict(json.loads((tmp/'lib2.txt').read_text(encoding='utf8'))['value'])
fp={};tags={};pads={};fpname={}
for file in ['CORE-FP','CORE-R1206']:
 z=zipfile.ZipFile(tmp/(file+'.elibz2'))
 for a,b in doc(z.read(z.namelist()[0]).decode()):
  if a['type']=='DOCHEAD':
   u=b['uuid']
   if u not in fp:fp[u]=[(a,b)];pads[u]=set()
   if file=='CORE-R1206':r1206=u
   continue
  if a['type']=='META':fpname[u]=b['title']
  if a['type']=='PAD':pads[u].add(b['num'])
  fp[u].append((a,b))
r0603=libs['C25804']['footprintUuid']
def custom(title,xywh,drill=0,roundpad=True):
 u=uid();fpname[u]=title;pads[u]=set();fp[u]=[]
 for a,b in copy.deepcopy(fp[r0603]):
  k=a['type']
  if k=='DOCHEAD':b['uuid']=u
  elif k=='META':b.update(title=title,description='ENV02 EVT / verify CAM',tags=['ENV02'])
  elif k=='ATTR':
   if b['key']=='Footprint':b['value']=title
   if b['key']=='Designator':b['value']='J?'
  elif k not in ['LAYER','ACTIVE_LAYER','LAYER_PHYS','CANVAS']:continue
  fp[u].append((a,b))
 mil=lambda x:round(x/0.0254,4)
 for i,(x,y,w,h) in enumerate(xywh,1):
  pad=dict(padType='ELLIPSE' if roundpad else 'RECT',width=mil(w),height=mil(h))
  if not roundpad:pad['radius']=0
  hole=dict(holeType='ROUND',width=mil(drill),height=mil(drill)) if drill else None
  body=dict(groupId=0,netName='',layerId=12 if drill else 1,num=str(i),centerX=mil(x),centerY=mil(y),padAngle=0,hole=hole,defaultPad=pad,specialPad=[],padOffsetX=0,padOffsetY=0,relativeAngle=0,plated=True,padType='NORMAL',topSolderExpansion=2,bottomSolderExpansion=2,topPasteExpansion=-mil(w/2) if not drill else None,bottomPasteExpansion=None,locked=False,zIndex=120+i,connectMode=None,spokeSpace=None,spokeWidth=None,spokeAngle=None,padLen=0)
  fp[u].append((dict(type='PAD',id=uid(),ticket=140+i),body));pads[u].add(str(i))
 return u
test=custom('ENV02_TP_1.0',[(0,0,1,1)])
wa=custom('ENV02_WIRE_PTH_1.0',[(0,0,2.1,2.1)],1)
pog=custom('ENV02_POGO_PTH_1.0',[(0,0,2.3,2.3)],1)
sj=custom('ENV02_SJ_BRIDGE_AT_ASSEMBLY',[(-.55,0,.9,1.6),(.55,0,.9,1.6)],0,False)
attrs=collections.defaultdict(dict);devices={};orig=[];page=[];mode=''
for a,b in data:
 k=a['type']
 if k=='DOCHEAD':mode=b['docType'];cur=b['uuid']
 if mode=='SYMBOL':
  if k=='META':b['description']=b['title']
  orig.append((a,b))
 if mode=='DEVICE' and k=='META':devices[cur]=b
 if mode!='SCH_PAGE':continue
 page.append((a,b))
 if k=='ATTR':attrs[b['parentId']][b['key']]=b
 if k in ('COMPONENT','ATTR','LINE') and (a.get('id') in ['e190','e205'] or b.get('parentId') in ['e190','e205','e1746','e1748','e1750','e1752'] or b.get('lineGroup') in ['e1746','e1748','e1750','e1752']):
  for kk in ['y','startY','endY']:
   if b.get(kk)!=None:b[kk]+=(-3 if b[kk]<0 else 3)
refs=collections.defaultdict(set)
for row in csv.DictReader(open('PinMap.csv',encoding='utf-8-sig')):refs[row['Ref']].add(row['Pad'])
add=[];assign={};newdev=[];bykey={};manifest=[]
ticket=max(a.get('ticket',0) for a,b in page)
for key,v in list(attrs.items()):
 if 'Designator' not in v:continue
 r=v['Designator']['value'];code=v.get('Supplier Part',{}).get('value','');item=libs.get(code)
 if item:fpuid=item['footprintUuid'];source='LCSC'
 elif r=='R701':fpuid=r1206;source='R1206 generic'
 elif r.startswith('R'):fpuid=r0603;source='R0603 generic'
 elif r.startswith('J'):fpuid=pog;source='trial PTH'
 elif r=='D61':fpuid=libs['C48260']['footprintUuid'];source='DNP trial'
 elif r.startswith('TP'):fpuid=test;source='test'
 elif r.startswith('W'):fpuid=wa;source='harness'
 elif r.startswith('SJ'):fpuid=sj;source='solder bridge'
 else:raise Exception(r)
 assert pads[fpuid]==refs[r],(r,pads[fpuid],refs[r])
 assign[r]=fpuid
 fit=v['Assembly']['value']=='FIT'
 manifest.append([r,v['Board']['value'],code,v.get('Manufacturer Part',{}).get('value',''),source,fpname[fpuid],len(pads[fpuid]),'yes' if fit else 'no'])
 def put(k,val):
  global ticket
  if k in v:v[k]['value']=val;return
  t=copy.deepcopy(v['Device']);ticket+=1
  t.update(key=k,value=val,zIndex=ticket)
  v[k]=t;add.append((dict(type='ATTR',id=uid(),ticket=ticket),t))
 put('Footprint',fpuid);put('Add into BOM','yes' if fit else 'no')
 if item:
  op=item['otherProperty']
  assert op['Supplier Part']==code
  for k in ('Manufacturer','Supplier Footprint','Datasheet','LCSC Part Name','JLCPCB Part Class'):
   if op.get(k):put(k,op[k])
  if op.get('Value'):put('Value',op['Value'])
  old=v['Name']['value']
  if r in ['D301','D303','D702','D801','D701','L401','U201']:
   put('Drawing label',old)
   for fld in ('valueVisible','align','color','fontFamily','fontSize','x','y','rotation'):
    v['Drawing label'][fld]=v['Name'][fld]
   v['Name']['valueVisible']=False
  put('Name',op['Name'])
  for k in ('Type','Tolerance','Power(Watts)','Voltage-Supply(Max)','Temperature Coefficient','Operating Temperature'):
   if op.get(k):put(k,op[k])
 if not code:put('Supplier','')
 if r.startswith('SJ'):put('Name','SOLDER CLOSED')
 dev=copy.deepcopy(devices[v['Device']['value']])
 for k,rec in v.items():
  if k not in ['Device','Designator','Unique ID']:dev['attributes'][k]=rec['value']
 devkey=(v['Device']['value'],fpuid,code,v['Board']['value'],fit)
 if devkey not in bykey:
  devu=uid();bykey[devkey]=devu
  dev['title']=(code or r)+'_'+dev['title']
  newdev.extend([(dict(type='DOCHEAD',ticket=len(bykey)+73),dict(docType='DEVICE',uuid=devu,client='chameleon-client',updateTime=1797846781205,version='1797846781205',editVersion='4.1.128',user=dict(uuid='CONFIG'))), (dict(type='META',ticket=len(bykey)+73,id='META'),dev)])
 v['Device']['value']=bykey[devkey]
assert len(assign)==119
for i,u in enumerate(fp):
 fp[u][0][0]['ticket']=200+i
rows=orig+[a for u in dict.fromkeys(assign.values()) for a in fp[u]]+newdev+page+add
(folder/'Sheet_1.esch2').write_text(save(rows),encoding='utf8',newline='\n')
with open(tmp/'fp-map.tsv','w',encoding='utf8',newline='') as f:csv.writer(f,delimiter='\t').writerows([['Ref','Board','LCSC','MPN','Source','Footprint','Pin numbers','BOM']]+manifest)
print(len(assign),len(bykey),collections.Counter(a[4] for a in manifest))
