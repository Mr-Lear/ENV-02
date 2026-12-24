<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ENV-02 / M07 旋锁样件</title>
<style>
*{box-sizing:border-box}body{margin:0;font:16px/1.6 "Microsoft YaHei",sans-serif;background:#f3f5f3;color:#163433}header{background:#0c2829;color:#f8fbfb}main,header div{max-width:1180px;margin:auto;padding:24px}header div,.row,nav{display:flex;align-items:center;justify-content:space-between;gap:8px}header div{padding-block:15px}header small{color:#a2e1cd}h1{font-size:clamp(25px,3.4vw,44px);letter-spacing:-.04em;line-height:1.3;margin:6px 0 22px}h2{font-size:22px;margin:4px 0 12px}article{display:grid;grid-template-columns:1.65fr 1fr;gap:16px}.card,figure{border-radius:18px;background:white;overflow:hidden;margin:0;border:1px solid #dfebe6}.view{background:radial-gradient(ellipse at center,#fff,#e2ebe9);position:relative}canvas{display:block;width:100%;height:clamp(330px,49vh,518px);touch-action:none;cursor:grab}canvas:active{cursor:grabbing}.badge{position:absolute;top:12px;left:16px;font-size:13px;pointer-events:none;color:#527067}.bar{padding:15px 20px}.side{padding:24px}button{font:inherit;font-size:14px;color:#17413f;background:#eaf1ee;cursor:pointer;border:0;border-radius:9px;padding:10px 16px}button.active,.main{color:#fff;background:#006c5c}button:disabled{opacity:.55}.small,small,p{color:#546965;font-size:14px}p{margin:6px 0 16px}nav{justify-content:flex-start;flex-wrap:wrap}.meter{width:100%;margin:19px 0 12px;accent-color:#087968}.space{margin:20px 0}#mode{color:#007462;font-weight:700}#v{font:bold 19px monospace}.tri{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:20px 0}figure img{display:block;width:100%;aspect-ratio:1.45;object-fit:cover}figcaption{padding:15px;font-size:14px}figcaption b{display:block;margin-bottom:4px}.side svg{display:block;width:100%;background:#102e2e;border-radius:12px}svg text{font:12px "Microsoft YaHei",sans-serif}.foot{padding:16px 22px}#fallback{width:100%}#hint{font-size:13px;margin:9px 0 0}.pill{color:#11756a;font-size:13px;letter-spacing:.12em}.act button{flex:1}.act{display:flex;gap:8px}#path{font-size:15px;min-height:48px}#eyes{position:absolute;bottom:12px;right:12px;background:#ffffffde;color:#05685c}#eyes.active{color:#fff;background:#0d5b53}
@media(max-width:800px){main,header div{padding:14px}article,.tri{grid-template-columns:1fr}.bar,.side{padding:14px}canvas{height:340px}.row{flex-wrap:wrap}button{font-size:13px;padding:9px 12px}#hint{font-size:12px}h1{margin-bottom:14px;text-wrap:balance}} </style>
<header><div><b>ENV-02　/　M07</b><small>旋锁接口　·　结构试样</small></div></header>
<main><h1>顺时针转 20° 锁定，<wbr>反向转回取下。</h1>
<article>
<section class="card">
<div class="view"><canvas id="cad"></canvas><img id="fallback" hidden src="@@assembled@@" alt="模块接口量规"><div class="badge">拖动旋转视角　/　滚轮缩放</div><button id="eyes">透视锁耳</button></div>
<div class="bar"><div class="row"><nav><button id="module" class="active">模块旋环</button><button id="cap">单机顶盖</button></nav><button id="reset">复位视角</button></div>
<input type="range" min="0" max="100" value="8" id="slide" class="meter" aria-label="从分离到锁止">
<div class="act"><button id="loose">↶ 解锁取下</button><button id="seat">垂直落座</button><button class="main" id="tight">顺拧锁定 ↷</button></div></div></section>
<section class="card side"><div class="row"><b id="mode"></b><span id="v"></span></div><p id="path"></p>
<svg viewBox="0 0 320 183" role="img" aria-label="锁耳沿圆周展开的侧视运动示意"><defs><pattern id="line" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 6L6 0" stroke="#8dd4c2" opacity=".4"/></pattern></defs>
<text x="17" y="21" fill="#b6d6d0">沿圆周展开　/　示意</text>
<path d="M16 90H53V149H270V90H304V166H16Z" fill="#4b7875"/>
<path d="M130 90H270V121H130Z" fill="#44726e"/><path d="M130 90H270V121H130Z" fill="url(#line)"/>
<text x="172" y="110" fill="white">承力台阶</text>
<g id="toe"><path d="M-27 0H27V57H-27Z" stroke="#ffbb61" stroke-dasharray="4 3" fill="none"/><rect x="-27" y="42" width="54" height="19" rx="2" fill="#ffb55b"/><path d="M-37 0H37" stroke="#74e5c4" stroke-width="8"/><circle cy="51" r="3" fill="#87551f"/></g>
<path d="M107 72H194l-8 -5m8 5 -8 5" fill="none" stroke="#b8ddd5" stroke-width="1.5"/>
<text x="134" y="62" fill="#b8ddd5">20°</text></svg>
<div class="space"><h2>最后一点阻力来自哪里？</h2><p>两颗弹簧钢珠滑进浅凹窝，给出到位感。反拧时越过定位点，再转到开口，锁耳就能垂直退出。</p><p>锁耳承担拔力，钢珠只负责防止误转。建议先试 0.18–0.30 N·m 的反拧手感。</p></div>
<div id="hint">断电操作。握住接缝下方，别用整叠模块作扳手。</div></section>
</article>
<div class="tri"><figure><img src="@@lid@@" alt="承座"><figcaption><b>01　共用承座</b>三处入口，一宽两窄。中间偏心键固定模块方向。</figcaption></figure>
<figure><img src="@@bottom@@" alt="反面锁耳"><figcaption><b>02　旋环背面</b>三只锁耳转入承力台阶下，金属触点不参与锁紧。</figcaption></figure>
<figure><img src="@@assembled@@" alt="带有绿色演示环的量规"><figcaption><b>03　到位标记</b>对齐前侧两条刻线。青色仅用于区分活动件。</figcaption></figure></div>
<div class="card foot"><b>样件边界</b><p>Ø96 mm，单机依旧高 32.5 mm。模块视图显示底部试配量规，顶面三孔用于试装。锁耳透视隐藏遮挡零件，运动以名义尺寸演示。解锁扭矩、寿命和触点压缩量均待样件验证。</p></div></main>
<script>
const $=s=>document.getElementById(s),canvas=$('cad'),gl=canvas.getContext('webgl2',{alpha:true,antialias:true})
let yaw=.35,pitch=.58,zoom=1,p=8,cap=false,peek=false,raf,meshes=[]
const raw=@@mesh@@
if(gl){
 const prog=gl.createProgram()
 const shader=(kind,src)=>{const s=gl.createShader(kind);gl.shaderSource(s,src);gl.compileShader(s);if(!gl.getShaderParameter(s,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(s));gl.attachShader(prog,s)}
 shader(gl.VERTEX_SHADER,`#version 300 es
 layout(location=0) in vec3 pos;
 layout(location=1) in vec3 norm;
 uniform vec3 eye;uniform vec3 up;uniform vec3 right;uniform vec2 scale;uniform vec3 pose;
 out vec3 normal;
 void main(){float c=cos(pose.x),s=sin(pose.x);mat3 r=mat3(c,s,0.,-s,c,0.,0.,0.,1.);
 vec3 v=r*pos/400.;v.z+=pose.y-29.;if(pose.z>0.&&v.z>-2.51)v.z+=pose.z;
 mat3 cam=transpose(mat3(right,up,eye));vec3 q=cam*v;
 gl_Position=vec4(q.xy*scale,-q.z/135.,1.);normal=cam*r*norm;}`)
 shader(gl.FRAGMENT_SHADER,`#version 300 es
 precision highp float;in vec3 normal;uniform vec3 paint;out vec4 f;
 void main(){vec3 n=normalize(normal);float lit=max(0.,dot(n,normalize(vec3(-.6,.84,.42))));
 float hi=pow(max(0.,dot(n,normalize(vec3(-.38,.43,1.)))),36.);
 float side=pow(max(0.,dot(n,normalize(vec3(1.,.4,.04)))),5.);
 f=vec4(paint*(.69+.33*lit+.1*n.z)+.12*hi+.16*side,1.);}`)
 gl.linkProgram(prog);if(!gl.getProgramParameter(prog,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(prog));gl.useProgram(prog)
 gl.enable(gl.DEPTH_TEST)
 const bytes=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0))
 meshes=raw.map(([name,color,v,n,ix])=>{const vao=gl.createVertexArray();gl.bindVertexArray(vao)
 function buf(type,arr){gl.bindBuffer(type,gl.createBuffer());gl.bufferData(type,arr,gl.STATIC_DRAW)}
 for(const [k,d,t] of [[0,v,gl.SHORT],[1,n,gl.BYTE]]){buf(gl.ARRAY_BUFFER,bytes(d));gl.enableVertexAttribArray(k);gl.vertexAttribPointer(k,3,t,false,0,0)}
 const elems=bytes(ix);buf(gl.ELEMENT_ARRAY_BUFFER,elems)
 return {name,vao,count:elems.length/4,col:color.match(/../g).map(x=>parseInt(x,16)/255)}})
 globalThis.U=Object.fromEntries(['right','eye','up','paint','pose','scale'].map(k=>[k,gl.getUniformLocation(prog,k)]))
}else{canvas.hidden=true;$('fallback').hidden=false;$('eyes').hidden=true;document.querySelector('.badge').textContent='静态预览 · 当前浏览器未开启 WebGL 2'}
function frame(){
 const q=Math.min(p/38,1),turn=Math.max(0,(p-38)/62),h=(1-q)*23,ang=(1-turn)*20*Math.PI/180
 $('slide').value=p
 $('mode').textContent=p<38?'对准入口':p<39?'落座 · 尚未锁定':p<99?'旋转中':'锁定 · 刻线重合'
 $('v').textContent=(turn*20).toFixed(1)+'° / 20°'
 $('path').textContent=cap?'握住基座，掌心压住顶盖轻转。顶盖没有电触点，可直接转动。':'托住下层，只转青色外环。中心定位键保持舱体、镜头和五针触点的方向。'
 $('toe').setAttribute('transform','translate('+(91+152*turn)+' '+(32+52*q)+')')
 if(!gl){$('fallback').src=cap?'@@capbottom@@':'@@assembled@@';return}
 const w=canvas.width,H=canvas.height,k=zoom*Math.min(w/118,H/119)
 gl.viewport(0,0,w,H);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT)
 const c=Math.cos(yaw),s=Math.sin(yaw),b=Math.sin(pitch),a=Math.cos(pitch)
 gl.uniform3f(U.eye,s*a,-c*a,b);gl.uniform3f(U.up,-s*b,c*b,a);gl.uniform3f(U.right,c,s,0);gl.uniform2f(U.scale,2*k/w,2*k/H)
 const d=82*Math.sin(ang/2),r=Math.sqrt(1.8**2-1.32**2),ball=Math.min(.27,h+(d>=r?-.48:d<=r/6?-.3+Math.sqrt(Math.max(0,.09-d*d)):1.02-Math.sqrt(2.25-(r-d)**2)))
 for(const m of meshes){let t=m.name,ear=t.startsWith('Ear'),pad=t.startsWith('Pad'),spin=ear||['Ring','Index','Cap'].includes(t),fixed=pad||['Core','Gauge'].includes(t)
 if((cap&&(fixed||t==='Ring'))||(!cap&&t==='Cap')||(peek&&['Cap','Gauge','Ring','Index','Core'].includes(t))||(!peek&&ear))continue
 gl.bindVertexArray(m.vao);gl.uniform3fv(U.paint,m.col)
 gl.uniform3f(U.pose,spin?ang:0,spin||fixed?h:t.startsWith('ball')?ball:0,t.startsWith('J70')?(cap?.8:Math.min(h,.8)):0)
 gl.drawElements(gl.TRIANGLES,m.count,gl.UNSIGNED_INT,0)}
}
function run(end){cancelAnimationFrame(raf);const start=p,t0=performance.now(),dur=Math.max(200,Math.abs(end-p)*20)
 function step(now){let u=Math.min(1,(now-t0)/dur);p=start+(end-start)*u*u*(3-2*u);frame();if(u<1)raf=requestAnimationFrame(step)}
 raf=requestAnimationFrame(step)}
$('slide').oninput=e=>{cancelAnimationFrame(raf);p=+e.target.value;frame()}
$('tight').onclick=()=>run(100);$('loose').onclick=()=>run(0);$('seat').onclick=()=>run(38)
for(const id of ['cap','module'])$(id).onclick=()=>{cap=id==='cap';$('cap').classList.toggle('active',cap);$('module').classList.toggle('active',!cap);frame()}
$('eyes').onclick=()=>{peek=!peek;$('eyes').classList.toggle('active',peek);pitch=peek?1.19:.58;frame()}
$('reset').onclick=()=>{pitch=.58;yaw=.35;zoom=1;peek=false;$('eyes').classList.remove('active');frame()}
let start
canvas.onpointerdown=e=>{canvas.setPointerCapture(e.pointerId);start=[e.clientX,e.clientY,yaw,pitch]}
canvas.onpointermove=e=>{if(!start)return;yaw=start[2]-(e.clientX-start[0])*.01;pitch=Math.max(-1.56,Math.min(1.56,start[3]+(e.clientY-start[1])*.01));frame()}
canvas.onlostpointercapture=()=>start=null
canvas.onwheel=e=>{e.preventDefault();zoom=Math.min(2.7,Math.max(.68,zoom*Math.exp(-e.deltaY*.001)));frame()}
function resize(){const ratio=Math.min(2,devicePixelRatio||1);canvas.width=canvas.clientWidth*ratio;canvas.height=canvas.clientHeight*ratio;frame()}
window.onresize=resize;resize()
</script></html>
