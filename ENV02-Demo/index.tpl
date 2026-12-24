<!doctype html>
<html lang="zh-CN" data-kit-state=""><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light"><title>ENV-02 ｜ 模块化多模态远程监控 · 交互产品手册</title>
<style>@@style@@</style></head>
<body>
<header><div class="wrap top"><a href="#home" class="brand"><i></i>ENV<span>02</span></a>
<nav><a href="#watch">远程值守</a><a href="#field">应用场景</a><a href="#build">模块选配</a><a href="#models">基座对比</a><a href="#hardware">产品结构</a><a href="#market">市场机会</a></nav>
<a class="cta" href="#build">开始选配 <b>↗</b></a></div></header>
<main id="home">
<div class="hero"><div class="heroBg"></div><div class="wrap hinner">
<div class="kicker"><i class="dot"></i> ENV-02　/　模块化多模态远程监控</div>
<h1>画面没变，<br>现场变了<span>。</span></h1>
<p>凌晨两点，测试台的绿灯还亮着。风扇声变轻了，振动减弱了，机壳温度开始上升。打开手机，回看现场从哪一分钟开始变化。</p>
<div class="actions"><a class="primary" href="#watch">体验远程值守 ↓</a><a class="outline" id="firstAction" href="#build">选配设备 ↗</a></div>
<div class="hfoot"><span>产品概念手册　/　M06 设计阶段</span><span>场景效果图　·　数据均为模拟</span></div>
</div></div>
<div class="facts"><div class="wrap four">
<div><b>Ø96 <em>mm</em></b><small>统一模块直径</small></div>
<div><b>32.5 <em>mm</em></b><small>基座含盖设计高度</small></div>
<div><b>3 <em>种</em></b><small>连接方案可选</small></div>
<div><b>12 <em>种</em></b><small>可选传感舱 · 规划</small></div></div></div>

<section class="wrap" id="watch">
<div class="eyebrow">现场 01　/　远程值守模拟</div>
<h2>绿灯还亮着，<wbr>风扇还在转吗？</h2>
<p class="sub">实验室正在做整夜老化测试。切换观察方式，回看凌晨的同一段记录。图中是工位外部视角的概念静帧，读数与提醒均为模拟。</p>
<div class="monitor">
<div class="line mhead"><b><i class="led"></i> A03　老化台</b><div id="views"><button data-view="pic">只看画面</button><button data-view="all">画面＋传感</button><button data-view="data">无摄像头</button></div></div>
<div class="split">
<div class="snapshot"><img src="@@watch@@" alt="外部机位拍摄的示意图，分段供电的传感塔旁，测试机箱绿灯仍亮"><div id="masked" hidden><i>◉</i><b>仅保留传感数据</b><span>无照片 · 无原始录音</span></div><span id="stamp"></span><b id="ledTag">指示灯亮</b></div>
<div class="readout"><div class="line"><strong id="watchClock"></strong><small id="state"></small></div><div id="signals"></div><p id="watchHint"></p></div>
</div>
<div class="scrub"><button id="run">▶ 回放</button><input type="range" id="minute" min="0" max="20" value="14" aria-label="巡检回放时刻"><button id="jump">定位提醒</button></div>
<div id="moments"></div>
</div>
<div class="handoff"><div><small id="inbox"></small><h3 id="alertTitle"></h3><p id="action"></p></div><div><button class="primary" id="ack"></button><button id="exportIncident">下载交接记录 ↓</button></div></div>
<div class="routes">
<div><strong>出门后，谁在留意？</strong><p>计划由常在线的接收端按工位建立基线。台面振动与声级连续两分钟一起下降，合并成一条提醒。一次碰撞只留记录。断连则标为缺测。</p></div>
<div><strong>不方便装摄像头呢？</strong><p>基座就能监测振动、声级与温湿度。涉密工位可只传数值。选配视觉舱时，授权后才关联事件快照，手机端可按时间回看。</p></div>
<div><strong>第二天如何交接？</strong><p>用事件时间、变化前后读数和复核状态交班。温度探头需要接触机壳，基座应固定在同一刚性台面。任何单项变化都不能直接确诊故障。</p></div>
</div><button id="loadWatch" class="primary">装配这套值守方案 ↗</button>
<small class="watchfoot">本页模拟接收端交互，不连接设备、不发真实通知。远程访问需要网络、授权服务及持续在线的采集端。</small>
</section>

