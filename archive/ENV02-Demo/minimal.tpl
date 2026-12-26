<!doctype html>
<html lang="zh-CN" data-kit-state=""><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light"><title>ENV-02 ｜ 模块化多模态远程监控 · 交互产品手册</title>
<style>@@style@@</style></head>
<body>
<header><div class="wrap top"><a href="#home" class="brand"><i></i>ENV<span>02</span></a>
<nav><a href="#watch">远程值守</a><a href="#build">自由选配</a><a href="#field">使用场景</a></nav>
<a class="cta" href="#build">开始选配 <b>↗</b></a></div></header>
<main id="home">
<div class="hero"><div class="heroBg"></div><div class="wrap hinner">
<div class="kicker"><i class="dot"></i> ENV-02　/　模块化多模态远程监控</div>
<h1>画面没变，<br>现场变了<span>。</span></h1>
<p>把声音、振动和温度放在同一条时间线上。<br>不装摄像头，也能远程回看。</p>
<div class="actions"><a class="primary" href="#watch">体验远程值守 ↓</a><a class="outline" id="firstAction" href="#build">选配设备 ↗</a></div>
<div class="hfoot"><span>产品概念手册　/　M06 设计阶段</span><span>场景效果图　·　数据均为模拟</span></div>
</div></div>
<section class="wrap" id="watch">
<div class="eyebrow">远程值守　/　模拟回放</div>
<h2>绿灯还亮着，<wbr>风扇还在转吗？</h2>
<div class="monitor">
<div class="line mhead"><b><i class="led"></i> A03　老化台</b><div id="views"><button data-view="pic">只看画面</button><button data-view="all">画面＋传感</button><button data-view="data">无摄像头</button></div></div>
<div class="split">
<div class="snapshot"><img src="@@watch@@" alt="外部机位拍摄的示意图，基座供电的传感塔旁，测试机箱绿灯仍亮"><div id="masked" hidden><i>◉</i><b>仅保留传感数据</b><span>无照片 · 无原始录音</span></div><span id="stamp"></span><b id="ledTag">指示灯亮</b></div>
<div class="readout"><div class="line"><strong id="watchClock"></strong><small id="state"></small></div><div id="signals"></div><p id="watchHint"></p></div>
</div>
<div class="scrub"><button id="run">▶ 回放</button><input type="range" id="minute" min="0" max="20" value="14" aria-label="巡检回放时刻"><button id="jump">定位提醒</button></div>
<div id="moments"></div>
</div>
<div class="watchEnd"><button class="primary" id="loadWatch"></button><details><summary>模拟提醒与交接</summary><div class="handoff"><div><small id="inbox"></small><h3 id="alertTitle"></h3><p id="action"></p></div><div><button class="primary" id="ack"></button><button id="exportIncident">交接记录 ↓</button></div></div></details></div>
</section><div class="shade"><section id="build" class="wrap">
<div class="line headBuild"><h2>按需组合</h2><div><button id="bigKit">选满 12 舱</button><button id="tour">▶ 自动装配</button></div></div>
<div class="builder">
<div class="preview">
<div class="line"><b id="productName"></b><button class="subtle" id="explode">分解查看 ↗</button></div>
<div class="stage"><svg viewBox="0 0 460 420" id="tower" role="img" aria-label="传感器装配示意"></svg></div>
<div id="quick"></div><div class="meter"><i id="loadBar"></i></div><div id="verdict" role="status"></div>
</div>
<div class="selectors">
<div id="choices"></div>
<div id="usbPort" hidden><label for="power">主机供电</label><select id="power"><option value="0">待确认</option><option value="4.5">5 V / 0.9 A</option><option value="7.5">5 V / 1.5 A</option><option value="15">5 V / 3 A</option></select></div>
<div class="line kitHead"><b>传感舱</b><button class="subtle" id="reset">清空</button></div>
<div id="mods"></div>
<div class="line exportRow"><button class="primary" id="make">生成选配手册 ↓</button><button class="subtle" id="save">下载清单 ↓</button></div>
<small id="shareNote" role="status"></small>
</div></div>
<details id="bill"><summary>调整顺序与查看功耗</summary>
<div id="layout" class="layers"></div><div id="summary"></div>
<p class="small">蓝牙和 Wi-Fi 共用同一供电设计，各由一只 5 V / 3 A 适配器供电。15 W 中预留 5 W 给基座、损耗和余量，扩展目标 10 W。USB 版从主机取电，按已确认的端口功率减去 2.5 W 预留，扩展最多按 10 W 试算。</p>
<p class="small">启动峰值按逐层启动估算。A0.2 蓝牙原型的扩展支路仅按持续 4 W、启动 4.75 W 设计。达到新目标需升级供电通路，验证压降、温升与叠装稳定性。所有功耗和高度均为估算。</p>
</details>
</section></div>
<section id="field" class="wrap"><h2>使用场景</h2><div id="tabs" class="tabs"></div>
<div class="feature"><div class="scenePhoto"><img id="sceneImg" alt=""><span id="sceneTag"></span></div>
<div id="story"></div></div>
<details id="moreScene"><summary>查看曲线与处理建议</summary><div class="console">
<div class="line"><div><span class="led"></span> 模拟回放　<span id="clock"></span></div><button class="subtle" id="csv">导出模拟 CSV ↓</button></div>
<div class="trace" id="trace"></div>
<div class="controls"><button id="play" aria-label="播放或暂停">▶ 播放</button><input type="range" id="seek" aria-label="选择回放时刻" min="0" max="59" value="37"><button id="event">跳至事件</button></div>
<p id="reason" aria-live="polite"></p></div>
<div id="nextAction"></div></details>
<details><summary>三种基座有什么区别？</summary><div class="detailsBody"><p>USB 直连电脑，蓝牙近场查看，Wi-Fi 远程值守。无线版只在基座接一根电源线。USB 版供电取决于主机。</p><p>规划传输速率分别为 USB 200、蓝牙 2、Wi-Fi 50 kB/s，未实测。远程访问需联网服务，USB 与蓝牙需常在线接收端转发。视觉舱独立联网，影像采集需授权。</p></div></details>
<details><summary>结构与开发进度</summary><div class="detailsBody"><p>Ø96 × 32.5 mm 基座，内置温湿度、照度、声级和六轴运动传感器。断电换舱，光谱舱置顶。</p><p>蓝牙版已有原理图。多舱供电升级、视觉与远程服务为规划，尚未实测。气体趋势不用于安全报警。</p><img src="@@section@@" alt="M06 基座剖面图"></div></details>
<details><summary>市场与定位</summary><div class="detailsBody"><p><a href="https://www.mi.com/global/support/faq/details/KA-509023/">小米摄像机</a>支持事件提醒，<a href="https://help.verkada.com/air-quality/configuration/integrate-verkada-cameras-with-air-quality-sensors">Verkada</a> 已将环境数据与影像关联。ENV-02 面向实验室和小型工位，按任务加舱，禁拍场所也能回看关键读数。</p></div></details>
</section></main>
<footer><div class="wrap line"><span>ENV-02　/　M06　·　产品概念与选配演示</span><a href="#home">返回顶部 ↑</a></div></footer>
<script>const originalSheet='<!doctype html>'+document.documentElement.outerHTML;
@@script@@</script></body></html>
