from pathlib import Path
def get(n):return Path(n).read_text('utf-8-sig')
def put(n,s):Path(n).write_text(s,encoding='utf-8',newline='\n')
def cut(s,a,b,mid=''):return s[:s.index(a)]+mid+s[s.index(b,s.index(a)):]
s=get('index.tpl')
s=cut(s,'<nav>','</nav>','<nav><a href="#watch">远程值守</a><a href="#build">自由选配</a><a href="#field">使用场景</a>')
s=cut(s,'凌晨两点，','</p>','把声音、振动和温度放在同一条时间线上。<br>不装摄像头，也能远程回看。')
s=cut(s,'<div class="facts">','<section class="wrap" id="watch">')
s=cut(s,'<p class="sub">实验室','<div class="monitor">')
s=s.replace('分段供电的传感塔','基座供电的传感塔').replace('现场 01　/　远程值守模拟','远程值守　/　模拟回放')
s=cut(s,'<div class="handoff">','<section id="field"', '''<div class="watchEnd"><button class="primary" id="loadWatch"></button><details><summary>模拟提醒与交接</summary><div class="handoff"><div><small id="inbox"></small><h3 id="alertTitle"></h3><p id="action"></p></div><div><button class="primary" id="ack"></button><button id="exportIncident">交接记录 ↓</button></div></div></details></div>
</section>'''+get('compact.tpl'))
s=cut(s,'<div class="eyebrow">01','<div id="tabs"', '<h2>使用场景</h2>')
s=s.replace('<div class="console">','<details id="moreScene"><summary>查看曲线与处理建议</summary><div class="console">')
s=cut(s,'<div class="routes"><div><strong>只做留档','</main>', '''</details>
<details><summary>三种基座有什么区别？</summary><div class="detailsBody"><p>USB 直连电脑，蓝牙近场查看，Wi-Fi 远程值守。无线版只在基座接一根电源线。USB 版供电取决于主机。</p><p>规划传输速率分别为 USB 200、蓝牙 2、Wi-Fi 50 kB/s，未实测。远程访问需联网服务，USB 与蓝牙需常在线接收端转发。视觉舱独立联网，影像采集需授权。</p></div></details>
<details><summary>结构与开发进度</summary><div class="detailsBody"><p>Ø96 × 32.5 mm 基座，内置温湿度、照度、声级和六轴运动传感器。断电换舱，光谱舱置顶。</p><p>蓝牙版已有原理图。多舱供电升级、视觉与远程服务为规划，尚未实测。气体趋势不用于安全报警。</p><img src="@@section@@" alt="M06 基座剖面图"></div></details>
<details><summary>市场与定位</summary><div class="detailsBody"><p><a href="https://www.mi.com/global/support/faq/details/KA-509023/">小米摄像机</a>支持事件提醒，<a href="https://help.verkada.com/air-quality/configuration/integrate-verkada-cameras-with-air-quality-sensors">Verkada</a> 已将环境数据与影像关联。ENV-02 面向实验室和小型工位，按任务加舱，禁拍场所也能回看关键读数。</p></div></details>
</section>''')
put('minimal.tpl',s)
s=get('builder.js').split('function bar(')[0]
s=cut(s,"}else if(k==='ring'){","}else if(k==='cam'){").replace("k==='ring'?ring.h*2.48:","").replace("k==='ring'?'独立供电':","").replace("font-size=\"13\" fill=\"#2e5c55\"","font-size=\"16\" fill=\"#2e5c55\"")
put('lite-builder.js',s+get('compact.js'))
s=get('scenes.js')
s=cut(s,'const bases={','const mods={',"""const bases={
usb:{name:'USB 数据版',tag:'USB',hint:'电脑供电'},
ble:{name:'蓝牙版',tag:'BLE',hint:'独立 15 W'},
wifi:{name:'Wi-Fi 版',tag:'Wi-Fi',hint:'独立 15 W'}
};
""")
s=cut(s,"$('story').innerHTML=","$('useJob').onclick", """const copy=['灯光变暗，振动还在。先核对照明计划，再看仪表。','把粉尘曲线对准换料和加工时间，快速找到要复查的工序。','把抓取失败的时间和光照变化对齐，再用相同光线复测。','把每批样机的温湿度和 CO₂ 导出为 CSV，方便复测。','用授权快照复核表盘，反光时转交人工确认。','对照风机声与 CO₂ 曲线，检查定时换气的效果。']
$('story').innerHTML='<div class="label">'+fullName(j.base,j.ids)+'</div><h3>'+j.title+'</h3><p>'+copy[job]+'</p><button class="primary" id="useJob">使用这套组合 ↗</button>'
""")
import re
s=re.sub('brief:".*?",plus:".*?",path:".*?",traces:', 'traces:',s)
put('lite-scenes.js',s)
s=get('watch.js').replace("['co2','voc','probe','cam'],'A03 值守',['probe']","['co2','voc','baro','probe','cam'],'A03 值守'").replace('装配这套值守方案','选用这套组合').replace('装配无摄像头方案','选用无摄像头组合').replace('机壳较基线上升 ','机壳升温 ').replace(' °C。温升已追加到同一条事件。',' °C，建议复核散热。')
put('lite-watch.js',s)
s=get('build.cjs').replace("get('index.tpl')","get('minimal.tpl')").replace("get('builder.js')","get('lite-builder.js')").replace("get('scenes.js')","get('lite-scenes.js')").replace("get('watch.js')","get('lite-watch.js')").replace("get('watch.css')","get('watch.css')+'\\n'+get('lite.css')").replace('assets/watch.png','assets/one.png').replace(".replace('@@kit@@',await img('assets/kit5.png'))","").replace('分段独立供电','基座统一供电').replace('ENV-02-多模态远程监控-交互产品手册.html','ENV-02-多模态远程监控-精简版.html')
s=s.replace("old.indexOf('<style>'))","old.indexOf('<style>')).replace('分段独立供电','基座统一供电')")
put('lite.cjs',s)