<section class="wrap kit"><img src="@@kit@@" alt="装好两层的 ENV-02 与独立的气体、光学、视觉扩展舱概念陈列"><div><div class="eyebrow">THE SYSTEM　/　按任务换舱</div><h2>下一个项目，<br>不用再换整台设备。</h2><p>桌上留一个基座，器材柜里备几只专业舱。实验结束，把模块交给下一位同事。记录里保留工位、舱号与校准状态，换舱前后的数据仍然有据可查。</p><div class="picklist"><button data-kit="0">夜间复核 <b>CO₂ ＋ 视觉　↗</b></button><button data-kit="1">工位排查 <b>VOC ＋ 颗粒物　↗</b></button><button data-kit="2">机器人训练 <b>气压 ＋ 光谱　↗</b></button></div><small>选一项，直接观看这套组合的装配动画。</small></div></section>
<section id="field" class="wrap"><div class="eyebrow">01　/　FIELD NOTES</div>
<h2>从一条异常曲线，回到当时的现场。</h2>
<p class="sub">切换任务，拖动时间轴查看同时发生的变化。演示数据只用于说明工作流程。</p>
<div id="tabs" class="tabs"></div>
<div class="feature"><div class="scenePhoto"><img id="sceneImg" alt=""><span id="sceneTag"></span></div>
<div id="story"></div></div>
<div class="console">
<div class="line"><div><span class="led"></span> 模拟回放　<span id="clock"></span></div><button class="subtle" id="csv">导出模拟 CSV ↓</button></div>
<div class="trace" id="trace"></div>
<div class="controls"><button id="play" aria-label="播放或暂停">▶ 播放</button><input type="range" id="seek" aria-label="选择回放时刻" min="0" max="59" value="37"><button id="event">跳至事件</button></div>
<p id="reason" aria-live="polite"></p></div>
<div id="nextAction"></div><div class="routes"><div><strong>只做留档</strong><p>USB 接入电脑，或由蓝牙客户端持续接收。按工位、时间、通道导出记录，标注断连与无效值。</p></div><div><strong>离开现场</strong><p>Wi-Fi 版接入现场网络，或由常在线电脑、蓝牙网关转发。授权用户通过服务端远程查看趋势和提醒。</p></div><div><strong>接入 AI</strong><p>将带时间戳的特征与任务日志对齐，交给模型检索和归类。默认只用声级，不上传原始音频。</p></div></div>
<details><summary>还有哪些地方值得试用？</summary><div class="detailsBody">
<p><b>展柜与档案室</b>　记录灯光开启时长和湿度波动，把搬动事件标入养护日志。独立展柜各设一个节点。</p>
<p><b>教室与会议室</b>　选择 CO₂ 与颗粒物舱，对比开窗前后两条趋势，避免仅凭单一数值判断通风效果。</p>
<p><b>样机跨厂复测</b>　把两地工位的环境数据随测试批次交付，帮助工程师查找同一台样机在不同地点表现不一致的原因。</p></div></details>
</section>

