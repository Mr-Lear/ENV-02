from assembly import *
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
import pymupdf as pm
fm.registerFont(TTFont('zh','C:/Windows/Fonts/msyh.ttc'))
fm.registerFont(TTFont('b','C:/Windows/Fonts/msyhbd.ttc'))
canvas=Canvas(str(out/'PCB-A-Assembly.pdf'),pagesize=(1200,1250))
canvas.setTitle('ENV-02 CORE A0.4 | PCB-A Assembly')
def fill(c):canvas.setFillColor(HexColor('#'+c))
def text(x,y,t,z=13,f='zh',c='183942'):
 canvas.setFont(f,z);fill(c);canvas.drawString(x,y,t)
def header(no,t,d):
 text(46,1191,'ENV-02   /   CORE A0.4      •      PCB-A      /      TOP      •      '+no,16,'b','067663')
 text(46,1145,t,30,'b')
 text(46,1110,d,15)
def paint(tx,ty,s):
 canvas.saveState();canvas.translate(tx,ty);canvas.scale(s,s)
 def shape(g,c,edge='ffffff'):
  a=list(g.exterior.coords);p=canvas.beginPath();p.moveTo(*a[0])
  for x,y in a[1:]:p.lineTo(x,y)
  p.close();fill(c);canvas.setLineWidth(.04);canvas.setStrokeColor(HexColor('#'+edge));canvas.drawPath(p,fill=1,stroke=1)
 shape(outline,'e8f3f1','297871')
 for x,y,d in holes:shape(Point(x,y).buffer(d/2),'ffffff','34706c')
 for p in pads:shape(rect(p),'c9ae74','ac8e5a')
 for r,(x,y,a) in pts.items():
  if r=='J201':
   for k,t in enumerate(['GND','3V3','TX','RX','IO0','EN']):
    xx=x+k*2.54
    shape(Point(xx,y).buffer(.5),'ffffff','a0814a')
    fill('15334b');canvas.setFont('Helvetica-Bold',.84);canvas.drawCentredString(xx,y+1.4,t)
   canvas.setFont('Helvetica-Bold',.93);canvas.drawCentredString(x+6.35,y-2.2,'J201   /   UART0   /   DNP')
   continue
  g=body(r);x=g.centroid.x;y=g.centroid.y
  color='17434b' if r in D else '357b72'
  if r.startswith('SJ'):color='ba4b26'
  if r.startswith('WA'):color='81631d'
  if r.startswith('TP'):color='4e6486'
  if r not in B:color='a2a8af'
  shape(g,color)
  if r=='U201':shape(box(-44.5,-9.,-38.5,9.),'2a6d73')
  if r in D and r not in ('J301','L401'):
   p=next(p for p in pads if p['r']==r and p['p']=='1')
   shape(Point(p['x'],p['y']).buffer(.16),'ffc45a')
  canvas.saveState();canvas.translate(x,y)
  x1,y1,x2,y2=g.bounds;w=x2-x1;h=y2-y1
  if h>w*1.24:canvas.rotate(90);w,h=h,w
  size=min(1.16,.74*h,.91*w/fm.stringWidth(r,'Helvetica-Bold',1))
  canvas.setFont('Helvetica-Bold',size);fill('ffffff');canvas.drawCentredString(0,-.33*size,r)
  canvas.restoreState()
 canvas.restoreState()
header('01 / 02','主板元件面  ·  USB 接口朝上','电子元件标称包络和焊盘投影。黄色圆点为关键器件 1 脚，D302 的 1 脚为阴极。浅灰占位不装，橙色焊桥需手工闭合。')
paint(600,591,11.05)
text(46,72,'WA1…5 依次为 EXT_5V、GND、RS485_A、RS485_B、ENUM_OUT。自左向右对应触点板 WB1…5。',15,'b')
text(46,43,'U201 天线在左，全器件面朝观察者。U52 侧视光窗朝下方板边。底部进声的 MIC61 禁止堵孔。图示用于找位，勿作 1:1 钢网。',14)
canvas.showPage()
header('02 / 02','首件检查  ·  电源与通信','USB 区和电源区放大视图。现场请核对芯片 1 脚和极性，上传贴片坐标后检查嘉立创预览的旋转角。')
def zoom(x,y,w,h,x0,y0,s):
 canvas.saveState();p=canvas.beginPath();p.rect(x,y,w,h);canvas.clipPath(p,stroke=0);paint(x+w/2-x0*s,y+h/2-y0*s,s);canvas.restoreState()
zoom(46,637,1108,455,8,33.7,20.25)
zoom(46,154,1108,465,8,15.5,21.0)
text(46,113,'手工闭合  SJ301 输入降压  /  SJ201 接通 3V3  /  SJ302 接通扩展开关  /  SJ701 接通端接',16,'b','9b4317')
text(46,78,'R203、R204、D61 不装。J201 空孔，左起 GND、3V3 参考、TX、RX、BOOT、EN。仅 3.3 V 逻辑。',15)
text(46,45,'先断电测通断，分段调试完成后复测四个焊桥。未送电前锁定上舱，禁止带电扭转。',15)
canvas.showPage();canvas.save()
bodies=sorted((B[r].distance(B[q]),r,q)for r,q in combinations(B,2))
intrusion=[(r,p['r'],p['p'])for r,g in B.items()for p in pads if r!=p['r'] and g.intersection(rect(p)).area>.00001]
cpl=list(csv.DictReader((out/'PCB-A-CPL.csv').open(encoding='utf-8-sig')))
actual={r['Designator']:(float(r['Mid X'][:-2])-50,float(r['Mid Y'][:-2])-50)for r in cpl}
assert len(actual)==82 and all(math.dist(actual[r],pts[r][:2] if r!='U201' else (-31.75,0))<.001 for r in actual)
assert not intrusion and bodies[0][0]>.29
print(bodies[:4])
(out/'Assembly-check.json').write_text(json.dumps(dict(scope='Nominal XY package envelopes vs. neighbours, pads and mounting holes. No tolerances, cable, paste or height qualification.',nominal_min_gaps_mm=bodies[:5],body_over_foreign_pad=intrusion,CPL_center_match_count=len(actual),min_hole_center_to_body_mm=min(Point(x,y).distance(g)for x,y,d in holes[:4]for r,g in B.items())),indent=2),encoding='utf8')
