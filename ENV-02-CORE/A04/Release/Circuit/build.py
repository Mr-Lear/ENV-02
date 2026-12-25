"""ENV-02 CORE A0.4 / circuit source. Python 3.10+, reportlab; see README."""
import csv, json, math, re, uuid, itertools, collections, sys, zipfile
from pathlib import Path
from collections import defaultdict
root=Path(__file__).resolve().parent
file=root/'CORE-A0.4-BOM.csv'
assert file.is_file(),file
parts={}; items={}; W=[]; labels=[]; notes=[]; nc=[]; junctions=[]; pages=[]; boxes=[]; pinlist=[]
with file.open(encoding='utf-8-sig') as f:
 for row in list(csv.reader(f))[1:]:
  for r in row[1].split(','):
   assert r not in parts
   parts[r]=[row[2],row[3],row[4],row[0],row[5]]
def page(title,en,desc,foot):
 global p
 p=len(pages);pages.append((title,en,desc,foot))
def zone(x,y,w,h,title,desc=''):
 boxes.append((p,x,y,w,h,title,desc))
def note(x,y,t,size=14):notes.append((p,x,y,t,size))
def part(r,x,y,value=None,kind='ic',dn=False,board='PCB-A'):
 assert r not in items,r
 mp,lc,pkg,b,fn=parts.get(r,['','','',board,''])
 c=items[r]=dict(r=r,x=x,y=y,v=value or mp,kind=kind,p=p,mp=mp,lc=lc,pkg=pkg,b=b,dn=dn,fn=fn,pins=[],lines=[],txt=[])
 return c
def pin(c,n,name,x,y,dx,dy,net,vis=True,typ='passive'):
 r=c['r'];n=str(n)
 c['pins'].append((n,name,x,y,dx,dy,net,vis,typ))
 pinlist.append((p,x,y,r,n,name,net))
 if not net:nc.append((p,x,y))
def path(c,*points):c['lines'].append(points)
def box(c,x,y,w,h):path(c,(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y))
def circle(c,x,y,r):path(c,*[(round(x+r*math.cos(i*math.pi/10),2),round(y+r*math.sin(i*math.pi/10),2)) for i in range(21)])
def fields(c,x,y,a='start'):
 c['txt']=[(x,y,a,c['r']),(x,y+16,a,c['v'])]
def wire(net,*pts):
 for a,b in zip(pts,pts[1:]):
  assert (a[0]==b[0]) != (a[1]==b[1]),(a,b)
  W.append((p,net,a,b))
def lab(net,x,y,d='R'):labels.append((p,net,x,y,d))
def lead(net,x,y,d='R',l=40):
 u=x+(l if d=='R' else -l);wire(net,(x,y),(u,y));lab(net,u,y,d)
def ic(r,x,y,w,L,R,step=30,val=None):
 # y is first pin, x is body left. Default pin stubs end at labels.
 c=part(r,x,y,val)
 h=(max(len(L),len(R))-1)*step+40
 box(c,x,y-20,w,h);fields(c,x,y-57)
 for side,ls in [(1,L),(-1,R)]:
  for i,s in enumerate(ls):
   if s=='-':continue
   a=s.split(':');n,name,net=a[:3];t=a[3] if len(a)>3 else 'passive'
   u=x-30 if side==1 else x+w+30;v=y+i*step
   direct=net.startswith('*');net=net.strip('*')
   pin(c,n,name,u,v,side*30,0,net,True,t)
   if net and not direct:lead(net,u,v,'L' if side==1 else 'R',30)
 return c
def passive(r,v,x,y,n1,n2,vert=False,dn=False,kind=None,flip=False):
 k=kind or r[0];c=part(r,x,y,v,k,dn)
 def q(u,t=0):return (x+t,y+u) if vert else (x+u,y+t)
 def draw(*pts):path(c,*[q(*pt) for pt in pts])
 a=15
 if k=='R':draw((-15,-6),(15,-6),(15,6),(-15,6),(-15,-6))
 elif k=='C':
  a=4
  for i in [-4,4]:draw((i,-13),(i,13))
 elif k=='L':
  a=20
  draw(*[(i,-round(10*abs(math.sin(i*math.pi/10)),2)) for i in range(-20,21)])
 elif k=='SJ':
  a=10
  for i in (-10,10):circle(c,*q(i),5)
  draw((-10,0),(6,-8))
 elif k in ['D','TVS']:
  a=12
  draw((-12,-11),(-12,11))
  if k=='D':
   draw((-12,0),(12,-11),(12,11),(-12,0));draw((-8,-11),(-12,-11),(-12,11),(-16,11))
  else:
   draw((-12,-10),(-12,10),(0,0),(-12,-10)); draw((12,-10),(12,10),(0,0),(12,-10));draw((0,-10),(0,10))
 else:raise ValueError(k)
 for i,net in [(-1,n1),(1,n2)]:
  pin(c,1 if i<0 else 2,('K' if i<0 else 'A') if k=='D' else str(1 if i<0 else 2),*q(i*40),0 if vert else -i*(40-a),-i*(40-a) if vert else 0,net,False)
 if vert:fields(c,x+(-19 if flip else 19),y-9,'end' if flip else 'start')
 else:fields(c,x,y-43,'middle')
 if dn:
  draw((-17,-12),(17,12));draw((17,-12),(-17,12))
 return c
def v(r,val,x,y,a,b,**kw):return passive(r,val,x,y,a,b,True,**kw)
def series(r,val,x,y,a,b,**kw):
 passive(r,val,x,y,a,b,**kw);lead(a,x-40,y,'L');lead(b,x+40,y)
def shunt(r,val,x,y,a,b='GND',**kw):
 v(r,val,x,y,a,b,**kw);lead(a,x,y-40,'L',20);lead(b,x,y+40,'L',20)
def tp(r,x,y,net,d='R',board='PCB-A'):
 c=part(r,x,y,net,'tp',board=board);sg=1 if d=='R' else -1
 pin(c,'1','PAD',x,y,0,-10,net,False);circle(c,x,y-15,5)
 fields(c,x+12*sg,y-27,'start' if d=='R' else 'end');c['txt'].pop()
