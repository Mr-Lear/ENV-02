"""Create a browsable build review from the same board geometry."""
from build import *

def path(g):
 def ring(c):
  return 'M'+' '.join(f'{x:.4f},{-y:.4f}'for x,y in c.coords)+'Z'
 return ''.join(ring(z.exterior)+''.join(ring(h)for h in z.interiors) for z in sh.get_parts(g.simplify(.009)) if z.geom_type=='Polygon')
def draw(g,f,at=''):return f'<path fill="{f}" fill-rule="evenodd" d="{path(g)}" {at}/>'
def tx(x,y,txt,sz=1,fill='#eee',anchor='middle',u=''):return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{fill}" text-anchor="{anchor}" {u}>{html.escape(txt)}</text>'
def svg(view):return f'<svg viewBox="{view}" xmlns="http://www.w3.org/2000/svg" font-family="Segoe UI,Microsoft YaHei,sans-serif">'
pcbview=svg('-48 -48 96 96')+draw(outline,'#124c46')
for li,n in [(15,G),(16,V)]:
 pcbview+=f'<g id="L{li}" style="display:none">'+draw(planes[n],'#32a698' if li==15 else '#c3754d')+'</g>'
for layer in (2,1):
 pcbview+=f'<g id="L{layer}">'
 for net,l,w,(x,y),(u,v) in tracks:
  if layer==l:pcbview+=f'<line data-net="{net}" x1="{x}" y1="{-y}" x2="{u}" y2="{-v}" stroke="{("#7dc2b4" if layer==1 else "#f5b780")}" stroke-width="{w}" stroke-linecap="round"/>'
 pcbview+='</g>'
for n,x,y,d in vias:pcbview+=f'<circle cx="{x}" cy="{-y}" fill="#76ad98" r=".30"/><circle cx="{x}" cy="{-y}" r=".15" fill="#082d28"/>'
for r,t in parts.items():
 pcbview+=f'<g data-id="{r}"><title>{r} · {t["mpn"]}</title>'
 for o in pads:
  if o['ref']==r:pcbview+=draw(o['g'],'#f5cc7a',f'data-net="{o["net"]}"')
 pcbview+='</g>'
for x,y,d,sl,n in holes:
 length=(sl-d)/2 if sl else 0
 pcbview+=f'<line x1="{x}" x2="{x}" y1="{-y-length}" y2="{-y+length}" stroke="#e0e9e3" stroke-width="{d}" stroke-linecap="round"/>'
for x,y,d in m['npth']:pcbview+=f'<circle cx="{x}" cy="{-y}" r="{d/2}" fill="#e0e9e3"/>'
pcbview+=tx(13,-16,'ENV-02    /    A07 R1',2.4)+tx(13,-13,'TH    /    ALS    /    IMU    /    PDM',1.08,'#a4dbc5')+tx(-22.6,-17.7,'G   3V3   TX   RX   IO9   EN',1.05)
pcbview+='<g id="bodies">'
for r,t in parts.items():
 k=t['k']
 if r=='J201':continue
 w,h={'usb':(9,7.45),'ldo':(6.5,3.55),'c3':(18,20),'th':(3,3),'als':(6.8,2.35),'imu':(3,2.5),'mic':(2.65,3.5),'tan':(3.2,1.6),'10u':(2,1.25)}.get(k,(1.6,.8))
 color='#343e46' if r[0]=='R' or r=='U301' else '#ceb694' if r[0]=='C' else '#e2e7e7'
 pcbview+=f'<g data-id="{r}" transform="translate({t["x"]+(3 if k=="c3" else 0)} {-(41.725 if k=="usb" else t["y"])}) rotate({-t["a"]})"><title>{r} · {t["mpn"]}</title>'
 if k=='c3':
  pcbview+='<rect x="-9" y="-13" width="18" height="20" rx=".35" fill="#203434"/><path d="M-7 -7 v-4.6 h2 v3 h2 v-3 h2 v3 h2 v-3 h2 v3 h2 v-3 h2 v4" fill="none" stroke="#e8c870" stroke-width=".48"/><rect x="-7.9" y="-6.8" width="15.8" height="13.3" rx="1" fill="#cad2d4"/>'+tx(0,-.15,'ESP32-C3',1.7,'#1b343a')+tx(0,1.9,'WROOM-02',1,'#475861')
 else:
  pcbview+=f'<rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="{color}" rx=".10"/>'
  if k=='tan':pcbview+='<rect x="-1.4" y="-.8" height="1.6" width=".5" fill="#504738"/>'
  if k=='th':pcbview+='<circle cx="0" cy="0" r=".75" fill="#666"/>'
  if k=='imu':pcbview+='<rect x="-1.5" y="-1.25" width="3" height="2.5" rx=".13" fill="#273842"/><circle cx="-1" cy="-.78" r=".2" fill="#fff"/>'
  if k=='als':pcbview+='<rect x="-1.2" y="-1.17" width="2.4" height=".65" fill="#384846"/>'
  if k=='mic':pcbview+='<rect x="-1.16" y="-1.58" width="2.32" height="3.16" fill="#acb5b7" rx=".1"/><circle cx="-.82" cy="-1.24" r=".18" fill="#274448"/>'
  if k=='usb':pcbview+=tx(0,.4,'TYPE-C',1.35,'#294444')
 pcbview+='</g>'
