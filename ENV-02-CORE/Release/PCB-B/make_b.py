from pathlib import Path
import csv,io,zipfile,sys,math,json
p=Path(__file__).resolve().parent
sys.path[:0]=[str(p.parents[2]/'tmp'/d) for d in ('checklib','eda-libs')]
from kiutils.board import Board
from gerbonara import GerberFile,ExcellonFile
from gerbonara.utils import MM
r=list(csv.DictReader((p.parent/'Circuit/PinMap.csv').open(encoding='utf-8-sig')))
nets=['EXT_5V','GND','RS485_A','RS485_B','ENUM_OUT']
pins=[(8+3*i,y,ref+str(i+1),i+1,d) for y,ref,d in [(8,'J70',2.10),(13,'WB',1.9)] for i in range(5)]
holes=[(x,y) for x in (3,25) for y in (3,13)]
for x,y,ref,i,d in pins:
 assert [a['Net'] for a in r if a['Ref']==ref]==[nets[i-1]]==[a['Net'] for a in r if a['Ref']=='WA'+str(i)]
pcb=['(kicad_pcb (version 20221018) (generator env02) (general (thickness 0.6)) (paper "A4")',
'(layers (0 "F.Cu" signal) (31 "B.Cu" signal) (36 "B.SilkS" user "b.silkscreen") (37 "F.SilkS" user "f.silkscreen") (38 "B.Mask" user) (39 "F.Mask" user) (44 "Edge.Cuts" user)) (setup (pad_to_mask_clearance 0.05)) (net 0 "")']
for i,n in enumerate(nets,1):pcb.append(f'(net {i} "{n}")')
def K(x,y):return f'{60+x:.4f} {76-y:.4f}'
def xy(x,y):return f'X{round(x*1e6)}Y{round(y*1e6)}'
def draw(x,y,a,b):return xy(x,y)+'D02*\n'+xy(a,b)+'D01*\n'
def flash(x,y):return xy(x,y)+'D03*\n'
def fp(ref,x,y,style,d,hole,net=''):
 pcb.append(f'(footprint "ENV02:{style}" (layer "F.Cu") (at {K(x,y)}) (fp_text reference "{ref}" (at 0 0) (layer "F.SilkS") hide (effects (font (size 1 1) (thickness 0.15)))) (fp_text value "{style}" (at 0 0) (layer "F.SilkS") hide (effects (font (size 1 1) (thickness 0.15)))) (pad '+('"1" thru_hole' if net else '"" np_thru_hole')+f' circle (at 0 0) (size {d} {d}) (drill {hole}) (layers "*.Cu" "*.Mask") {net}))')
for x,y,ref,i,d in pins:fp(ref,x,y,'C7471692' if y==8 else 'Wire',d,1,f'(net {i} "{nets[i-1]}")')
for i,(x,y) in enumerate(holes,1):fp('H'+str(i),x,y,'NPTH',2.3,2.3)
files={}
def G(layer,aps,body):
 files['ENV02-B.'+layer]='G04 ENV02-B M10*\n%FSLAX46Y46*%\n%MOMM*%\n%LPD*%\n'+''.join(f'%ADD{i}C,{v:.4f}*%\n' for i,v in enumerate(aps,10))+'G01*\n'+body+'M02*\n'
tracks=''
for x,_,_,i,_ in pins[:5]:
 w=1 if i<=2 else .4
 tracks+=('D12*\n' if i<=2 else 'D13*\n')+draw(x,8,x,13)
 pcb.append(f'(segment (start {K(x,8)}) (end {K(x,13)}) (width {w}) (layer "F.Cu") (net {i}))')
for l in ['GTL','GBL','GTS','GBS']:
 m=.1 if l.endswith('S') else 0
 G(l,[2.1+m,1.9+m,1,.4],''.join(('D10*\n' if y==8 else 'D11*\n')+flash(x,y) for x,y,*_ in pins)+(tracks if l=='GTL' else ''))
def seg(x,y,a,b,edge=False):
 w=.05 if edge else .18
 layer='Edge.Cuts' if edge else 'F.SilkS'
 pcb.append(f'(gr_line (start {K(x,y)}) (end {K(a,b)}) (layer "{layer}") (width {w}))')
 return draw(x,y,a,b)
