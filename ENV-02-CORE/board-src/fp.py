import zipfile,json,csv
FP={}
for name in ['FP','R1206']:
 f=zipfile.ZipFile('../../tmp/CORE-'+name+'.elibz2')
 parts={}
 for l in f.read(next(x for x in f.namelist() if x.endswith('.elibu'))).decode().splitlines():
  if '||' not in l:continue
  try:h,d=map(json.loads,l.rstrip('|').split('||',1))
  except:continue
  if h['type']=='DOCHEAD':cur=parts.setdefault(d['uuid'],{})
  if h['type']=='META':cur['name']=d['title']
  if h['type']=='PAD':cur.setdefault('pads',[]).append(d)
 for v in parts.values():
  if 'pads' in v:FP[v['name']]=v['pads']
nets={};foot={}
for l in csv.DictReader(open('../Release/Circuit/PinMap.csv',encoding='utf-8-sig')):
 if l['PCB']=='PCB-A':nets.setdefault(l['Ref'],{})[l['Pad']]=l['Net']
for l in csv.DictReader(open('../CORE-EVT-A/Footprint-Map.csv',encoding='utf-8-sig')):
 foot[l['Ref']]=l['Footprint']
def geom(p):
 d=p['defaultPad']
 return [p['num'],*[round(x*.0254,3) for x in [p['centerX'],p['centerY'],d['width'],d['height']]],p['padAngle']]
if __name__=='__main__':
 print(set(foot.values())-FP.keys())
 for k,v in FP.items():
  print(k,len(v),*[geom(p) for p in v if p['num']!='41' or p==v[-1]])
  for p in v:
   if p['hole']:print(p['hole'])
 print(nets['U201'],nets['U301'],nets['U401'])