pcbview+='</g>'+tx(0,-4.9,'U53  /  IMU',1.13)+tx(0,38,'U52  /  Lux',1.05)+tx(12,30.1,'MIC61',1.12)+tx(32.6,-.1,'U51',1.12)+'<circle id="spot" r="2" fill="none" stroke="#ff974b" stroke-width=".46" visibility="hidden"/></svg>'
# Separate readable schematic rendered in reference coordinates, labels are global.
circuit=svg('0 0 1720 868')+'<rect width="1720" height="868" fill="#f6f8f7"/>'
for i,txt in enumerate(['01   USB-C   /   5V + USB FS','02   3.3V   /   AMS1117','03   ESP32-C3   /   BLE','04   AHT20   /   UART   /   ALS','05   IMU    /    PDM MIC']):
 x=15+340*i
 circuit+=f'<rect x="{x}" y="16" width="330" height="835" fill="white" rx="12"/>'+tx(x+18,48,txt,15,'#134a45','start','font-weight="bold"')
for r,t in parts.items():
 pts,h=pinsym[t['k']];x,y=pos[r];y=845-y
 small=len(pts)==2;w=10 if small else 45
 circuit+=f'<g data-id="{r}"><title>{t["mpn"]}</title>'+tx(x,y-h-10,r+'   '+t['value'],11,'#0c695b','middle','font-weight="bold"')
 if not small:circuit+=f'<rect x="{x-w}" y="{y-h}" width="{2*w}" height="{2*h}" rx="4" fill="#eef6f3" stroke="#477c72"/>'
 elif r[0]=='R':circuit+=f'<rect x="{x-10}" y="{y-4}" width="20" height="8" stroke="#254341" fill="white"/>'
 else:
  circuit+=f'<path d="M{x-10} {y}h7m0 -8v16m6 0v-16m0 8h7" stroke="#254341" fill="none" stroke-width="1.5"/>'
  if t['k']=='tan':circuit+=tx(x-12,y-5,'+',10,'#9f4915')
 for n,(xx,yy,sg) in pts.items():
  net=t['nets'][n];Y=y-yy;side='end' if sg==-1 else 'start'
  color={'GND':'#4d5961','VBUS5':'#ba5129','3V3':'#ad6124','NC':'#9fa8a8'}.get(net,'#0d659c')
  circuit+=f'<path data-net="{net}" d="M{x+sg*w} {Y}h{sg*37}" stroke="{color}" stroke-width="1.1"/>'
  circuit+=tx(x+sg*(w+42),Y+3.5,net,10,color,side)
  if not small:
   circuit+=tx(x+sg*(w-5),Y+3,t['names'][n],9,'#173d35','start' if sg==-1 else 'end')
   circuit+=tx(x+sg*(w+12),Y-3,n,8,'#425453')
 circuit+='</g>'
