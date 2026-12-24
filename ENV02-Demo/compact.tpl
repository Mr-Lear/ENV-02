<div class="shade"><section id="build" class="wrap">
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