<div class="shade"><section id="build" class="wrap">
<div class="eyebrow">02　/　CONFIGURATOR</div><h2>一台基座，<wbr>按任务叠加感知。</h2>
<p class="sub">先选连接方式，再按任务加舱。试试八舱组合，看看独立供电从哪一层开始。</p>
<div class="tourBar"><button id="bigKit">一键装配八舱 ↗</button><button id="tour">▶ 自动演示换舱</button><span id="tourNote">从一台基座到多段独立供电</span></div>
<div class="builder"><div class="preview">
<div class="line"><b id="productName"></b><button class="subtle" id="explode">分解查看 ↗</button></div>
<div class="stage"><svg viewBox="0 0 460 420" id="tower" role="img" aria-label="所选基座与扩展舱的组合示意图"></svg></div>
<div id="quick"></div><div id="order"></div><div class="line small"><span>等径装配示意 · 舱高为假设</span><button id="replay">↻ 重播装配</button></div>
</div>
<div class="selectors">
<div class="line"><h3>01　连接方式</h3><button class="subtle" id="reset">恢复单基座</button></div>
<div id="choices"></div><p id="baseHint"></p>
<div class="line"><h3>02　专业舱</h3><span id="qty"></span></div>
<div class="feedChoice"><label for="feed">扩展供电</label><select id="feed"><option value="auto">自动分段 · 按预算加供电环</option><option value="manual">自定义 · 指定独立供电起点</option><option value="base">只用基座供电</option></select></div><p class="small">舱卡标注增高与持续 / 启动电流。点选已装模块即可移除。</p><div id="mods"></div><p id="message" role="status"></p>
</div></div>
<div class="bill" id="bill"><div id="layout"></div>
<div class="line"><h3>组合清单</h3><button class="subtle" id="save">保存方案 TXT ↓</button></div>
<div id="summary"></div>
<div class="budget"><div><label for="power">基座供电条件</label><select id="power"><option value="3">5 V / 3 A　已确认供电</option><option value="1">5 V / 1.5 A　仅基座</option><option value="0">普通电脑口　能力未知</option></select></div>
<div id="meters"></div></div>
<div id="verdict" aria-live="polite"></div>
<div class="share"><button id="make">生成专属手册 ↓</button><small id="shareNote">下载保留当前选配的单文件 HTML，适合转发给同事或客户。</small></div>
<p class="small">演示假定每只供电环都外接独立合规电源，给上方新段供电。每段暂按持续 800 mA、启动 950 mA 试算，基座段另计。不含基座和供电环自耗。采用逐层启动模型，启动峰值取各次“已运行舱持续电流 + 新舱启动电流”的最大值。上舱电流、尺寸均为选型情景值。通过初筛后仍需验证端口电压、线损、发热与叠装干扰。</p>
</div>
<details><summary>模块怎么安装？哪些组合有限制？</summary><div class="detailsBody">
<p>断电 → 取下顶盖 → 对准偏心键垂直压入普通舱 → 装回顶盖或专用封顶舱 → 接电。请勿带电旋转插拔。拟由基座逐级识别舱号、能力和功率，再依次启动负载。</p>
<p>可选 12 类舱，每类一只。光谱舱自动置顶，侧视视觉舱预留上行触点。供电环为新增概念件，拟断开上下段 5 V 正极，独立限流、防反灌，数据与枚举链路跨段转接。独立供电不等于允许直接并接电源。需要验证参考地、掉电保护、总线负载、同步、温漂与抗倾倒性能。首轮实物仍计划先验证 0–2 舱，多层装配仅作方案演示。</p>
<p>基础总线采用 5 V、GND、RS-485 A/B 和枚举线，首版目标 115200 bit/s。串行总线承载读数与控制。视觉舱计划自行编码并通过独立网络传输图像，视觉舱独立联网，若基座用 USB 或蓝牙，需由常在线接收端对齐时间。需另行验证瞬时功耗、散热及权限管理。</p>
<p>接触温度舱需外接探头，差压舱需配合气管。一氧化碳和臭氧舱为研究选项，烟雾感知留待后续，需单独验证选择性、漂移和标定。环境趋势数据不用于消防、生命安全报警、法定检测或设备安全联锁。</p></div></details>
</section></div>
<section id="models" class="wrap"><div class="eyebrow">03　/　CONNECTIVITY</div>
<h2>同一个工位，三种接入方式。</h2><p class="sub">有电脑、用手机、希望跨地点查看，各有合适的基座。点击下方卡片即可带入选配器。</p>
<div class="modelGrid" id="comparison"></div>
<div class="note"><b>如何理解这些数字</b><p>三个版本均需 Type-C 外接 5 V 电源。图中扩展功率按额定 5 V 乘持续电流估算。主机是否支持 3 A 供电与是否能传数据是两个条件。蓝牙版已有电路设计，USB 数据版需重做数据走线与保护，Wi-Fi 版需验证射频峰值和联网服务。</p>
<p>传输条形图以同一份 100 kB 数据、假设的端到端有效速率计算，便于比较不同任务的等待时间。它们是产品规划目标，未做硬件测速。基础环境帧 18 B × 1 Hz，运动帧 20 B × 10 Hz，合计仅 218 B/s，未计协议开销。大文件示例假设数据由主机准备，不代表基座会保存历史。</p></div>
</section>
<div class="ink"><section id="hardware" class="wrap"><div class="eyebrow">04　/　HARDWARE</div>
<h2>打开 32.5 毫米高的基座。</h2>
<div class="hardware"><div><img alt="M06 基座沿轴剖面，显示触点板与线束" src="@@section@@"><p>结构模型 / 顶盖、五针触点、触点板、主板与底盖</p></div><div class="parts">
<div><b>全覆盖可拆顶盖</b><p>单机收起接口。普通舱叠加后，顶盖移到最上方。使用专用封顶舱时单独收好。</p></div>
<div><b>五触点与独立托板</b><p>定位键防反装，卡扣锁合，三点限位承力。托板支撑触点 PCB，五根软线连接主板。</p></div>
<div><b>六类基础数据</b><p>温度、相对湿度、照度、环境声级、三轴加速度、三轴角速度。声级经整机校准后才以 dBA 表示。</p></div>
<div><b>低位供电与被动散热</b><p>Type-C 口中心距桌面 13.5 mm。无屏、无实体按键、无电池，不设计大容量本地存储。含盖估重约 148 g。</p></div>
</div></div>
<div class="specs"><b>ESP32-S3</b><b>AHT20</b><b>VEML7700-TR</b><b>LSM6DS3TR-C</b><b>MSM261DDB020</b></div>
<p class="fine">当前进度　·　蓝牙基座 A0.2 原理图、M06 结构试摆和 BLE 数据接口草案。尚待制板、实物校准、上下舱互扰与长时间在线验证。以上场景为概念效果图。</p>
</section></div>
<section id="market" class="wrap"><div class="eyebrow">05　/　MARKET</div>
<h2>先帮值班人判断，何时值得回现场。</h2>
<p class="sub">首批面向有夜间测试、跨班交接或禁拍工位的团队。用户熟悉远程查看、收到提醒和回放事件。ENV-02 把这套体验带到设备与环境上，先用不采集图像的基座起步，再为具体任务增加专业舱。</p>
<div class="routes"><div><strong>熟悉的远程查看</strong><p><a href="https://www.mi.com/global/support/faq/details/KA-509023/" target="_blank" rel="noopener noreferrer">小米 C500 Dual</a> 已能在检测到移动或婴儿哭声等事件时提醒用户。工位用户同样需要知道，什么时候值得打开手机。</p></div><div><strong>已有企业方案</strong><p><a href="https://help.verkada.com/air-quality/configuration/integrate-verkada-cameras-with-air-quality-sensors" target="_blank" rel="noopener noreferrer">Verkada</a> 可把空气质量传感器与摄像头关联查看。环境数据和影像联动已有先例，市场机会在于把使用门槛降到单个工位。</p></div><div><strong>我们要验证的差异</strong><p>一台可自选传感器的桌面终端，让不允许录像的团队也能远程复盘。换任务时复用基座和数据格式，按需加舱。重点验证布置时间、误报次数和实际加购率。</p></div></div><div class="evidence">
<div><strong>54,340</strong><p>截至 2025 年末，中国获得 CMA 资质认定的检验检测机构数量。<a href="https://www.samr.gov.cn/rkjcs/sjdt/gzdt/art/2026/art_e6a29a1e9d4f46d59d3cd6c603d2d486.html" target="_blank" rel="noopener noreferrer">市场监管总局 ↗</a></p></div>
<div><strong>77.4%</strong><p>2025 年中国企业研发经费占全社会研发经费的比重。<a href="https://www.stats.gov.cn/sj/zxfbhjd/202610/t20261016_1965512.html" target="_blank" rel="noopener noreferrer">国家统计局 ↗</a></p></div></div>
<p class="small">这两项指标说明潜在客户所在行业的规模，不等同于可销售的台数、市场份额或收入预测。</p>
<div class="routes"><div><strong>为什么选模块化</strong><p>固定的一套空气指标已有<a href="https://shop.qingping.co/products/qingping-air-monitor" target="_blank" rel="noopener noreferrer">青萍空气检测仪 2</a>等产品。若只有单项需求，通用记录仪可能更经济。ENV-02 更适合经常更换实验内容的工位。</p></div>
<div><strong>差异在哪里</strong><p><a href="https://shop.m5stack.com/products/pm2-5-air-quality-kit" target="_blank" rel="noopener noreferrer">M5Stack</a> 已有颗粒物模块。ENV-02 应把投入放在即插识别、时间对齐、校准履历和数据交付，让非嵌入式团队也能上手。</p></div>
<div><strong>如何验证生意</strong><p>从基座与选配舱的一次性采购开始，优先验证付费试点。跨工位看板、权限和长期留存可选配，单机导出应保留本地使用路径。</p></div></div>
<div class="pilot"><b>建议首轮试点</b><p>邀请 3 家实验室和 2 家制造团队，各部署两个工位，连续运行四周。与原有流程对比部署用时、数据缺口、人工巡检次数、误提醒和定位异常用时。最后以付费续用和加购舱意愿决定下一批开发顺序。</p></div>
</section></main>
<footer><div class="wrap line"><span>ENV-02　/　M06　·　产品概念与选配演示</span><a href="#home">返回顶部 ↑</a></div></footer>
<script>const originalSheet='<!doctype html>'+document.documentElement.outerHTML;
@@script@@</script></body></html>