G('GKO',[.05],'D10*\n'+''.join(seg(*v,True) for v in [(0,0,28,0),(28,0,28,16),(28,16,0,16),(0,16,0,0)]))
# Lettering in board coordinates: '+' G A B E
glyphs=[['02 42','20 24'],['44 04 00 40 42 22'],['00 24 40','11 31'],['00 04 34 43 32 02','32 41 30 00'],['44 04 00 40','02 32']]
silk='D10*\n'
for i,g in enumerate(glyphs):
 for path in g:
  pts=[(7.3+i*3+int(a)*.35,4.3+int(b)*.45) for a,b in path.split()]
  for q,t in zip(pts,pts[1:]):silk+=seg(*q,*t)
for a in [(5.9,12.5,6.5,13),(6.5,13,5.9,13.5),(5.9,13.5,5.9,12.5),(5.9,7.5,6.5,8),(6.5,8,5.9,8.5),(5.9,8.5,5.9,7.5)]:silk+=seg(*a)
G('GTO',[.18],silk)
for typ,ds,pts in [('PTH',1,pins),('NPTH',2.3,holes)]:
 files['ENV02-B-'+typ+'.drl']='M48\n;TYPE='+('PLATED' if typ=='PTH' else 'NON_PLATED')+f'\nMETRIC\nT01C{ds:.3f}\nG90\n%\nT01\n'+''.join(f'X{x:.3f}Y{y:.3f}\n' for x,y,*_ in pts)+'M30\n'
src=p/'ENV02-B.kicad_pcb'
src.write_text('\n'.join(pcb+[')']),'utf8')
k=Board.from_file(str(src))
assert len(k.footprints)==14 and len(k.traceItems)==5
z=p/'ENV02-B-Gerber.zip'
with zipfile.ZipFile(z,'w',8) as ar:
 for k,v in files.items():ar.writestr(k,v.encode('ascii'))
from tempfile import TemporaryDirectory
import shapely as sh
from PIL import Image,ImageDraw
im=Image.new('RGB',(960,600),'#102932');d=ImageDraw.Draw(im)
def px(x,y):return (60+x*30,540-y*30)
d.rectangle((px(0,16),px(28,0)),fill='#11644e')
with TemporaryDirectory() as td:
 with zipfile.ZipFile(z) as ar:ar.extractall(td)
 for f in sorted(Path(td).iterdir(),key=lambda a:a.suffix,reverse=True):
  if f.suffix=='.drl':
   obj=ExcellonFile.open(f).objects
   exp=holes if 'NPTH' in f.name else [(x,y) for x,y,*_ in pins]
   assert sorted((o.x,o.y) for o in obj)==sorted(exp)
   assert all(abs(o.tool.diameter-(2.3 if len(obj)==4 else 1))<.0001 for o in obj)
   continue
  obj=GerberFile.open(f).objects
  if f.suffix=='.GKO':
   assert len(obj)==4 and {(o.x1,o.y1) for o in obj}=={(0,0),(0,16),(28,0),(28,16)}
   continue
  if f.suffix=='.GTO':
   for o in obj:d.line((px(o.x1,o.y1),px(o.x2,o.y2)),fill='#fff',width=5)
   continue
  copper=[]
  for o in obj:
   w=o.aperture.diameter
   if hasattr(o,'x'):
    g=sh.Point(o.x,o.y).buffer(w/2)
    if f.suffix=='.GTS':d.circle(px(o.x,o.y),w*15,fill='#ffc473')
   else:
    g=sh.LineString([(o.x1,o.y1),(o.x2,o.y2)]).buffer(w/2)
    if f.suffix=='.GTL':d.line((px(o.x1,o.y1),px(o.x2,o.y2)),fill='#2d926d',width=round(w*30))
   copper.append(g)
  if f.suffix=='.GTL':
   gs=list(sh.union_all(copper).geoms)
   assert len(gs)==5
   for g in gs:
    assert [ref for x,y,ref,i,w in pins if g.contains(sh.Point(x,y))] in [['J70'+str(i),'WB'+str(i)] for i in range(1,6)]
   assert min(g.distance(h) for g in gs for h in gs if g!=h)>.899
  else:assert len(copper)==10
for x,y,*_ in pins:d.circle(px(x,y),15,fill='#102932')
for x,y in holes:d.circle(px(x,y),34.5,fill='#102932')
im.save(p/'B-top.png')
print('PASS',z)

