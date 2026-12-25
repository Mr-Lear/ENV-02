import sys,csv,zipfile,collections,hashlib,json,math
from pathlib import Path
from tempfile import TemporaryDirectory
sys.path.insert(0,str(Path('tmp/checklib').resolve()))
import shapely as sh
from gerbonara import GerberFile,ExcellonFile
from gerbonara.utils import MM
import gerbonara.graphic_primitives as gp
p=Path(__file__).resolve().parent/'Release/PCB-A'
z=p/'CORE-A04-D030-Gerber.zip'
def read(f):
 return list(csv.DictReader(f.open(encoding='utf-8-sig')))
pins=read(p/'pad.csv')
r=read(p.parent/'Circuit/PinMap.csv')
D=TemporaryDirectory();folder=Path(D.name)
with zipfile.ZipFile(z) as a: a.extractall(folder)
ger={f.suffix[1:]:GerberFile.open(f) for f in folder.glob('*.G*')}
import re
for f in folder.glob('*.drl'):
 t=f.read_text()
 if 'G85' in t:
  f.write_text(re.sub(r'^(X.*?Y.*?)G85(X.*?Y.*?)$',r'G00\1\nM15\nG01\2\nM16\nG05',t,flags=re.M))
dr={f.stem:ExcellonFile.open(f) for f in folder.glob('*.drl')}
def prim(g):
 return [j for o in g.objects for j in o.to_primitives(unit=MM)]

def shape(a):
 if isinstance(a,gp.Circle):return sh.Point(a.x,a.y).buffer(a.r,32)
 if isinstance(a,gp.Line):return sh.LineString([(a.x1,a.y1),(a.x2,a.y2)]).buffer(a.width/2,32)
 if isinstance(a,gp.Rectangle):a=a.to_arc_poly()
 if isinstance(a,gp.ArcPoly):
  assert not any(v for v in a.arc_centers if v and v[0]!=None)
  return sh.make_valid(sh.Polygon(a.outline))
 raise ValueError(a)
def flat(g):
 gr=sh.Polygon()
 import itertools
 for dark,objs in itertools.groupby(prim(g),lambda a:a.polarity_dark):
  tmp=sh.union_all([shape(a) for a in objs])
  gr=(gr|tmp) if dark else gr-tmp
 return gr
ref={(i['Ref'],i['Pad']):i['Net'] for i in r if i['PCB']=='PCB-A'}
assert ref.keys()=={(i['Ref'],i['Pad']) for i in pins}
for i in pins:
 net=ref[i['Ref'],i['Pad']]
 assert net==i['Net'] or net=='NC' and i['Net'].startswith('NC_'),i
def polys(g):
 if g.geom_type=='Polygon':return [g]
 return [n for n in sh.get_parts(g) if n.area>.0000001]
plated=[shape(a) for a in prim(dr['PTH'])]
non=[shape(a) for a in prim(dr['NPTH'])]
holes=sh.union_all(plated+non)
layers=['GTL','G1','G2','GBL']
parts=[];layer=[]
for name in layers:
 cu=flat(ger[name])-holes
 pp=polys(cu)
 parts.extend(pp);layer.extend([name]*len(pp))
 print(name,len(pp),round(cu.area,2))
tree=sh.STRtree(parts)
parents=list(range(len(parts)))
def root(i):
 while parents[i]!=i:i=parents[i]
 return int(i)
def join(a,b):
 parents[root(a)]=root(b)
for h in plated:
 nodes=tree.query(h,predicate='dwithin',distance=.0001)
 if len(nodes)<2:print('drill',h.bounds,len(nodes))
 for i in nodes[1:]:join(nodes[0],i)
byNet=collections.defaultdict(set);byCu=collections.defaultdict(set)
errors=[]
for i in pins:
 pos=sh.Point(float(i['X']),float(i['Y']))
 dist=.68 if i['Ref']=='WA' or i['Layers']=='TB' else .57 if i['Ref']=='MIC61' and i['Pad']=='3' else .005
 hits=[k for k in tree.query(pos,predicate='dwithin',distance=dist) if layer[k]=='GTL']
 if len(hits)!=1:errors.append(('contact',i,len(hits)))
 for k in hits:
  byNet[i['Net']].add(root(k));byCu[root(k)].add(i['Net'])
for n,ids in byNet.items():
 if len(ids)!=1:errors.append(('open',n,str(ids)))
for k,n in byCu.items():
 if len(n)!=1:errors.append(('short',str(n)))
print('nets',len(byNet),'islands',len(byCu),'unassigned',len({root(i) for i in parents}-byCu.keys()),errors[:12])
mins={}
for nm in layers:
 ds=[]
 for i,g in enumerate(parts):
  if layer[i]!=nm:continue
  for j in tree.query(g,predicate='dwithin',distance=1):
   if i>=j or root(i)==root(j) or layer[j]!=nm:continue
   ds.append((round(g.distance(parts[j]),5),str(byCu.get(root(i))),str(byCu.get(root(j)))))
 mins[nm]=min(ds)[0];assert mins[nm]>.14
print('PTH',len(plated),'NPTH',len(non))
print('CPL',len(read(p/'PCB-A-CPL.csv')))

