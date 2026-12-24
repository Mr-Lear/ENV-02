from board import *
from ezdxf.path import make_path
s=['''<svg xmlns="http://www.w3.org/2000/svg" width="297mm" height="210mm" viewBox="0 0 297 210">
<rect width="297" height="210" fill="white"/>
<style>text{font:3.2px "Microsoft YaHei",sans-serif;fill:#133744} .h{font-size:4px;font-weight:bold}.t{fill:#006f69;font-weight:bold}.s{font-size:2.65px}.o{fill:#ab5019;font-weight:bold}</style>
<rect x="8" y="8" width="281" height="15" rx="1" fill="#163945"/>
<text x="13" y="18" style="fill:white;font-size:5.2px;font-weight:bold">ENV-02　/　两板套合与线束走向</text>
<text x="283" y="17.5" text-anchor="end" style="fill:#daf0ee">M04　·　EVT 试摆　/　单位 mm</text>
<path d="M140 29V184 M10 188H287" stroke="#b7c6c8" stroke-width=".3"/>
''']
def tx(x,y,t,style='',a='start'):
    s.append(f'<text x="{x}" y="{y}" class="{style}" text-anchor="{a}">{t}</text>')
def path(pts,c='#254451',w=.23,dashed=False):
    dash='stroke-dasharray="1.5 1"' if dashed else ''
    s.append('<polyline points="'+' '.join(f'{x:.3f},{y:.3f}' for x,y in pts)+f'" stroke="{c}" stroke-width="{w}" fill="none" {dash}/>')
def cir(x,y,r,c='#284655',fill='none'):
    s.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="{c}" stroke-width=".18" fill="{fill}"/>')
def box(x,y,w,h,f):
    s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"/>')
def board(tag,x,y):
    for e in ezdxf.readfile('dxf/PCB_'+tag+'_REF.dxf').modelspace():
        path([(x+p.x,y-p.y) for p in make_path(e).flattening(.003)],'#123948',.18)
tx(12,33,'01　PCB-A 主板　1∶1','h')
tx(133,33,'顶视　+Y 后方','t','end')
X,Y=70,91
cir(X,Y,48,'#9db1b9','#eef1f3')
cir(X,Y,46,'#9db1b9','white')
path([(19,Y),(122,Y)],'#a6b6c1',.16,True)
path([(X,40),(X,141)],'#a6b6c1',.16,True)
for x,y in rails:cir(X+x,Y-y,3.25,'#9caab2','#e5e9ed')
for x,y in studs:cir(X+x,Y-y,3.2,'#80a3ac')
for ref,(x,y,w,h) in {'J301':(0,41.725,9,7.45),'U201':(-31.75,0,25.5,18),'U51':(39.5,0,3,3),'U52':(0,-44.25,6.8,2.4),'U53':(0,0,3,2.5),**{k:v[:4] for k,v in blocks.items()}}.items():
    box(X+x-w/2,Y-y-h/2,w,h,'#c1e7e1')
for x,y in wa:cir(X+x,Y-y,1.05,'#98602b','#efc78d')
for x,y in tp:cir(X+x,Y-y,.5,'#98602b','#efc78d')
cir(X+mic[0],Y-mic[1],1.7,'#bb7734')
board('A',X,Y)
for x,y,t in [(77,54,'J301'),(51,56,'L401'),(57,70,'WA1…5'),(80,76,'U701'),(34,92,'U201'),(74,89,'U53'),(97,88,'U51'),(61,114,'TP205…210'),(60,130,'U52'),(90,128,'MIC61')]:tx(x,y,t,'s')
tx(11,147,'浅绿为器件示意，棕色为焊点及声孔，灰色为壳壁和支柱。','s')
tx(11,158,'02　PCB-B　1∶1','h')
board('B',70,168)
tx(11,166,'外框 28 × 16')
tx(11,172,'板厚 0.6')
tx(89,164,'WB1…5　Y = +5','t')
tx(89,170,'J701…705　Y = 0','t')
tx(11,182,'两板的第 1 根线均在左侧，X 从 −6 至 +6，节距 3。','s')
tx(148,33,'03　沿轴剖面　/　线束与支承高度','h')
tx(284,33,'局部示意','s','end')
ox,oy=169,116
for z in [0,8,34,51.8,58,65]:
    path([(155,oy-z),(274,oy-z)],'#a6b6c1',.17,True)
    tx(153,oy-z+1,str(z),'s','end')
box(ox,oy-8,96,7,'#b4c4ce')
box(ox,oy-65,96,7,'#b4c4ce')
for x in [ox,ox+94]:box(x,oy-57.6,2,49.2,'#d3dedf')
for x in [ox+19,ox+74]:box(x,oy-32.4,5,24.4,'#cad4d8')
box(ox+3.2,oy-34,89.6,1.6,'#0e8276')
box(ox+40,oy-51.8,16,.6,'#0e8276')
box(ox+47,oy-57.8,2,6,'#d8a74f')
box(ox+86,oy-37.4,7.45,3.4,'#a1acb5')
box(ox+2.55,oy-36.5,2.4,2.5,'#294d61')
for h,col in [(6,'#95a8b3'),(0,'#bf5820')]:
    pts=profile(h)
    def pt(i):return '%.3f %.3f'%(ox+48+pts[i][0],oy-pts[i][1])
    s.append(f'<path d="M{pt(0)}L{pt(1)} A4.5 4.5 0 0 0 {pt(3)}L{pt(4)} A4.5 4.5 0 0 1 {pt(6)}L{pt(7)}" stroke="{col}" stroke-width=".8" fill="none"/>')
tx(173,48,'前　−Y','s')
tx(263,48,'后　+Y','s','end')
tx(176,66,'PCB-B 顶面 51.8','t')
tx(176,80,'PCB-A 顶面 34','t')
tx(216,89,'WA → WB','o')
tx(217,101,'两板顶面相差 17.8','', 'middle')
tx(148,125,'橙线为闭合状态。灰线仅示意提起承座 6 mm 后的线形。','s')
tx(148,136,'04　实物验证优先项','h')
for i,t in enumerate(['先核端口包胶与板边遮片，再试装主板、托架和焊线。','装配时先穿托架再焊线，开盖前先拆顶盖与三颗承座螺钉。','对准麦克风底孔与两片密封垫，检查光窗与温湿度通风。','检查天线区净空和六轴零偏，叠舱后重复测试。','孔槽与器件方向待样品复核，不能按此图直接加工。']):
    tx(148,146+i*8,t,'o' if i==4 else '')
tx(11,198,'A4 横向 · 实际大小打印 · 只用左图核对两板包络与孔位，先量右方校准线。')
path([(223,193),(223,198),(223,196),(273,196),(273,193),(273,198)])
tx(248,202,'50 mm','s','middle')
Path('M04-fit.svg').write_text(''.join(s)+'</svg>',encoding='utf-8')

