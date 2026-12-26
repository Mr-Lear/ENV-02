<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ENV-02 M09 · 五针旋转接口</title>
<style>*{box-sizing:border-box}body{margin:0;background:#eff3f2;color:#153433;font:16px/1.66 "Microsoft YaHei",sans-serif}header{background:#0b2929;color:white}main,header div{width:min(1130px,92%);margin:auto}header div,.row,nav{display:flex;gap:9px;justify-content:space-between;align-items:center;flex-wrap:wrap}header div{padding:16px 0}h1{font-size:clamp(24px,3.2vw,40px);margin:26px 0 17px}small,p{font-size:14px;color:#56706a;margin:7px 0}section,aside,figure{background:white;border-radius:18px;overflow:hidden;margin:0}article,.pair{display:grid;grid-template-columns:1.65fr 1fr;gap:15px}button{border:none;background:#eaf1ef;color:#145c54;font:inherit;font-size:14px;padding:10px 15px;border-radius:9px;cursor:pointer}.main,button[aria-pressed=true]{background:#007265;color:white}.screen{background:#0b302f;color:#fff;padding:18px 22px 5px}.screen small,header small{color:#abd8d3}svg{display:block;width:100%;font-family:Arial,sans-serif}.panel,aside,figcaption{padding:20px}#range{width:100%;accent-color:#128d78;cursor:pointer;margin:0}.steps{display:flex;justify-content:space-between;color:#54716e;font-size:12px;margin-bottom:14px}.deg{font:600 24px Consolas,monospace;color:#86f2cc}nav{justify-content:flex-start}aside h2{font-size:22px;margin:19px 0 10px}aside .row{padding:10px 0;border-bottom:1px solid #e2eeea;font-size:14px}.on{color:#007864}.off{color:#a06527}#info{margin-top:16px}footer{padding:19px 0 40px;font-size:13px;color:#546964}.pair{grid-template-columns:1fr 1fr;margin-top:16px}img{width:100%;display:block;aspect-ratio:1.5;object-fit:cover}figcaption b{display:block}#note{font-size:14px;margin-top:10px}#pinText{color:#8de8c7}.s{font-size:14px;color:#b0cfcb}a{color:#0c7566}#phase{font-weight:600}#count{font-size:13px}#guide{background:#eef5f1;font-size:13px;padding:10px 13px;border-radius:9px;margin-top:12px}#legend{color:#ddf2ef;font-size:13px;text-align:center;padding-bottom:8px}
@media(max-width:780px){article,.pair{grid-template-columns:1fr}aside,.panel,figcaption{padding:15px}.screen{padding:12px 8px 6px}button{font-size:13px;padding:9px 12px}header small{font-size:12px}.deg{font-size:18px}#legend{font-size:11px}.screen small{font-size:12px}h1{text-wrap:balance}aside h2{margin:12px 0 4px}#note{font-size:13px}}</style>
<header><div><strong>ENV-02　 /　 M09</strong><small>20° 旋锁　 ·　 五针接口</small></div></header>
<main><h1>模块旋转，五根针各走各的轨道。</h1>
<article><section><div class="screen"><div class="row"><small>从基座上方透视　·　后侧朝上</small><span id="degrees" class="deg"></span></div>
<svg viewBox="0 0 620 288" role="img" aria-label="五个固定白色针头与转动的金色接触轨道"><defs><linearGradient id="au" x2=".2" y2="1"><stop stop-color="#ffe2a3"/><stop offset="1" stop-color="#d49937"/></linearGradient><pattern id="grid" width="31" height="31" patternUnits="userSpaceOnUse"><path d="M31 0H0V31" fill="none" stroke="#366362" opacity=".6"/></pattern><clipPath id="crop"><rect width="620" height="288" rx="12"/></clipPath></defs>
<g clip-path="url(#crop)"><rect width="620" height="288" rx="12" fill="url(#grid)"/><path d="M310 10V275M45 144H575" stroke="#82bbb2" stroke-width="1" stroke-dasharray="4 6"/><g transform="translate(310 144)"><g id="copper"></g><g id="needles"></g></g></g></svg>
<div id="legend">● 白色为固定针尖　　<span style="color:#ffd989">━ 金色为模块接触区</span>　　虚线为针心轨迹</div></div>
<div class="panel"><input id="range" aria-label="顺时针旋转角度" type="range" min="0" max="20" step=".05" value="9.5"><div class="steps"><span>0°　落座</span><span>10°</span><span>20°　锁止</span></div><div class="row"><button id="back">↶ 反拧解锁</button><button id="pause">暂停</button><button id="go" class="main">顺拧锁定 ↷</button></div></div></section>
<aside><nav><button id="cold">原座 · 断电</button><button id="sense">增强 · 联锁</button></nav><h2 id="phase"></h2>
<div class="row"><span>轨迹覆盖</span><strong class="on">5 / 5</strong></div><div class="row"><span>外针累计滑距</span><b id="distance"></b></div><div class="row"><span>位置检测</span><b id="lock"></b></div><div class="row"><span>扩展供电</span><b class="off" id="power"></b></div>
<p id="info"></p><div id="guide">只模拟几何与控制时序。当前样机装拆前需断电并确认端口已放电。</div></aside></article>
<div class="pair"><figure><img src="@@contact@@" alt="上舱底面弧形触点和一体遮光片"><figcaption><b>上舱底面　 /　四段弧面和一个中心盘</b><p>此图从底面看，左右与上方透视图相反。右侧金色长弧是供电，左侧长弧是枚举。接触板随整个模块一起转。</p></figcaption></figure><figure><img src="@@deck@@" alt="下层承座及内部的光电检测槽"><figcaption><b>下层承座　 /　五根弹簧针固定</b><p>增强版在内圈前方增加一道遮光槽，舱底遮光片随旋转经过两路光门。外形、顶盖和机械锁耳不变。</p></figcaption></figure></div>
<footer>单机 Ø96 × 32.5 mm　·　接触区名义最小间隙 0.60 mm　·　示意图显示装配方向，投板请核对铜面与镜像。</footer>
</main>
<script>
const $=x=>document.getElementById(x),deg=Math.PI/180
function pos(x,a){return [x*31*Math.cos(a*deg),-x*31*Math.sin(a*deg)].join(' ')}
const xx=[-6,-3,0,3,6],names=['+5 V','GND','485 A','485 B','ENUM']
$('copper').innerHTML=xx.map(x=>x?'<path d="M'+pos(x,-22)+' A'+Math.abs(x)*31+' '+Math.abs(x)*31+' 0 0 0 '+pos(x,2)+'" stroke="url(#au)" fill="none" stroke-width="74.4" stroke-linecap="round"/><path d="M'+pos(x,-20)+' A'+Math.abs(x)*31+' '+Math.abs(x)*31+' 0 0 0 '+pos(x,0)+'" stroke="#875511" fill="none" stroke-width="2" stroke-dasharray="5 4"/>':'<circle r="37.2" fill="#edbd64"/>').join('')
$('needles').innerHTML=xx.map((x,i)=>'<g transform="translate('+x*31+' 0)"><circle r="14" fill="white" stroke="#0b302f" stroke-width="3"/><circle r="3" fill="#39746b"/><text text-anchor="middle" y="-113" fill="white" font-size="18">'+names[i]+'</text><text text-anchor="middle" y="121" fill="#a8cbc7" font-size="15">J70'+(i+1)+'</text></g>').join('')
let sense=true,anim,delay,enabled=false
function update(){
const a=+$('range').value,stop=a>=19.999,valid=a>18.95
$('degrees').textContent=a.toFixed(2)+'°'
$('copper').setAttribute('transform','rotate('+(a-20)+')')
$('distance').textContent=(a*6*deg).toFixed(2)+' mm'
$('phase').textContent=stop?'机械到位':a===0?'已落座，可垂直取下':'锁耳在槽内'
$('lock').textContent=!sense?'无检测':valid?'A 遮 · B 通':'A 遮 · B 遮'
$('power').textContent=!sense?'手动保持断电':enabled?'允许使能 · 模拟':stop?'等待确认':'关闭指令'
$('power').className=enabled?'on':'off'
$('info').textContent=!sense?'沿用 M08 基座。先断电，锁定后再接电。拆卸前先关电，等待放电。':enabled?'假设已通过位置、稳定时间和供电检查。反拧离开检测窗口后，硬件立即撤销使能。':stop?'模拟锁定位稳定确认。真实电路还需通过电源及故障检查。':'装入或旋转期间不启动负载。撤销使能后仍需给电容留出放电时间。'
}
function halt(){cancelAnimationFrame(anim);clearTimeout(delay)}
function waitOn(){clearTimeout(delay);if(sense&&+$('range').value===20&&!enabled)delay=setTimeout(()=>{enabled=true;update()},350)}
function set(a){$('range').value=a;if(!sense||+$('range').value<=18.95)enabled=false;update();waitOn()}
function move(end){halt();let start=+$('range').value,t=performance.now(),d=Math.max(320,Math.abs(start-end)*116);function tick(now){let u=Math.min(1,(now-t)/d);set(start+(end-start)*u);if(u<1)anim=requestAnimationFrame(tick)}anim=requestAnimationFrame(tick)}
$('range').oninput=()=>{halt();set(+$('range').value)}
$('back').onclick=()=>move(0);$('go').onclick=()=>move(20);$('pause').onclick=()=>{halt();waitOn()}
function mode(b){halt();enabled=false;sense=b;$('cold').setAttribute('aria-pressed',!sense);$('sense').setAttribute('aria-pressed',sense);set(+$('range').value)}
$('sense').onclick=()=>mode(true);$('cold').onclick=()=>mode(false);mode(true)
</script></html>