ap=prim(ger['GKO'])
path=sh.LineString([(o.x1,o.y1) for o in ap]+[(ap[-1].x2,ap[-1].y2)])
assert all((a.x2,a.y2)==(b.x1,b.y1) for a,b in zip(ap,ap[1:]))
assert path.is_ring
frame=sh.Polygon(path)
print('outline',frame.bounds)
copper=sh.union_all([g for g,l in zip(parts,layer) if l=='GTL'])
st=flat(ger['GTP']);mask=flat(ger['GTS'])
print('paste excess',round((st-copper).area,6),round((st-mask).area,6),'paste to drill',round(st.distance(holes),4))
gap=min(g.distance(a) for a in non[:-1] for g in parts);print('hole gap',gap,'mic',min(g.distance(non[-1]) for g in parts));assert gap>=.19
print('min edge',min(g.distance(path) for g in parts))
print('mask web',min(g.distance(h) for i,g in enumerate(polys(mask)) for h in polys(mask)[:i]))
print('islands',[(layer[i],parts[i].bounds) for i in set(root(i) for i in parents)-byCu.keys()])
cpl=read(p/'PCB-A-CPL.csv')
bom=read(p/'PCB-A-BOM.csv')
bmap={s.strip():b['LCSC Part #'] for b in bom for s in b['Designator'].split(',')}
assert bmap=={i['Ref']:i['LCSC'] for i in r if i['PCB']=='PCB-A' and i['Fit']=='YES'}
assert set(bmap)=={x['Designator'] for x in cpl} and len(bmap)==len(cpl)==82
assert not errors and len(byCu)==len(byNet)
assert (st-copper).area<.0001 and (st-mask).area<.0001
assert len(non)==7
for i in range(5):
 q=next(j for j in pins if j['Ref']=='WA'+str(i+1))
 assert (float(q['X']),float(q['Y']))==(44+3*i,77.5)
report={'file':z.name,'sha256':hashlib.sha256(z.read_bytes()).hexdigest(),'tool':'Gerbonara + Shapely, independent Gerber/Excellon readback','board_bounds_mm':frame.bounds,'plated_drill_or_slot':len(plated),'npth':len(non),'connected_groups_including_isolated_nc':len(byNet),'logical_pins_on_A':len(ref),'physical_pad_centres':len(pins),'shorts_or_opens_by_pad_map':errors,'copper_min_gap_mm_by_distinct_group':mins,'min_edge_to_copper_mm':round(min(g.distance(path) for g in parts),4),'paste_outside_copper_mm2':round((st-copper).area,5),'paste_outside_mask_openings_mm2':round((st-mask).area,5),'paste_drill_gap_mm':round(st.distance(holes),4),'CPL_BOM_pinmap_match':len(cpl),'limits':'2D CAM geometry only. Not DFM approval, assembly rotation sign-off, impedance or physical testing.'}
assert len(plated)==162
assert len(ger)==9 and len(dr)==2
assert len(pins)==310 and len(ref)==302
assert len(byNet)==80
assert not any(i['Ref'] in [f'TP{j}' for j in range(205,211)] for i in pins)
silk=flat(ger['GTO'])
back=flat(ger['GBS'])
region=sh.box(18.65,63.14,35.2,68.08)
local=silk.intersection(region)
assert not local.is_empty and local.distance(mask)>.12,local.distance(mask)
row=[]
for j,n in enumerate(['GND','3V3','TX0_PAD','U0RXD','BOOT','MCU_EN']):
 x=round(21+j*2.54,2);y=65.5
 q=next(i for i in pins if i['Ref']=='J201' and int(i['Pad'])==j+1)
 assert (float(q['X']),float(q['Y']),q['Layers'],q['Net'])==(x,y,'TB',n)
 pt=sh.Point(x,y)
 def centered(lst,wd):
  g,=[u for u in lst if u.centroid.distance(pt)<.0001]
  assert all(abs(i-j)<.0001 for i,j in zip(g.bounds,(x-wd/2,y-wd/2,x+wd/2,y+wd/2)))
  return g
 hole=centered(plated,1.)
 for m in [mask,back]:centered(polys(m),1.88)
 assert st.distance(pt)>1.25
 for nm in layers:
  g=centered([shape(v) for v in prim(ger[nm]) if isinstance(v,(gp.Circle,gp.Rectangle))],1.80)
  assert abs(g.area-(math.pi*.81 if j else 3.24))<.002
  assert g.boundary.distance(hole)>.399
  ids=tree.query(hole,predicate='dwithin',distance=.0001)
  groups={root(idx) for idx in ids if layer[idx]==nm}
  assert len(groups)==1 and groups==byNet[n],(nm,groups,n)
 row.append(dict(pin=j+1,net=n,x=x,y=y))
report.update(J201=row,pitch_mm=2.54,PTH_diameter_mm=1.0,pad_mm=1.8,mask_mm=1.88,J201_min_silk_to_mask_mm=round(local.distance(mask),4),J201_paste=False)
print('J201 CAM PASS',row)
(p/'CAM-readback.json').write_text(json.dumps(report,indent=2),'utf8')


via=[g for g in plated if abs(g.bounds[2]-g.bounds[0]-.30)<1e-6]
assert len(via)==147
for name in layers:
 flashes={(round(f.x,5),round(f.y,5)) for f in prim(ger[name]) if isinstance(f,gp.Circle) and abs(f.r-.25)<1e-5}
 assert all((round(g.centroid.x,5),round(g.centroid.y,5)) in flashes for g in via)
vcut=sh.union_all(via)
min_web=min(g.distance(h) for g in via for h in plated+non if h is not g)
print('via drill edge to via/non-plated/PTH',min_web,'via to paste',vcut.distance(st),'mask',vcut.distance(mask),vcut.distance(back))
assert min_web>.2 and vcut.distance(st)>.1 and min(vcut.distance(mask),vcut.distance(back))>.08
report.update(vias_D030=len(via),min_web=min_web,via_to_paste=vcut.distance(st),annular_ring_nominal_mm=.100)
(p/'CAM-readback.json').write_text(json.dumps(report,indent=2),'utf8')
