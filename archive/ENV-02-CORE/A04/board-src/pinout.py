from pathlib import Path
import json,pymupdf as pm
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
p=Path('../Release/PCB-A')
pins=json.loads((p/'CAM-readback.json').read_text())['J201']
f=Canvas(str(p/'J201.pdf'),pagesize=(900,470))
f.setTitle('ENV-02 A0.4  /  J201  /  UART0')
for t in ['msyh','msyhbd']:fm.registerFont(TTFont(t,'C:/Windows/Fonts/'+t+'.ttc'))
def box(x,y,w,h,col,r=0):
 f.setFillColor(HexColor('#'+col));f.roundRect(x,y,w,h,r,stroke=0,fill=1)
def dot(x,y,r,col):
 f.setFillColor(HexColor('#'+col));f.circle(x,y,r,stroke=0,fill=1)
def txt(x,y,s,size=14,color='193C43',bold=True,mid=False):
 f.setFillColor(HexColor('#'+color));f.setFont('msyhbd' if bold else 'msyh',size)
 (f.drawCentredString if mid else f.drawString)(x,y,s)
box(0,0,900,470,'F3F7F7')
txt(30,433,'ENV-02   /   CORE  A0.4      •      PCB-A      /      UART0',13,'147569')
txt(30,389,'J201   烧录与恢复接口',27)
txt(30,358,'元件面朝上，USB-C 朝上方。箭头指向方形 1 脚。',15,bold=False)
txt(594,395,'1 × 6    /    2.54 mm    /    空孔预留',16)
txt(594,360,'孔径 1.00 mm     首末孔距 12.70 mm',14,bold=False)
box(30,168,840,157,'10524B',12)
f.setLineWidth(2);f.setStrokeColor(HexColor('#FFFFFF'));f.line(61,257,73,247);f.line(73,247,61,237);f.line(61,237,61,257)
for k,(pin,mark,wire,desc) in enumerate(zip(pins,['GND','3V3','TX','RX','IO0','EN'],['共地','电压参考','接工装 RX','接工装 TX','下载选择','复位'],['接工装 GND','禁止接电源输出','经 499 Ω','3.3 V 逻辑','GPIO0 拉低','低脉冲复位'])):
 x=140+(pin['x']-pins[0]['x'])*620/12.7
 txt(x,306,mark,19,'FFFFFF',True,True)
 if k==0:box(x-34,213,68,68,'E9C374')
 else:dot(x,247,34,'E9C374')
 dot(x,247,19,'062A29')
 txt(x,241,str(k+1),15,'FFFFFF',True,True)
 txt(x,183,pin['net'],11,'C6E8E2',False,True)
 txt(x,133,wire,15,'183D43',True,True)
 txt(x,108,desc,13,'4C6469',False,True)
box(30,25,840,54,'FFF0D6',8)
txt(46,47,'由 USB-C 供电，串口使用 3.3 V 电平。先拉低 IO0，再拉低并释放 EN，进入下载模式后释放 IO0。',14,'794618')
f.save()
doc=pm.open(p/'J201.pdf');doc[0].get_pixmap(matrix=pm.Matrix(1.5,1.5)).save(str(p/'J201.png'))
