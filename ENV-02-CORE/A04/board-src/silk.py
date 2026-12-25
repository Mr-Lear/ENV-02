from build import *
from shapely import prepare
def charpaths(s,x,y,w=.48,h=.8):
 # character segments a b c d e f g h i j k l m
 seg=[(0,2,1,2),(1,2,1,1),(1,1,1,0),(1,0,0,0),(0,0,0,1),(0,1,0,2),(0,1,1,1),(0,2,.5,1),(1,2,.5,1),(.5,1,0,0),(.5,1,1,0),(.5,2,.5,0),(0,0,1,2)]
 st={'0':'abcdef','1':'bc','2':'abdeg','3':'abcdg','4':'bcfg','5':'acdfg','6':'acdefg','7':'abc','8':'abcdefg','9':'abcdfg',
 'U':'bcdef','A':'abcefg','B':'abcdgl','C':'adef','D':'abcdl','E':'adefg','F':'aefg','G':'acdef','H':'bcefg','I':'adl','J':'bcde','K':'efik','L':'def','M':'bcefhi','N':'bcefhk','O':'abcdef','P':'abefg','Q':'abcdefk','R':'abefgk','S':'acdfg','T':'al','V':'efim','W':'bcefjk','X':'hijk','Y':'hij','Z':'adij','-':'g',' ':''}
 x-=.5*((len(s)-1)*w*1.6+w);y-=h/2
 for c in s:
  if c=='V':
   yield [(x,y+h),(x+w*.5,y),(x+w,y+h)]
   x+=w*1.6
   continue
  for ch in st[c]:
   a,b,c,d=seg[ord(ch)-97];yield [(x+w*a,y+h*b/2),(x+w*c,y+h*d/2)]
  x+=w*1.6
def label(f,s,x,y,h=.8):
 for line in charpaths(s,x,y,h*.60,h):f.path(line,.15)
def silkscreen():
 f=File('GTO')
 g={r:union_all([copper(p) for p in pads if p['r']==r]).envelope for r in pts}
 g['U201']=box(-44.5,-9.7,-18.3,9.7);g['L401']=box(16.8,9.7,25.2,16.3)
 for r in ['U301','U401','U701','U51','U52','U53','J301','D302','U801','MIC61','D304','D701']:
  g[r]=g[r].buffer(.18,join_style=2)
 occ=[v.buffer(.29) for v in g.values()]+[Point(x,y).buffer(d/2+1.4) for x,y,d in holes[:4]]+[Point(x,y).buffer(1.3) for x,y in fids]
 occ+=[Point(v['x'],v['y']).buffer(.35) for v in vias]
 # UART0: square ground at left, contact names refer to the target.
 for k,t in enumerate(['GND','3V3','TX','RX','IO0','EN']):label(f,t,-29+2.54*k,17.26,.78)
 label(f,'J201  UART0',-22.65,13.75,.81)
 f.path([(-30.65,15.18),(-30.28,15.5),(-30.65,15.82),(-30.65,15.18)],.15)
 occ.append(box(-31,13.05,-14.9,18.05))
 # permanent wire markings
 for j in range(5):label(f,'PGA BE'.replace(' ','')[j],3*j-6,29.17,.83);occ.append(box(3*j-6.6,28.58,3*j-5.4,29.9))
 label(f,'ENV02  CORE  A04',3,-21,1.3)
 label(f,'SJ 201 301 302 701',3,-24,1.05)
 label(f,'BRIDGE',3,-26,1.05)
 occ.append(box(-6,-27,12,-20))
 sg=union_all(occ);prepare(sg)
 marks=[]
 for r,geo in g.items():
  if not r.startswith(('U','D','MIC')):continue
  pin=next((p for p in pads if p['r']==r and p['p']=='1'),None)
  if not pin:continue
  for d in [.5,.7,.9,1.1,1.3,1.5,1.7,2]:
   found=False
   for a in range(0,360,45):
    dx,dy=polar(d,a);x,y=pin['x']+dx,pin['y']+dy
    pt=Point(x,y)
    if sg.intersects(pt) or not outline.buffer(-.4).contains(pt):continue
    if any(copper(p).distance(pt)<.4 for p in pads):continue
    f.flash(x,y,.36);marks.append(pt.buffer(.4));found=True;break
   if found:break
 blocks=union_all([sg]+marks);prepare(blocks);placed=[];bd=outline.buffer(-.4);prepare(bd)
 missing=[]
 for r in sorted(g,key=lambda r:('0' if r.startswith('SJ') else '1' if r.startswith(('U','MIC','L','D')) else '2' if r.startswith('TP') else '3',r)):
  if r=='J201' or r.startswith('WA'):continue
  a,b,c,d=g[r].bounds;x=(a+c)/2;y=(b+d)/2;w=.768*len(r)/2
  found=False
  for distance in [.05,.28,.5,.8,1.1,1.4,1.8,2.1]:
   for dx in [0,-.45,.45,-1,1]:
    for X,Y in [(x+dx,d+.8+distance),(x+dx,b-.8-distance),(a-w-.38-distance,y+dx),(c+w+.38+distance,y+dx)]:
     tile=box(X-w,Y-.51,X+w,Y+.51)
     if not bd.contains(tile) or blocks.intersects(tile):continue
     if any(x0<X+w and X-w<x1 and y0<Y+.51 and Y-.51<y1 for x0,y0,x1,y1 in placed):continue
     label(f,r,X,Y);placed.append(tile.bounds);found=True;break
    if found:break
   if found:break
  if not found:missing.append(r)
 f.save();print('no silk',len(missing),missing)
if __name__=='__main__':silkscreen();pack()

