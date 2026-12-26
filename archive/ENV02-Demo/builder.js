let base="wifi",ids=["co2","voc","probe","cam"],separated=false,tourTimer,tourStep=-1,generation=0;
const svgBase='<defs><linearGradient id="shell"><stop stop-color="#aca89d"/><stop offset=".09" stop-color="#e0dbd2"/><stop offset=".31" stop-color="#faf8f2"/><stop offset=".68" stop-color="#e6e2d9"/><stop offset=".94" stop-color="#c3bfb7"/><stop offset="1" stop-color="#938e87"/></linearGradient><linearGradient id="rim"><stop stop-color="#55616a"/><stop offset=".22" stop-color="#c4cccd"/><stop offset=".55" stop-color="#8d9a9f"/><stop offset=".88" stop-color="#697276"/><stop offset="1" stop-color="#adb5b4"/></linearGradient><linearGradient id="metal" x2="1" y2="1"><stop stop-color="#f0f2ef"/><stop offset="1" stop-color="#89979e"/></linearGradient><radialGradient id="lens"><stop stop-color="#1b2b40"/><stop offset=".5" stop-color="#426f7c"/><stop offset=".72" stop-color="#0f1d27"/><stop offset="1" stop-color="#111719"/></radialGradient><radialGradient id="shadow"><stop stop-color="#082526" stop-opacity=".38"/><stop offset="1" stop-color="#082526" stop-opacity="0"/></radialGradient></defs>';
function layer(k,h){
let lid=k==='lid',part=mods[k],w=128,r=29,mid=r+h*.53;
let face=`<path d="M-128 0 v${h} a128 29 0 0 0 256 0 V0Z" fill="url(#${lid?'rim':'shell'})" stroke="#58605d" stroke-width=".8"/><ellipse rx="128" ry="29" fill="${lid?'url(#metal)':'#e6e2d8'}" stroke="#9faaa7"/>`;
if(!lid&&!part?.top)face+='<ellipse rx="58" ry="14" fill="#b1b1a9"/><ellipse rx="55" ry="11" cy="2" fill="#deddd6"/>'+[-2,-1,0,1,2].map(i=>`<rect x="${8*i-2}" y="-5" width="4" height="8" fill="#b07820" rx="2"/><circle cx="${8*i}" cy="-5" r="2" fill="#ffcf78"/>`).join('');
function slots(x0,n,length){
let s='';
for(let i=0;i<n;i++){
const x=x0+i*6,y=mid-r+r*Math.sqrt(1-x*x/(w*w));
if(k==='pm'||k==='baro'||k==='mag'||k==='light'){
for(let j=-length;j<=length;j++)s+=`<circle cx="${x}" cy="${y+j*5}" r="1.36" fill="#4c514c"/>`
}else s+=`<rect x="${x-1.6}" y="${y-length*.5}" width="3.2" height="${length}" rx="1.6" fill="#4d504d"/>`
}return s}
if(k==='base'){
face+=`<path d="M-128 ${h-9}a128 29 0 0 0 256 0 v9a128 29 0 0 1-256 0Z" fill="url(#rim)"/><rect x="-66" y="${mid-9}" width="24" height="18" rx="8" fill="#243236"/><circle cx="-8" cy="${mid+12}" r="3" fill="#263239"/>`+slots(78,7,22);
}else if(k==='ring'){
face+='<path d="M-128 0v'+h+'a128 29 0 0 0 256 0V0a128 29 0 0 1-256 0" fill="#147467"/><path d="M-198 30H-96" stroke="#375052" stroke-width="6" stroke-linecap="round"/><rect x="-116" y="22" width="26" height="14" rx="4" fill="#16383a"/><text x="0" y="49" text-anchor="middle" font-size="12" font-weight="bold" fill="#b2ffe1">5 V　IN</text>'
}else if(k==='cam'){
face+=`<circle cx="-29" cy="${mid}" r="20" fill="#6e7071"/><circle cx="-29" cy="${mid}" r="18" fill="url(#lens)"/><circle cx="-34" cy="${mid-6}" r="3" fill="#c1f7fb"/><rect x="12" y="${mid-5}" width="35" height="10" rx="5" fill="#515957"/><rect x="26" y="${mid-6}" width="22" height="12" rx="6" fill="#262929"/>`+slots(88,5,20)
}else if(!lid){
const n=k==='pm'?3:k==='baro'?0:k==='mag'?1:k==='light'?2:Math.min(25,h*.5)
face+=slots(-112,10,n)+slots(58,10,n)+`<text x="0" y="${mid+4}" text-anchor="middle" font-size="12" font-family="Arial" font-weight="bold" fill="#444f50">${part.code}</text>`
if(k==='light')face+='<ellipse rx="117" ry="26" fill="url(#lens)"/><ellipse rx="40" ry="13" fill="#84a2a7" opacity=".55"/>'
}
return face}
function draw(animate=true){
const svg=$('tower'),parts=plan().parts
const gap=separated?33:0,heights=parts.map(k=>k==='base'?72:k==='lid'?9:k==='ring'?ring.h*2.48:mods[k].h*2.48)
const total=heights.reduce((a,b)=>a+b,0)+gap*(parts.length-1)
const frame=Math.max(420,total+102);svg.setAttribute('viewBox','0 '+(210-frame/2)+' 460 '+frame);let y=210+total/2,html=svgBase+`<ellipse cx="213" cy="${y+18}" rx="164" ry="35" fill="url(#shadow)"/>`;
if(separated)html+=`<path d="M213 ${y-total}V${y}" stroke="#718f88" stroke-dasharray="5 5"/>`
parts.forEach((k,i)=>{
const h=heights[i];y-=h;
const txt=k==='ring'?'独立供电':k==='lid'?'顶盖':k==='base'?bases[base].tag:mods[k].name.replace('颗粒物','PM')
html+=`<g transform="translate(213 ${y})"><g class="piece" data-layer="${k}">${layer(k,h)}<path d="M132 ${h/2}H150" stroke="#62847b"/><text x="156" y="${h/2+5}" font-size="13" fill="#2e5c55" font-weight="600">${txt}</text></g></g>`;y-=gap
})
svg.innerHTML=html
if(animate&&!reduced)many('#tower .piece').forEach((p,i)=>{if(!i)return;p.animate([{transform:'translateY(-90px)',opacity:0},{transform:'translateY(-25px)',opacity:1,offset:.52},{transform:'translateY(0)',opacity:1}],{duration:620,delay:Math.min(180,1100/parts.length)*(i-1),fill:'backwards',easing:'cubic-bezier(.18,.7,.2,1)'})})
$('explode').textContent=separated?'合上查看 ↙':'分解查看 ↗'
}
function bar(label,v,max,display){
return `<div class="metric"><div class="line"><span>${label}</span><b>${display}</b></div><div class="meter"><i style="width:${Math.min(v/max*100,100)}%;background:${v>max?'#c06024':'#079276'}"></i></div></div>`}
function render(msg='',animate=true){
generation++;const b=bases[base],power=$('power').value
$('shareNote').textContent='下载保留当前选配的单文件 HTML，适合转发给同事或客户。'
$('firstAction').innerHTML=document.documentElement.dataset.kitState?'查看选定组合 <b>↗</b>':'选配设备 <b>↗</b>'
$('productName').textContent='ENV-02　/　'+b.tag

$('baseHint').textContent=b.hint
$('message').textContent=msg
many('[data-base]').forEach(el=>{el.setAttribute('aria-pressed',el.dataset.base===base);if(el.querySelector('.choose'))el.querySelector('.choose').textContent=el.dataset.base===base?'✓ 正在使用 · 查看组合':'选择此版本　↗'})
many('[data-mod]').forEach(el=>{let selected=ids.includes(el.dataset.mod);el.setAttribute('aria-pressed',selected);el.querySelector('i').textContent=selected?'✓':'＋'})
showSegments(msg)
draw(animate)
}
function halt(){clearInterval(tourTimer);tourTimer=null;tourStep=-1;$('tour').textContent='▶ 自动演示换舱';$('tourNote').textContent='自由模式 · 点击舱名添加或移除'}
let starts=[]
const ring={name:'供电环',max:800,peak:950,h:12}
const big=['co2','voc','pm','dp','probe','baro','cam','light']
function plan(){
 const b=bases[base],power=$('power').value,feed=$('feed').value
 let segments=[],parts=['base'],height=32.5,sum=0
 function next(source,limit){let g={source,limit,keys:[],steady:0,peak:0};segments.push(g);return g}
 let group=next('基座段',power==='3'?b:{max:0,peak:0})
 for(const k of ids){
 const m=mods[k],over=group.steady+m.ma>group.limit.max||group.steady+m.peak>group.limit.peak
 if(feed==='auto'&&over||feed==='manual'&&starts.includes(k)){
 parts.push('ring');height+=ring.h;group=next('独立段 '+segments.length,ring)}
 group.keys.push(k);parts.push(k)
 group.peak=Math.max(group.peak,group.steady+m.peak)
 group.steady+=m.ma;sum+=m.ma;height+=m.h
 }
 if(!ids.includes('light'))parts.push('lid')
 return {segments,parts,height,sum}
}
function showSegments(msg){
 const {segments,parts,height,sum}=plan(),supply=$('power').value,count=segments.length-1
 const startsHere=segments.slice(1).map(g=>g.keys[0])
 const warnings=[],tips=[]
 const total=height.toFixed(1)+' mm　·　'+count+' 只供电环'
 $('qty').textContent='已选 '+ids.length+' 舱'
 $('quick').innerHTML='<b>'+ids.length+' 舱　·　'+total+'</b><a href="#bill">调整顺序与供电 ↓</a>'
 $('order').innerHTML='<span>自下而上</span><b>基座</b>'+ids.map(k=>(startsHere.includes(k)?'<span class="powerTag">⚡ 供电环</span>':'')+'<button data-drop="'+k+'" aria-label="移除'+mods[k].name+'">'+mods[k].name+' ×</button>').join('')
 many('[data-drop]').forEach(el=>el.onclick=()=>toggle(el.dataset.drop))
 $('layout').innerHTML=!ids.length?'':'<h3>03　层序与独立供电</h3><p class="small">从下往上安装。勾选某一层，在它下方加一只独立供电环，直到下一只环为止。手动修改将保留其余分段。</p><div class="layers">'+ids.map((k,i)=>'<div><b>'+(i+1)+'　'+mods[k].name+'</b><span>'+['下移','上移'].map((txt,j)=>'<button data-offset="'+(2*j-1)+'" data-pos="'+i+'" '+(mods[k].top||(j?i===ids.length-1||mods[ids[i+1]]?.top:i===0)?'disabled':'')+' aria-label="'+mods[k].name+txt+'">'+(j?'↑':'↓')+'</button>').join('')+'</span><label><input type="checkbox" data-split="'+k+'" '+(startsHere.includes(k)?'checked':'')+'>独立供电</label></div>').join('')+'</div><button class="subtle" id="optimize">恢复自动分段 ↻</button>'
 if($('optimize'))$('optimize').onclick=()=>{halt();$('feed').value='auto';starts=[];render()}
 many('[data-offset]').forEach(el=>el.onclick=()=>{halt();const i=+el.dataset.pos,j=i+(+el.dataset.offset);[ids[i],ids[j]]=[ids[j],ids[i]];render('已调整装配顺序。')})
 many('[data-split]').forEach(el=>el.onchange=()=>{halt();$('feed').value='manual';starts=many('[data-split]:checked').map(c=>c.dataset.split);render('切换为手动分段。')})
 $('summary').innerHTML='<strong>'+fullName(base,ids)+'</strong>Ø96 × '+total+'　·　共 '+(count+1)+' 路电源　·　扩展舱持续功耗约 '+(sum*.005).toFixed(2)+' W'
 $('meters').innerHTML=segments.map(g=>{
 const over=g.steady>g.limit.max||g.peak>g.limit.peak
 if(over)warnings.push(g.source+'超出预算，建议增加供电环或启用自动分段。')
 return '<article class="segment'+(over?' over':'')+'"><b>'+g.source+'</b>　'+(g.keys.map(k=>mods[k].code).join(' · ')||'未带扩展负载')+(g.limit.max?bar('持续电流',g.steady,g.limit.max,g.steady+' / '+g.limit.max+' mA')+bar('分时启动',g.peak,g.limit.peak,g.peak+' / '+g.limit.peak+' mA'):'<p>基座不向上供电</p>')+'</article>'}).join('')
 if(supply==='0')warnings.push('基座供电能力未知，须先确认基座本身的供电。')
 if(ids.length>2)tips.push('超出首轮两舱试验范围，需验证锁止、抗倾倒、散热和总线时序。')
 if(ids.includes('pm'))tips.push('颗粒物风扇可能影响声振，建议分时采样。')
 if(ids.includes('cam'))tips.push('视觉舱独立联网，同步需授权与时钟对齐。')
 if(ids.includes('mag'))tips.push('复核配重与电流产生的磁场干扰。')
 if(ids.some(k=>['hcho','o3','co','voc'].includes(k)))tips.push('气体舱需独立标定及交叉干扰验证，不作安全报警。')
 $('verdict').className=warnings.length?'warn':''
 $('verdict').textContent=(warnings.join(' ')||'按假设的供电条件，各段电流均在预算内。仅供规划。')+' '+tips.join(' ')
 $('save').textContent=warnings.length?'保存待调整清单 ↓':'保存方案 TXT ↓'
 $('message').textContent=msg
 $('quick').classList.toggle('over',!!warnings.length)
 if(warnings.length)$('quick').querySelector('a').textContent='检查供电 ↓'
}
function toggle(k){
 halt();if(ids.includes(k)){ids=ids.filter(x=>x!==k);starts=starts.filter(x=>x!==k)}
 else{ids.push(k);ids.sort((a,b)=>Number(!!mods[a].top)-Number(!!mods[b].top))}
 render()
}
function loadKit(list,name,split=[]){
 halt();base='wifi';ids=list.slice();starts=split.slice();$('feed').value=starts.length?'manual':'auto';separated=false;render('已载入'+name+'，请核对供电条件。',false);move()
}
$('bigKit').onclick=()=>loadKit(big,'八舱组合')
$('feed').onchange=()=>{halt();starts=$('feed').value==='manual'?many('[data-split]:checked').map(c=>c.dataset.split):[];render()}