def test(r,x,y,net):
 tp(r,x,y,net);lead(net,x,y,'L',30)
def bank(net,y,ls,end='GND',height=120):
 xs=[l[0] for l in ls];a=xs[0];b=xs[-1]
 for x,r,val,*k in ls:
  v(r,val,x,y+height//2,net,end,kind=k[0] if k else None)
  wire(net,(x,y),(x,y+height//2-40));wire(end,(x,y+height//2+40),(x,y+height))
 wire(net,(a-30,y),(b,y));wire(end,(a-30,y+height),(b,y+height));lab(net,a-30,y,'L');lab(end,a-30,y+height,'L')
def div(x,y,rs,vals,vin,mid,cap=None):
 v(rs[0],vals[0],x,y-60,vin,mid);v(rs[1],vals[1],x,y+60,mid,'GND')
 lead(vin,x,y-100,'L',20);lead('GND',x,y+100,'L',20)
 wire(mid,(x,y-20),(x,y+20));lead(mid,x,y,'L',20)
 if cap:
  v(*cap,x+110,y+60,mid,'GND');wire(mid,(x,y),(x+110,y),(x+110,y+20));wire('GND',(x,y+100),(x+110,y+100))
page('受电与输入保护','USB-C  /  INPUT','J301  →  U301  →  SYS_5V     |     5 V 受电 · USB FS · 无 PD','CC 检测须校准并验证上电前注入。上舱仅在识别 3 A 档且母线、功耗均合格后开启。')
zone(20,100,430,425,'01A   Type-C 受电端','数据脚接图 05，SBU 悬空，外壳就近接地。')
ic('J301',160,230,150,['A4B9:VBUS:*VBUS_RAW','B4A9:VBUS:*VBUS_RAW','A5:CC1:CC1','B5:CC2:CC2','A6:D+:USB_DP','A7:D-:USB_DM','B6:D+:USB_DP','B7:D-:USB_DM'],['A1B12:GND:*GND','B1A12:GND:*GND','1:SH1:*GND','2:SH2:*GND','3:SH3:*GND','4:SH4:*GND','A8:SBU1:','B8:SBU2:'])
for x,t,n,end in [(130,110,'VBUS_RAW',260),(340,370,'GND',380)]:
 for yy in range(230,end+1,30):wire(n,(x,yy),(t,yy))
 wire(n,(t,230),(t,end));lab(n,t,230,'L' if x==130 else 'R')
note(60,495,'C165948    /    焊脚 1–4 均接 GND',13)
zone(465,100,1015,425,'01B   宽压前级与锁存保护','D302 仅用于瞬态防护。U301 实现过压切断、反向阻断与过流保护，3 脚和 10 脚悬空。')
ic('U301',750,220,180,['5:IN:*VBUS_RAW:power_in','1:EN/UVLO:UV_SET','2:OVLO:OV_SET','3:AUXOFF:','10:ITIMER:'],['6:OUT:*SYS_5V:power_out','4:FLT_N:IN_FLT_N:open_collector','7:DVDT:DVDT','9:ILM:ILM','8:GND:GND:power_in'],40)
wire('VBUS_RAW',(590,220),(720,220));lab('VBUS_RAW',590,220,'L');tp('TP301',620,220,'VBUS_RAW')
wire('SYS_5V',(960,220),(1100,220));tp('TP302',1090,220,'SYS_5V','L');lab('SYS_5V',1100,220)
shunt('R309','10k',1200,300,'3V3','IN_FLT_N')
test('TP303',1360,340,'IN_FLT_N')
bank('VBUS_RAW',410,[(620,'D302','SMAJ12A','D'),(750,'C301','1u'),(850,'C302','100n')],height=100)
shunt('C303','2n2',1120,460,'DVDT');shunt('R310','1k33',1320,460,'ILM')
zone(20,540,940,402,'01C   双路 Rd 与电源采样','CC1、CC2 各自独立。GPIO1 / GPIO2 读数乘 2，GPIO7 读数乘 3。每路 ADC 独立滤波。')
for i,y in enumerate([660,835]):
 n='CC'+str(i+1);sense=n+'_SENSE'
 wire(n,(110,y),(390,y));lab(n,110,y,'L')
 for x,r,val,k in [(140,['D301','D303'][i],'ESD','TVS'),(270,'R'+str(301+i),'5k1','R')]:
  v(r,val,x,y+50,n,'GND',kind=k);wire(n,(x,y),(x,y+10));wire('GND',(x,y+90),(x,y+100))
 wire('GND',(110,y+100),(610,y+100));lab('GND',110,y+100,'L')
 passive('R'+str(311+2*i),'100k',430,y,n,sense);wire(sense,(470,y),(660,y));lab(sense,660,y)
 for x,r,val in [(510,'R'+str(312+2*i),'100k'),(610,'C'+str(304+i),'10n')]:
  v(r,val,x,y+50,sense,'GND');wire(sense,(x,y),(x,y+10));wire('GND',(x,y+90),(x,y+100))
div(785,780,('R315','R316'),('20k','10k'),'SYS_5V','SYS_5V_SENSE',('C306','100n'))
zone(975,540,505,402,'01D   欠压与过压分压','两组电阻均取 0.1% 精度。典型门限须台架复核。')
div(1100,750,('R305','R306'),('26k7','10k'),'VBUS_RAW','UV_SET')
div(1350,750,('R307','R308'),('36k5','10k'),'VBUS_RAW','OV_SET')
note(1010,897,'欠压开启   4.40 V');note(1260,897,'过压关断   5.58 V')

page('稳压与三模式主控','BUCK  /  MCU','SYS_5V → 3V3_REG → 3V3     |     ESP32-S3-WROOM-1-N8','SJ301、SJ201 装配时焊通。断开 SJ201 后测降压输出。USB / BLE 调试，串口仅供首烧与失效恢复。')
zone(20,100,1460,285,'02A   同步降压与反馈','反馈点取自 SJ201 前端。C403 仅跨 BST 与 SW。输出标称 3.328 V，额定工作点以实测为准。')
ic('U401',500,230,150,['3:VIN:*BUCK_IN:power_in','5:EN:BUCK_EN','1:GND:GND:power_in'],['6:BST:*BST','2:SW:*SW','4:FB:FB'],50)
passive('SJ301','BRIDGE',170,230,'SYS_5V','BUCK_IN',kind='SJ');lead('SYS_5V',130,230,'L',20)
wire('BUCK_IN',(210,230),(470,230));lab('BUCK_IN',340,230)
for x,r,val in [(220,'C401','10u'),(300,'C402','100n')]:
 v(r,val,x,290,'BUCK_IN','GND');wire('BUCK_IN',(x,230),(x,250));wire('GND',(x,330),(x,350))
wire('GND',(190,350),(300,350));lab('GND',190,350,'L')
passive('C403','100n',790,230,'BST','SW');wire('BST',(680,230),(750,230));wire('SW',(830,230),(850,230),(850,280));wire('SW',(680,280),(900,280))
passive('L401','2u2 H',940,280,'SW','3V3_REG')
wire('3V3_REG',(980,280),(1300,280));lab('3V3_REG',1050,280)
passive('SJ201','BRIDGE',1340,280,'3V3_REG','3V3',kind='SJ');lead('3V3',1380,280)
for x,r in [(1010,'C404'),(1130,'C405')]:
 v(r,'22u',x,330,'3V3_REG','GND');wire('3V3_REG',(x,280),(x,290))
wire('GND',(980,370),(1130,370));lab('GND',980,370,'L')
passive('R401','31k6',1150,210,'FB','3V3_REG');wire('3V3_REG',(1190,210),(1240,210),(1240,280))
passive('R402','10k',990,210,'GND','FB');lead('GND',950,210,'L',20);wire('FB',(1030,210),(1110,210));lab('FB',1070,210)
test('TP401',1370,200,'BUCK_EN');test('TP402',1370,350,'3V3_REG')
zone(20,400,645,545,'02B   ESP32-S3 最小系统','U201 天线端净空按乐鑫模组要求。GPIO19 / 20 接图 05。')
names='GND 3V3 EN IO4 IO5 IO6 IO7 IO15 IO16 IO17 IO18 IO8 IO19 IO20 IO3 IO46 IO9 IO10 IO11 IO12 IO13 IO14 IO21 IO47 IO48 IO45 IO0 IO35 IO36 IO37 IO38 IO39 IO40 IO41 IO42 RXD0 TXD0 IO2 IO1 GND EPAD'.split()
nets={1:'GND',2:'3V3',3:'MCU_EN',4:'PDM_CLK_SRC',5:'PDM_RX',7:'SYS_5V_SENSE',9:'RS485_DIR',10:'U1TXD',11:'U1RXD',12:'SENSOR_SDA',13:'MCU_DM',14:'MCU_DP',16:'STRAP46',17:'SENSOR_SCL',18:'IMU_INT1',19:'ENUM_DRV',20:'EXT_EN',21:'EXT_FAULT_N',26:'STRAP45',27:'BOOT',36:'U0RXD',37:'U0TXD',38:'CC2_SENSE',39:'CC1_SENSE',40:'GND',41:'GND'}
def mlist(ns):
 res=[]
 for n in ns:
  typ='power_in' if n in (1,2,40,41) else 'input' if n in (3,5,7,11,18,21,36,38,39) else 'output' if n in (4,9,10,19,20,37) else 'bidirectional'
  res.append(f'{n}:{names[n-1]}:{nets.get(n,"")}:{typ}')
 return res
ic('U201',230,510,220,mlist([2,3,27,16,26,37,36,39,38,7,4,5,12,17,18,19,20,21,9,10,11]),mlist([1,40,41,6,8,13,14,15,22,23,24,25,28,29,30,31,32,33,34,35]),20)
zone(680,400,800,305,'02C   上电、复位与绑定位','C201 与 C202 紧贴模组。R203、R204 仅预留，默认不贴。EN 与 BOOT 由工装开漏拉低。')
bank('3V3',510,[(770,'C201','10u'),(860,'C202','100n')])
div(1040,590,('R201','C203'),('10k','1u'),'3V3','MCU_EN')
shunt('R202','10k',1180,550,'3V3','BOOT')
shunt('R203','10k DNP',1350,520,'STRAP46',dn=True);shunt('R204','10k DNP',1350,640,'STRAP45',dn=True)
note(720,674,'UART0 工装须使用 3.3 V 电平，禁止反供电。',13)
zone(680,720,800,225,'02D   UART0 烧录与恢复  /  J201','1×6 直列，间距 2.54 mm，成品孔 Ø1.00 mm。默认空孔。3V3 仅作参考，禁止反供电。')
passive('R205','499R',830,840,'U0TXD','TX0_PAD');lead('U0TXD',790,840,'L',20)
lead('TX0_PAD',870,840,'R',40)
j=ic('J201',1130,835,170,['1:GND:GND','2:3V3 REF:3V3','3:TX0:TX0_PAD'],['4:RX0:U0RXD','5:BOOT:BOOT','6:EN:MCU_EN'],36,'UART0  1x6  P2.54  DNP')
fields(j,1130,785)
j['dn']=True;j['pkg']='1x06 P2.54 PTH D1.00 Pad1.80'
note(705,898,'工装 RX 接 3 脚，TX 接 4 脚。',13)
note(705,920,'BOOT、EN 仅开漏拉低或释放。',13)
page('环境与运动传感器','SENSORS  /  PDM','I2C   100 kHz 起调     |     PDM   2.048 MHz     |     3.3 V 逻辑','环境光侧窗、温湿度气道和麦克风声孔分别布置。先比较裸板与合壳，再连接有风机的专业舱。')
zone(20,100,735,375,'03A   温湿度与 I²C 上拉','U51 地址 0x38。上拉全总线只装一组。R53 首板为 0 Ω，温湿度区与发热器件隔离。')
ic('U51',210,220,130,['2:VDD:V_AHT:power_in','5:GND:GND:power_in','1:NC:'],['3:SCL:SENSOR_SCL:input','4:SDA:SENSOR_SDA:bidirectional','6:NC:'],40)
passive('R53','0R',170,370,'3V3','V_AHT');lead('3V3',130,370,'L',30);wire('V_AHT',(210,370),(300,370));lab('V_AHT',300,370)
v('C51','10u',260,410,'V_AHT','GND');lead('GND',260,450,'L',30)
for x,r,n,i in [(570,'R51','SENSOR_SDA','TP51'),(670,'R52','SENSOR_SCL','TP52')]:
 v(r,'4k7',x,240,'3V3',n);wire(n,(x,280),(x,360 if x==570 else 430));y=360 if x==570 else 430
 wire(n,(x,y),(x+30,y));lead(n,x,y,'L',20);tp(i,x+30,y,n)
wire('3V3',(550,200),(670,200));lab('3V3',550,200,'L')
zone(770,100,710,375,'03B   侧视环境照度','U52 地址 0x10。选侧视 -TR，合壳后检查窗口视场及堆叠阴影。')
ic('U52',970,250,160,['2:VDD:3V3:power_in','3:GND:GND:power_in'],['1:SCL:SENSOR_SCL:input','4:SDA:SENSOR_SDA:bidirectional'],60)
shunt('C52','100n',1370,280,'3V3')
note(820,383,'初始增益 1/8，积分 100 ms。切换量程后丢弃过渡帧。')
note(820,417,'光量程与窗口透射率需整机校准，禁止用照度读数推算色温。')
zone(20,490,735,455,'03C   六轴惯性测量','U53 地址 0x6A。CS 接高，SA0 接低，SDx / SCx 固定接地。INT1 接 GPIO10。')
ic('U53',230,620,200,['5:VDDIO:3V3:power_in','8:VDD:3V3:power_in','12:CS:3V3','1:SA0:GND','2:SDx:GND','3:SCx:GND','6:GND:GND:power_in','7:GND:GND:power_in'],['13:SCL:SENSOR_SCL:input','14:SDA:SENSOR_SDA:bidirectional','4:INT1:IMU_INT1:output','9:INT2:','10:NC:','11:NC:'])
bank('3V3',820,[(530,'C53','100n'),(640,'C54','100n')],height=100)
note(60,908,'C53 靠近脚 5，C54 靠近脚 8。禁用螺柱压紧区。',13)
zone(770,490,710,455,'03D   单声道数字麦克风','R63 放在主控端，R64 放在 MIC61 端。L/R 接地，底部进声，严禁堵孔和水洗。')
ic('MIC61',970,620,150,['5:VDD:V_MIC:power_in','2:L/R:MIC_LR','3:GND:GND:power_in'],['4:CLK:*MIC_CLK:input','1:DATA:*MIC_DATA:output'],60)
for y,r,a,b,i in [(620,'R63','MIC_CLK','PDM_CLK_SRC','TP61'),(680,'R64','MIC_DATA','PDM_RX','TP62')]:
 wire(a,(1150,y),(1280,y));lab(a,1170,y);tp(i,1250,y,a,'L')
 passive(r,'22R',1320,y,a,b);lead(b,1360,y,'R',10)
series('R61','100R',900,850,'3V3','V_MIC')
shunt('C61','100n',1080,840,'V_MIC');shunt('D61','DNP',1220,840,'V_MIC',kind='TVS',dn=True);shunt('R62','0R',1380,840,'MIC_LR')
note(805,922,'I²S0 PDM RX   /   PCM 32 kHz，16 bit。未校准仅报告 dBFS。',13)

page('扩展总线与五触点','RS-485  /  STACK','半双工 115200 bit/s     |     五线单链     |     上舱 0.80 A 持续 / 0.95 A 峰值预算','断电装卸。端接仅保留底座与末端两处。故障后撤销 ENUM、DE 和 EXT_EN，核查短路后由授权客户端清除锁存。')
zone(20,100,920,440,'04A   RS-485 半双工与端接','U701 上电接收，方向线硬件下拉。D701 贴近触点。SJ701 装配时焊通，R701 为 120 Ω / 0.25 W。')
ic('U701',420,220,140,['4:D:*RS_D:input','1:R:*RS_R:output','2:RE_N:*RS485_DIR:input','3:DE:*RS485_DIR:input'],['6:A:RS485_A','7:B:RS485_B','8:VCC:3V3:power_in','5:GND:GND:power_in'],60)
for y,r,a,b in [(220,'R702','U1TXD','RS_D'),(280,'R704','U1RXD','RS_R')]:
 passive(r,'33R',180,y,a,b);lead(a,140,y,'L');wire(b,(220,y),(390,y));lab(b,270,y)
wire('RS485_DIR',(390,340),(340,340),(340,400),(390,400));lead('RS485_DIR',340,340,'L',40)
shunt('R706','10k',320,450,'RS485_DIR')
shunt('R703','10k',130,360,'3V3','RS_D')
shunt('R705','10k',130,480,'3V3','U1RXD')
bank('3V3',440,[(490,'C701','100n'),(590,'C702','1u')],height=90)
shunt('R701','120R',820,230,'RS485_A','TERM')
shunt('SJ701','BRIDGE',820,350,'TERM','RS485_B',kind='SJ')
ic('D701',780,470,80,['1:IO1:RS485_A','2:IO2:RS485_B'],['3:GND:GND'],30,'SM712')
zone(955,100,525,440,'04B   逐层枚举与触点板','GPIO11 经限流电阻至第一层。各舱单独再生 ENUM。')
passive('R707','1k',1120,220,'ENUM_DRV','ENUM_OUT');lead('ENUM_DRV',1080,220,'L',20)
wire('ENUM_OUT',(1160,220),(1380,220));lab('ENUM_OUT',1380,220)
for x,r,val,k in [(1220,'R708','47k','R'),(1350,'D702','ESD','TVS')]:
 v(r,val,x,270,'ENUM_OUT','GND',kind=k);wire('ENUM_OUT',(x,220),(x,230))
wire('GND',(1180,310),(1350,310));lab('GND',1180,310,'L')
# Each PCB is treated as a distinct harness endpoint; system wires model the fitted cable.
link=['EXT_5V','GND','RS485_A','RS485_B','ENUM_OUT']
note(990,355,'PCB-A  焊接线束',13);note(1270,355,'PCB-B  顶针',13)
for i,n in enumerate(link):
 y=390+30*i
 for r,x,s,b in [('WA'+str(i+1),1080,1,'PCB-A'),('WB'+str(i+1),1260,-1,'PCB-B'),('J'+str(701+i),1410,1,'PCB-B')]:
  c=part(r,x,y,'PAD' if r[0]=='W' else 'POGO','pad',board=b)
  pin(c,1,'PAD',x,y,s*10,0,n,False);circle(c,x+s*15,y,5)
  fields(c,x+s*28,y-6,'start' if s==1 else 'end');c['txt'].pop()
 wire(n,(990,y),(1080,y));lab(n,990,y);wire(n,(1260,y),(1410,y));lab(n,1290,y)
zone(20,555,1460,390,'04C   上舱受控电源','SJ302 装配时焊通。U801 选高有效、故障锁断的 -1 型。R801 设置约 1.09 A 典型动作点。实际可带负载还要校核末端压降。')
ic('U801',610,700,170,['1:IN:*EXT_IN:power_in','3:EN:EXT_EN:input','2:GND:GND:power_in'],['6:OUT:*EXT_5V:power_out','4:FAULT_N:EXT_FAULT_N:open_collector','5:ILIM:ILIM'],60)
passive('SJ302','BRIDGE',190,700,'SYS_5V','EXT_IN',kind='SJ');lead('SYS_5V',150,700,'L')
wire('EXT_IN',(230,700),(580,700));lab('EXT_IN',260,700)
for x,r,val in [(340,'C801','100n'),(440,'C802','1u')]:
 v(r,val,x,770,'EXT_IN','GND');wire('EXT_IN',(x,700),(x,730));wire('GND',(x,810),(x,830))
wire('GND',(310,830),(440,830));lab('GND',310,830,'L')
shunt('R802','10k',170,820,'EXT_EN')
shunt('R801','23k7',960,870,'ILIM')
wire('EXT_5V',(810,700),(1380,700));lab('EXT_5V',1380,700);tp('TP801',1300,700,'EXT_5V')
for x,r,val,k in [(1120,'C803','10u','C'),(1230,'R804','10k','R'),(1350,'D801','ESD','TVS')]:
 v(r,val,x,770,'EXT_5V','GND',kind=k);wire('EXT_5V',(x,700),(x,730));wire('GND',(x,810),(x,830))
wire('GND',(1090,830),(1350,830));lab('GND',1090,830,'L')
shunt('R803','10k',620,890,'3V3','EXT_FAULT_N')
test('TP802',410,900,'EXT_EN');test('TP803',1270,900,'EXT_FAULT_N')


page('USB 全速设备接口','USB  /  DEVICE','USB-C → 双路 ESD → 33 Ω → ESP32-S3     |     D+ 接 GPIO20，D− 接 GPIO19','无 PD。上电前确认电源能力。连接电脑前验证冷启动及挂起功耗，禁止并接两个电源。')
zone(20,100,1460,390,'05A   USB 2.0 Full Speed','J301 座旁合并 A6 / B6 与 A7 / B7。D304 靠近连接器，R317、R318 靠近 U201。')
ic('D304',380,260,210,['1:I/O1:USB_DP','2:GND:GND','3:I/O2:USB_DM'],['6:I/O1:*USB_DP','5:VBUS:SYS_5V','4:I/O2:*USB_DM'],70)
for y,r,a,b,io in [(260,'R317','USB_DP','MCU_DP','U201.14   /   GPIO20'),(400,'R318','USB_DM','MCU_DM','U201.13   /   GPIO19')]:
 wire(a,(620,y),(880,y));lab(a,700,y);passive(r,'33R',920,y,a,b);lead(b,960,y,'R',80);note(1190,y,io,16)
note(90,260,'J301   A6 + B6',15);note(90,400,'J301   A7 + B7',15)
zone(20,515,720,425,'05B   布局与供电','USB 数据与电源能力分别判定。')
zone(760,515,720,425,'05C   样机验证','同一 U201 集成 2.4 GHz Wi-Fi 与 BLE，USB 不另占 UART0。')
for col,lines in [(60,['D304 引脚 1 / 6 和 3 / 4 分别同网，按流通式走线。','D304.5 接过压保护后的 SYS_5V，D304.2 就近接地。','差分阻抗目标 90 Ω，保持连续参考地，避开天线与开关节点。','R317、R318 由实测确定最终阻值，初值 33 Ω。','CC 未明确宣告 3 A 时，禁止启动上舱。']),(800,['首烧与失效恢复使用 J201，使用 3.3 V 工装。','先验证空载 USB 两种插向的枚举、挂起与唤醒。','复测欠压、掉电、拔线和反灌。核查断电后数据线注入。','记录 BLE 及 Wi-Fi 并发时的电源跌落与温升。','仅在限流电源下验证短路锁断、末端压降与温升。'])]:
 for j,t in enumerate(lines):note(col,622+j*63,t,15)
# Electrical integrity: split every wire on pins, T junctions and labels.
def between(a,b,z):
 return all(min(i,j)<=k<=max(i,j) for i,j,k in zip(a,b,z))
def validate():
 assert set(parts)<=items.keys() and len(parts)==87
 pins=defaultdict(list);pt=defaultdict(set);degree=collections.Counter();graph=defaultdict(set)
 for i,x,y,r,n,name,net in pinlist:
  pt[(i,x,y)].add(net)
  if net:pins[net].append(f'{r}.{n}')
 for i,n,x,y,d in labels:pt[(i,x,y)].add(n)
 for i,n,a,b in W:
  for x,y in (a,b):pt[(i,x,y)].add(n)
 for z,t in pt.items():assert len(t)==1,('collision',z,t)
 segs=[]
 for i,n,a,b in W:
  sub=sorted([(u,v) for j,u,v in pt if j==i and between(a,b,(u,v))])
  for x,y in sub:assert pt[i,x,y]=={n},('overlap',i,n,x,y,pt[i,x,y])
  for x,y in zip(sub,sub[1:]):
   assert (i,n,x,y) not in segs,(n,x,y)
   segs.append((i,n,x,y))
   for u,v in ((x,y),(y,x)):degree[i,*u]+=1;graph[i,*u].add((i,*v))
 W[:]=segs
 for i,n,x,y,d in labels:
  assert degree[i,x,y],(n,x,y)
  graph[i,x,y].add(n);graph[n].add((i,x,y))
 for z,d in degree.items():
  count=sum((i,x,y)==z for i,x,y,*_ in pinlist)
  if d+count>=3:junctions.append(z)
  if d==1 and not count:assert z in [(i,x,y) for i,n,x,y,o in labels],('stub',z)
 for n,ls in pins.items():
  assert len(ls)>=2,(n,ls)
  nodes=[(i,x,y) for i,x,y,_,_,_,s in pinlist if s==n]
  q=[nodes[0]];seen=set()
  while q:
   k=q.pop()
   if k not in seen:seen.add(k);q.extend(graph[k])
  assert set(nodes)<=seen,('open',n,ls,set(nodes)-seen)
  assert not {k for k in seen if isinstance(k,str) and k!=n},n
  # Explicit net names even on short local connections
  if n not in seen:
   i,x,y=nodes[0];lab(n,x+0,y,'R')
 for c in items.values():assert len(set(z[0] for z in c['pins']))==len(c['pins'])
 assert len(items['U201']['pins'])==41
 return pins
# Keep point-to-point switching nets named, without obstructing pins
labels.extend([(1,'SW',740,280,'R'),(1,'BST',690,230,'R')])
pins=validate()
def csvout(name,rows):
 with (root/name).open('w',encoding='utf-8-sig',newline='') as f:csv.writer(f).writerows(rows)
csvout('PinMap.csv',[['Sheet','PCB','Ref','Pad','Function','Net','MPN','LCSC','Fit']]+[[p+1,items[r]['b'],r,n,nm,net or 'NC',items[r]['mp'],items[r]['lc'],'DNP' if items[r]['dn'] else 'YES' if r in parts else 'PCB'] for p,x,y,r,n,nm,net in pinlist])
csvout('Netlist.csv',[['Net','Endpoints','Ref.Pin']]+[[n,len(v),' '.join(v)] for n,v in sorted(pins.items())])
def tint(n):
 return '#667488' if n=='GND' else '#AC5125' if n in '3V3 3V3_REG SYS_5V VBUS_RAW EXT_5V EXT_IN BUCK_IN V_MIC V_AHT'.split() else '#006966'
ink='#142D46';blue='#1A507E';grey='#49647A';teal='#007471';red='#B54822'
def render():
 from reportlab.pdfgen import canvas
 from reportlab.lib.pagesizes import A3,landscape
 from reportlab.pdfbase import pdfmetrics
 from reportlab.pdfbase.ttfonts import TTFont
 from reportlab.lib.colors import HexColor
 for f in ('msyh','msyhbd'):pdfmetrics.registerFont(TTFont(f,'C:/Windows/Fonts/'+f+'.ttc'))
 ww,hh=landscape(A3);s=ww/1540
 (root/'output/pdf').mkdir(parents=True,exist_ok=True)
 out=canvas.Canvas(str(root/'output/pdf/ENV02-CORE-SCH.pdf'),pagesize=(ww,hh))
 out.setTitle('ENV-02 CORE  |  A0.4  |  Electrical schematic')
 def txt(x,y,t,z=13,col=ink,a='start',bold=False):
  out.setFillColor(HexColor(col));out.setFont('msyhbd' if bold else 'msyh',z)
  {'start':out.drawString,'end':out.drawRightString,'middle':out.drawCentredString}[a](x,-y-z*.38,t)
 def line(pts,col=ink,w=1.6):
  out.setStrokeColor(HexColor(col));out.setLineWidth(w);path=out.beginPath();path.moveTo(pts[0][0],-pts[0][1])
  for x,y in pts[1:]:path.lineTo(x,-y)
  out.drawPath(path)
 def rect(x,y,w,h,fill,border=None):
  out.setFillColor(HexColor(fill));out.setStrokeColor(HexColor(border or fill));out.setLineWidth(1)
  out.rect(x,-y-h,w,h,fill=1,stroke=int(bool(border)))
 for p,(title,en,desc,foot) in enumerate(pages):
  out.bookmarkPage(str(p));out.addOutlineEntry(title,str(p));out.translate(20*s,hh-(hh-1000*s)/2);out.scale(s,s);out.setLineJoin(1)
  rect(20,10,8,65,teal);txt(50,28,f'0{p+1}   /   {title}',29,ink,bold=True);txt(51,64,desc,15,grey)
  txt(1480,28,'ENV–02    CORE    /    A0.4',19,ink,'end',True);txt(1480,64,en+'     •     SCHEMATIC     /     EVT-A',14,teal,'end',True)
  for i,x,y,w,h,t,d in boxes:
   if i!=p:continue
   rect(x,y,w,h,'#FFFFFF','#BBCED8');rect(x+1,y+1,w-2,53,'#EDF4F6')
   txt(x+16,y+16,t,16,teal,bold=True);txt(x+16,y+39,d,12.5,grey)
  for i,n,a,b in W:
   if i==p:line([a,b],tint(n),1.55)
  for i,n,x,y,d in labels:
   if i==p:txt(x+(-2 if d=='L' else 2),y-7,n,12.3,tint(n),'end' if d=='L' else 'start',True)
  for i,x,y in junctions:
   if i==p:out.setFillColor(HexColor(ink));out.circle(x,-y,3.2,fill=1,stroke=0)
  for i,x,y in nc:
   if i==p:
    for v in (-5,5):line([(x-5,y-v),(x+5,y+v)],red,1.3)
  for c in items.values():
   if c['p']!=p:continue
   if c['kind']=='ic':
    a,b,c1,*_=c['lines'][0];rect(*a,b[0]-a[0],c1[1]-a[1],'#F5F9FF')
   for pts in c['lines']:line(pts,grey if c['dn'] else blue,2 if c['kind']!='ic' else 1.7)
   for n,name,x,y,dx,dy,net,vis,typ in c['pins']:
    line([(x,y),(x+dx,y+dy)],blue)
    if vis:
     sign=1 if dx>0 else -1
     txt(x+dx+sign*10,y,name,12.5,ink,'start' if dx>0 else 'end')
     txt(x+dx/2,y-8,n,8 if len(n)>3 else 10.8,blue,'middle',True)
   for j,(x,y,a,t) in enumerate(c['txt']):txt(x,y,t,13 if not j else 12.3,ink if not j else red if c['dn'] else grey,a,not j)
  for i,x,y,t,z in notes:
   if i==p:txt(x,y,t,z,grey)
  line([(20,962),(1480,962)],'#BACBD3',1)
  txt(20,982,foot,13,grey);txt(1480,982,f'样机评审图   /   同名网络互连      {p+1}   /   5',13,teal,'end',True)
  out.showPage()
 out.save()
render()
# Five regions share a single electrical sheet. Labels are sheet-local.
def world(i,x,y):return (80+1510*(i%3)+x,70+1060*(i//3)+y)
def annotation():
 for i,(t,en,d,f) in enumerate(pages):
  yield i,20,40,'ENV-02   /   A0.4    •    0'+str(i+1)+'    '+t+'     /     '+en,21
  yield i,20,74,d,12
  yield i,20,975,f,12
 for i,x,y,w,h,t,d in boxes:
  yield i,x+12,y+20,t,14
  yield i,x+12,y+40,d,10
 for i,x,y,t,z in notes:yield i,x,y,t,11
def kicad():
 counter=itertools.count()
 def uid():return str(uuid.uuid5(uuid.NAMESPACE_URL,'env-02/a04/sch/'+str(next(counter))))
 def mm(n):return str(round(n*.254,5))
 def xy(x,y):return f'{mm(x)} {mm(y)}'
 def quote(s):return json.dumps(s,ensure_ascii=False)
 def fx(z=9,a='middle',hide=False):
  j={'middle':'','start':' (justify left)','end':' (justify right)'}[a]
  return f'(effects (font (size {xy(z,z)})){j}'+(' hide' if hide else '')+')'
 def prop(k,t,x,y,a='middle',hide=False,z=9):
  return f'(property "{k}" {quote(t)} (at {xy(x,y)} 0) {fx(z,a,hide)})'
 rid=uid()
 s=['(kicad_sch (version 20230121) (generator eeschema)',f'(uuid {rid})','(paper "A0")','(title_block (title "ENV-02 CORE / USB BLE WIFI / SENSOR BASE") (rev "A0.4 EVT-A") (comment 1 "SCHEMATIC REVIEW ONLY - verify footprints before layout"))','(lib_symbols']
 inst=[];stroke='(stroke (width 0.32) (type default))'
 for r,c in items.items():
  i,x,y=c['p'],c['x'],c['y'];name='S_'+r;lib='ENV02:'+name
  pre=re.match('[A-Z]+',r).group();show=c['kind']=='ic'
  s.append(f'(symbol "{lib}" (pin_names (offset 1.5)) (in_bom yes) (on_board yes)' if show else f'(symbol "{lib}" (pin_numbers hide) (pin_names (offset 0) hide) (in_bom yes) (on_board yes)')
  s.extend([prop('Reference',pre,0,60),prop('Value',name,0,45),prop('Footprint','',0,0,hide=True),prop('Datasheet','',0,0,hide=True)])
  s.append(f'(symbol "{name}_0_1"')
  for pts in c['lines']:
   coords=' '.join('(xy '+xy(u-x,y-v)+')' for u,v in pts)
   s.append(f'(polyline (pts {coords}) {stroke} (fill (type none)))')
  s.append(f')(symbol "{name}_1_1"')
  X,Y=world(i,x,y)
  inst.append(f'(symbol (lib_id "{lib}") (at {xy(X,Y)} 0) (unit 1) (in_bom {"yes" if r in parts else "no"}) (on_board yes) (dnp {"yes" if c["dn"] else "no"}) (uuid {uid()})')
  for j,key in enumerate(['Reference','Value']):
   if j<len(c['txt']):
    u,v,a,t=c['txt'][j];inst.append(prop(key,t,*world(i,u,v),a,z=9 if not j else 8))
   else:inst.append(prop(key,c['v'],X,Y,hide=True))
  for k,t in [('Footprint',''),('Datasheet','https://www.lcsc.com/product-detail/'+c['lc']+'.html' if c['lc'] else ''),('MPN',c['mp']),('LCSC',c['lc']),('PackageHint',c['pkg']),('Board',c['b'])]:
   inst.append(prop(k,t,X,Y,hide=True))
  for n,nm,u,v,dx,dy,net,vis,typ in c['pins']:
   angle=0 if dx>0 else 180 if dx<0 else 90 if dy<0 else 270
   s.append(f'(pin {typ} line (at {xy(u-x,y-v)} {angle}) (length {mm(abs(dx)+abs(dy))}) (name {quote(nm)} {fx(8)}) (number "{n}" {fx(5 if len(n)>3 else 7)}))')
   inst.append(f'(pin "{n}" (uuid {uid()}))')
  s.append('))');inst.append(f'(instances (project "ENV02" (path "/{rid}" (reference "{r}") (unit 1)))))')
 s.append(')')
 def pos(i,x,y):return xy(*world(i,x,y))
 for i,n,a,b in W:s.append(f'(wire (pts (xy {pos(i,*a)}) (xy {pos(i,*b)})) (stroke (width 0) (type default)) (uuid {uid()}))')
 for i,x,y in junctions:s.append(f'(junction (at {pos(i,x,y)}) (diameter 0) (color 0 0 0 0) (uuid {uid()}))')
 for i,x,y in nc:s.append(f'(no_connect (at {pos(i,x,y)}) (uuid {uid()}))')
 for i,n,x,y,d in labels:
  s.append(f'(label "{n}" (at {pos(i,x,y)} {180 if d=="L" else 0}) (effects (font (size 2 2)) (justify {"right" if d=="L" else "left"} bottom)) (uuid {uid()}))')
 for i,x,y,w,h,t,d in boxes:
  s.append(f'(rectangle (start {pos(i,x,y)}) (end {pos(i,x+w,y+h)}) {stroke} (fill (type none)) (uuid {uid()}))')
 for i,x,y,t,z in annotation():s.append(f'(text {quote(t)} (at {pos(i,x,y)} 0) {fx(z*.72,"start")} (uuid {uid()}))')
 s+=inst+['(sheet_instances (path "/" (page "1")))',')']
 (root/'ENV02.kicad_sch').write_text('\n'.join(s),encoding='utf8')
 (root/'ENV02.kicad_pro').write_text(json.dumps({'meta':{'filename':'ENV02.kicad_pro','version':1},'sheets':[[rid,'Root']]},indent=2),encoding='utf8')
print('parts',len(parts),'symbols',len(items),'pads',len(pinlist),'nc',len(nc),'nets',len(pins),'wires',len(W),'junctions',len(junctions))
kicad()
def easy():
 ids=itertools.count(100)
 def g():return 'gge'+str(next(ids))
 def point(i,x,y):return ' '.join(map(str,world(i,x,y)))
 def poly(i,pts,col=blue):
  return 'PL~'+' '.join(point(i,*a) for a in pts)+f'~{col}~1.5~0~none~{g()}~0'
 def t(i,x,y,txt,size=9,typ='L',a='start',col=ink):
  X,Y=world(i,x,y)
  return f'T~{typ}~{X}~{Y+4}~0~{col}~Arial~{size}pt~~~~comment~{txt}~1~{a}~{g()}~0'
 obj={'head':{'docType':'1','editorVersion':'6.5.51','c_para':{},'x':'0','y':'0','hasIdFlag':True},'canvas':'CA~4800~2340~#FFFFFF~yes~#CCCCCC~10~4800~2340~line~10~pixel~5~0~0','shape':[],'BBox':{'x':0,'y':0,'width':4800,'height':2340},'colors':{}}
 shapes=obj['shape']
 for i,x,y,w,h,title,d in boxes:shapes.append(poly(i,[(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)],'#a1b7c6'))
 for i,x,y,txt,z in annotation():shapes.append(t(i,x,y,txt,round(z*.72),col=teal))
 for r,c in items.items():
  i=c['p'];x,y=world(i,c['x'],c['y'])
  a=chr(96).join(['package','','nameAlias','Value','Value',c['v'],'Manufacturer Part',c['mp'],'Supplier','LCSC' if c['lc'] else '','Supplier Part',c['lc'],'Board',c['b'],'PackageHint',c['pkg'],'Assembly','DNP' if c['dn'] else 'FIT' if r in parts else 'PCB','spicePre',re.match('[A-Z]+',r).group(),'spiceSymbolName','ENV02_'+r])
  lib=[f'LIB~{x}~{y}~{a}~~0~{g()}~~0~~~yes~yes']
  for j,(u,v,align,txt) in enumerate(c['txt']):lib.append(t(i,u,v,txt,9 if not j else 8,'N' if j else 'P',align))
  if len(c['txt'])<2:lib.append(t(i,c['x'],c['y'],c['v'],8,'N').replace('~1~start~','~0~start~'))
  for pts in c['lines']:lib.append(poly(i,pts))
  for n,nm,px,py,dx,dy,net,vis,typ in c['pins']:
   X,Y=world(i,px,py);rot=180 if dx>0 else 0 if dx<0 else 90 if dy>0 else 270
   seg=f'h {dx}' if dx else f'v {dy}';align='start' if dx>0 else 'end';o=1 if dx>0 else -1
   mode={'input':1,'output':2,'bidirectional':3,'power_in':4,'power_out':4}.get(typ,0)
   lib.append(f'P~show~{mode}~{n}~{X}~{Y}~{rot}~{g()}~0^^{X}~{Y}^^M {X} {Y} {seg}~{blue}^^{int(vis)}~{X+dx+o*8}~{Y+4}~0~{nm}~{align}~~8pt^^{int(vis)}~{X+dx/2}~{Y-3}~0~{n}~middle~~{5 if len(n)>3 else 7}pt^^0~{X+dx}~{Y+dy}^^0~M {X} {Y} h 0')
  shapes.append('#@$'.join(lib))
 for i,n,a,b in W:shapes.append(f'W~{point(i,*a)} {point(i,*b)}~{tint(n)}~1~0~none~{g()}~0')
 for i,n,x,y,d in labels:
  u,v=world(i,x,y);align='start' if d=='R' else 'end'
  shapes.append(f'N~{u}~{v}~0~{tint(n)}~{n}~{g()}~{align}~{u}~{v-3}~Arial~8pt~0')
 for i,x,y in junctions:
  u,v=world(i,x,y);shapes.append(f'J~{u}~{v}~2.5~{ink}~{g()}~0')
 for i,x,y in nc:
  u,v=world(i,x,y);shapes.append(f'O~{u}~{v}~{g()}~M{u-4},{v-4} L{u+4},{v+4} M{u+4},{v-4} L{u-4},{v+4}~{red}~0')
 (root/'ENV02-EasyEDA-Std.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding='utf8')
easy()

# BOM for PCB-A assembly only. Keep the spring contacts on PCB-B separate.
with file.open(encoding='utf-8-sig') as f: populated=list(csv.reader(f))[1:]
assert all(len(set(row[1].split(',')))==int(row[6]) and int(row[6])*2==int(row[7]) and int(row[6])*100==int(row[8]) for row in populated)
jlc=[['Comment','Designator','Footprint','LCSC Part #']]+[[r[2],r[1],r[4].split('-侧视')[0].split('-底进声')[0],r[3]] for r in populated if r[0]=='PCB-A']
assert len(jlc)==44 and {r for row in jlc[1:] for r in row[1].split(',')}=={r for r,c in parts.items() if c[3]=='PCB-A'}
csvout('PCB-A-BOM.csv',jlc)