circuit+='</svg>'
textfile(out/'A07-Schematic.svg',circuit)
textfile(out/'A07-Layout.svg',pcbview)
ui="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>ENV-02 A07 · 电路与布板</title>
<style>*{box-sizing:border-box}body{background:#f5f6f2;color:#162e2d;font:15px/1.65 'Segoe UI','Microsoft Yahei',sans-serif;margin:0}main{max-width:1340px;padding:32px;margin:auto}h1{font-size:32px;margin:4px 0 8px;letter-spacing:-1px}small{letter-spacing:2px;font-weight:bold;color:#317769}button,input{font:inherit;border:1px solid #c5d4ce;border-radius:6px;background:white;padding:6px 12px;color:#17433f;cursor:pointer}button.on,button:hover{background:#144e46;color:white}header,nav{display:flex;gap:9px;align-items:center;flex-wrap:wrap}header{justify-content:space-between}nav{margin:18px 0}section{display:grid;grid-template-columns:1.42fr 1fr;gap:20px}aside,article{padding:18px;background:white;border:1px solid #dbe4df;border-radius:14px}article{background:#e0e9e3}aside{overflow:auto}svg{width:100%;display:block}label{font-size:14px;margin-right:10px;white-space:nowrap}#info{background:#eef6f3;border-radius:8px;padding:12px 15px;margin:10px 0;min-height:80px}#info b{font-weight:600}td,th{padding:7px 5px;border-bottom:1px solid #e5eae8;font-size:13px;text-align:left}tbody tr,[data-id]{cursor:pointer}tbody tr:hover,.sel{background:#ffefd4}table{width:100%;border-collapse:collapse}th{position:sticky;top:0;background:white}.scroll{max-height:450px;overflow:auto}p{margin:7px 0;color:#4e6160}#schem{overflow:auto}#schem svg{min-width:1280px}.note{margin:18px 0;padding:12px 18px;border-left:4px solid #dc9650;background:#fff7e9;color:#60441f}input[type=search]{width:100%}.hl{stroke:#ff7e36!important;stroke-width:.44}#schem .hl{stroke-width:2.5}#cost{background:white;padding:18px;border-radius:14px}#cost input{width:88px}#cost label{display:inline-flex;flex-direction:column;gap:4px;margin-bottom:15px}#cost b{display:block;font-size:22px} [hidden]{display:none!important}@media(max-width:850px){section{display:block}main{padding:14px}aside{margin-top:12px}h1{font-size:25px}}</style>
<main><header><div><small>ENV-02 / CORE • A07</small><h1>蓝牙多传感器基座</h1></div><div>16 种物料　31 位 / 板　4 层　1.6 mm</div></header><p>USB-C 供电与烧录　·　ESP32-C3　·　温湿度　·　照度　·　数字麦克风　·　六轴惯性测量</p><nav><button class="on">布板与装配</button><button>电路原理图</button><button>两套预算</button></nav>
<section id="layout"><article><div id="toggles"></div>BOARD<p>俯视元件面，USB 朝上。点击器件查看网络。器件外观仅作定位示意。</p></article><aside><input type="search" id="q" placeholder="查找位号、料号、网络"><div id="info"></div><div class="scroll"><table><thead><tr><th>位号</th><th>规格</th><th>立创编号</th><th>旋转</th></tr></thead><tbody id="rows"></tbody></table></div></aside></section>
<div id="schem" hidden>DIAGRAM<p>同名网络相连，NC 各自悬空。选中符号可返回布板定位。</p></div>
<div id="cost" hidden><h2>两套合计上限 ¥200</h2><p>未取得 A07 报价。按两套填入各项实际总额，免费项填 0。材料包含最低备料和损耗，换料费用填优惠后净额。</p><div id="inputs"></div><b id="sum"></b><p>A05 旧单三种新增传感器的两套元件费合计 37.32 元，不含阻容。若 6 种器件各收换料费 20 元，另收 50 元工程费，三项合计已为 207.32 元。此情形不可下单。零元 PCB 要求新券实际生效。若增加 X-Ray、插装费或其他增项，应按实际总额计入。不能使用旧版 Y3 裸板。</p></div>
<div class="note">R1 工程评审版　·　尚未执行客户端 DRC 和首件验证。PDM 需软件抽取，声级须经声学校准。上层接口未启用，禁止加装旧扩展模块。J201 为空孔，所有工作电路直接贴装，无需补焊开机。</div></main>
<script>const parts=PARTS,$=id=>document.getElementById(id);let selected='U53';const keys=['layout','schem','cost'],tabs=[...document.querySelectorAll('nav button')];function tab(i){keys.forEach((k,j)=>{$(k).hidden=i!==j;tabs[j].className=i===j?'on':''})}tabs.forEach((b,i)=>b.onclick=()=>tab(i));
for(const [id,n,checked] of [['bodies','元件',1],['L1','正面',1],['L2','背面',1],['L15','地层',0],['L16','电源层',0]]){let a=document.createElement('label');a.innerHTML='<input type="checkbox" '+(checked?'checked':'')+'>'+n;a.firstChild.onchange=e=>$(id).style.display=e.target.checked?'':'none';$('toggles').append(a)}
function table(){let q=$('q').value.toUpperCase();$('rows').innerHTML=Object.entries(parts).filter(([r,t])=>(r+' '+JSON.stringify(t)).toUpperCase().includes(q)).map(([r,t])=>'<tr data-id="'+r+'" class="'+(r===selected?'sel':'')+'"><td>'+r+'</td><td>'+t.value+'</td><td>'+(t.code||'空孔')+'</td><td>'+t.a+'°</td></tr>').join('');document.querySelectorAll('[data-net]').forEach(e=>e.classList.toggle('hl',q.length>0&&e.dataset.net.toUpperCase()===q))}
function show(r){selected=r;let t=parts[r];$('info').innerHTML='<b>'+r+'　'+t.mpn+'</b><br>'+t.pack+'　('+t.x.toFixed(3)+', '+t.y.toFixed(3)+') mm　'+t.a+'°<br>'+Object.entries(t.nets).map(([i,n])=>i+' · '+n).join('　');let circle=$('spot');circle.setAttribute('cx',t.x);circle.setAttribute('cy',-t.y);circle.setAttribute('visibility','visible');circle.setAttribute('r',r=='U201'?12:r=='J301'?5:2);table()}
document.addEventListener('click',e=>{let g=e.target.closest('[data-id]');if(g){tab(0);show(g.dataset.id)}});$('q').oninput=table;show(selected);
for(let txt of ['PCB','工程费','换料费','全部元件','焊接及工艺','运费','X-Ray 等']){let l=document.createElement('label');l.textContent=txt;let i=document.createElement('input');i.type='number';i.min=0;i.step='.01';i.placeholder='待填';i.value='';i.oninput=calc;l.append(i);$('inputs').append(l)}
function calc(){const v=[...document.querySelectorAll('#inputs input')];if(v.some(i=>!i.value||!i.validity.valid))return $('sum').textContent='待核算 · 未放行';let a=v.reduce((s,i)=>s+Math.round(+i.value*100),0);$('sum').textContent='合计 ¥'+(a/100).toFixed(2)+'　'+(a>20000?'超出':'余额')+' ¥'+(Math.abs(20000-a)/100).toFixed(2);$('sum').style.color=a>20000?'#b23725':'#125e4a'}calc()</script></html>"""
textfile(out/'A07.html',ui.replace('BOARD',pcbview).replace('DIAGRAM',circuit).replace('PARTS',fmt({r:{a:b for a,b in t.items() if a!='pads'} for r,t in parts.items()})))