function move(){stopWatch();stop();$('build').scrollIntoView({behavior:reduced?'auto':'smooth',block:'start'});const seq=generation;setTimeout(()=>{if(seq===generation)draw()},520)}
function preset(index){halt();const j=jobs[index];base=j.base;ids=j.ids.slice();starts=[];$('feed').value='auto';separated=false;render('已载入「'+j.tab+'」组合。保持所选供电档位。',false);move()}
function choose(key,scroll){halt();base=key;render('',!scroll);if(scroll)move()}
$('choices').innerHTML=Object.entries(bases).map(([k,b])=>`<button data-base="${k}">${b.name}</button>`).join('')
$('comparison').innerHTML=Object.entries(bases).map(([k,b])=>`<button data-base="${k}"><div class="label">${b.type}</div><strong>${b.name}</strong><article>${b.desc}</article>${bar('扩展预算',b.max,800,(b.max*.005).toFixed(1)+' W')}${bar('假设有效速率',b.rate,200,b.rate+' kB/s')}<small>传输 100 kB 约需 ${100/b.rate} 秒</small><span class="choose"></span></button>`).join('')
$('mods').innerHTML=Object.entries(mods).map(([k,m])=>`<button data-mod="${k}"><i>＋</i><b>${m.name}${m.top?' · 封顶':''}</b><small>${m.desc}</small><small>+${m.h} mm · ${m.ma} / ${m.peak} mA</small></button>`).join('')
many('[data-base]').forEach(b=>b.onclick=()=>choose(b.dataset.base,b.parentElement.id==='comparison'))
many('[data-mod]').forEach(b=>b.onclick=()=>toggle(b.dataset.mod))
many('[data-kit]').forEach(b=>b.onclick=()=>preset(+b.dataset.kit))
$('reset').onclick=()=>{halt();ids=[];starts=[];$('feed').value='auto';separated=false;render()}
$('power').onchange=()=>{halt();render('',false)}
$('replay').onclick=()=>{halt();separated=false;draw()}
$('explode').onclick=()=>{halt();separated=!separated;draw()}
$('save').onclick=()=>download(['ENV-02 / 概念选配单 · 未经实机验证',fullName(base,ids),$('summary').innerText,$('power').selectedOptions[0].textContent,$('feed').selectedOptions[0].textContent,$('meters').innerText,$('verdict').textContent,'基础通道：温湿度、照度、声级、加速度、角速度',...plan().parts.filter(k=>!['base','lid'].includes(k)).map(k=>k==='ring'?'独立供电环 · 外接 5 V 供电':mods[k].name+'　'+mods[k].desc+'　持续 / 启动 '+mods[k].ma+' / '+mods[k].peak+' mA'),bases[base].hint,'上舱按清单由下向上安装。功率和模块尺寸为方案试算。'].join('\r\n'),'ENV-02-'+bases[base].tag+'-选配.txt','text/plain')
const tour=[
[[],'早班 · 单机采集声光与温湿度，建立工位基线。'],
[['voc'],'换料 · 加入 VOC 舱，观察挥发物变化。'],
[['voc','pm'],'加工 · 再加颗粒物，辨别粉尘与挥发物的不同趋势。'],
[['voc','pm','co2','probe','cam'],'换班 · 加入 CO₂、接触温度与视觉舱，自动分段供电。'],
[big,'夜班 · 八舱值守，查看独立供电环与各段负载。']
]
$('tour').onclick=()=>{
if(tourTimer)return halt()
stopWatch();stop();starts=[];$('feed').value='auto';base='wifi';separated=false;tourStep=0;$('tour').textContent='Ⅱ 停止演示'
function step(){
if(tourStep===tour.length){halt();$('tourNote').textContent='演示结束 · 保留夜班组合，可继续改装';return}
const [list,note]=tour[tourStep++];ids=list.slice();$('tourNote').textContent=tourStep+'/5　'+note;render()
}
step();tourTimer=setInterval(step,3400)
}
function sheetState(){return encodeURIComponent(JSON.stringify([base,ids,$('power').value,$('feed').value,starts]))}
const savedState=document.documentElement.dataset.kitState
if(savedState){
try{
const [m,list,supply,f='auto',r=[]]=JSON.parse(decodeURIComponent(savedState))
if(Object.keys(bases).includes(m)&&Array.isArray(list)&&list.length<=Object.keys(mods).length&&new Set(list).size===list.length&&['auto','manual','base'].includes(f)&&Array.isArray(r)&&r.every(k=>list.includes(k))&&(!list.includes('light')||list.at(-1)==='light')&&list.every(k=>Object.keys(mods).includes(k))&&['0','1','3'].includes(supply)){
base=m;ids=list.slice();starts=r.slice();$('feed').value=f;$('power').value=supply
document.querySelector('.kicker').textContent='ENV-02　/　已选方案'
document.querySelector('.hero p').textContent=bases[base].name+' · 已选 '+ids.length+' 只传感舱，配 '+(plan().segments.length-1)+' 只供电环。点击「查看选定组合」核对装配顺序与供电。'
}
}catch{}
}
$('make').onclick=()=>{
halt()
const copy=originalSheet.replace(/data-kit-state="[^"]*"/,'data-kit-state="'+sheetState()+'"')
download(copy,'ENV-02-'+bases[base].tag+'-'+(ids.join('-')||'core')+'-选配手册.html','text/html')
$('shareNote').textContent='已请求下载这套方案。转发新 HTML 即可，文件不会上传到服务器。'
}
render('',false)

