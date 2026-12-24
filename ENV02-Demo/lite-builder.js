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
const gap=separated?33:0,heights=parts.map(k=>k==='base'?72:k==='lid'?9:mods[k].h*2.48)
const total=heights.reduce((a,b)=>a+b,0)+gap*(parts.length-1)
const frame=Math.max(420,total+102);svg.setAttribute('viewBox','0 '+(210-frame/2)+' 460 '+frame);let y=210+total/2,html=svgBase+`<ellipse cx="213" cy="${y+18}" rx="164" ry="35" fill="url(#shadow)"/>`;
if(separated)html+=`<path d="M213 ${y-total}V${y}" stroke="#718f88" stroke-dasharray="5 5"/>`
parts.forEach((k,i)=>{
const h=heights[i];y-=h;
const txt=k==='lid'?'顶盖':k==='base'?bases[base].tag:mods[k].name.replace('颗粒物','PM')
html+=`<g transform="translate(213 ${y})"><g class="piece" data-layer="${k}">${layer(k,h)}<path d="M132 ${h/2}H150" stroke="#62847b"/><text x="156" y="${h/2+5}" font-size="16" fill="#2e5c55" font-weight="600">${txt}</text></g></g>`;y-=gap
})
svg.innerHTML=html
if(animate&&!reduced)many('#tower .piece').forEach((p,i)=>{if(!i)return;p.animate([{transform:'translateY(-90px)',opacity:0},{transform:'translateY(-25px)',opacity:1,offset:.52},{transform:'translateY(0)',opacity:1}],{duration:620,delay:Math.min(180,1100/parts.length)*(i-1),fill:'backwards',easing:'cubic-bezier(.18,.7,.2,1)'})})
$('explode').textContent=separated?'合上查看 ↙':'分解查看 ↗'
}
const allKit=['co2','voc','pm','dp','probe','baro','cam','hcho','mag','co','o3','light']
const valW=ma=>(ma/200).toFixed(2)+' W'
function plan(){
 let sum=0,peak=0,height=32.5
 ids.forEach(k=>{const m=mods[k];peak=Math.max(peak,sum+m.peak);sum+=m.ma;height+=m.h})
 const parts=['base',...ids];if(!ids.includes('light'))parts.push('lid')
 const usb=base==='usb',input=usb?+($('power').value):15,limit=Math.min(10,Math.max(0,input-(usb?2.5:5)))*200
 const source=usb?'USB 主机'+(input?' '+input+' W':' · 供电待确认'):'独立电源 15 W'
 return {parts,sum,peak,height,input,limit,source}
}
function render(msg='',animate=true){
 generation++
 const {sum,peak,height,input,limit,source}=plan(),over=peak>limit&&input>0
 $('firstAction').textContent=document.documentElement.dataset.kitState?'查看选定组合 ↗':'选配设备 ↗'
 $('productName').textContent=bases[base].name+'　·　'+ids.length+' 舱'
 $('usbPort').hidden=base!=='usb'
 $('shareNote').textContent=''
 many('[data-base]').forEach(el=>el.setAttribute('aria-pressed',el.dataset.base===base))
 many('[data-mod]').forEach(el=>{const selected=ids.includes(el.dataset.mod);el.setAttribute('aria-pressed',selected);el.querySelector('i').textContent=selected?'✓':'＋'})
 $('quick').innerHTML='<b>扩展舱 '+valW(sum)+'</b><span>高 '+height.toFixed(1)+' mm</span>'
 $('loadBar').style.width=limit?Math.min(sum/limit*100,100)+'%':'0'
 $('loadBar').style.background=over?'#d79640':'#088267'
 $('verdict').className=over||!input?'warn':''
 $('verdict').textContent=!input?'请确认 USB 端口能提供的功率。':over?'超过主机预算，可换高功率端口或无线基座。':source+'　·　扩展预算 '+limit/200+' W（规划）'
 $('summary').textContent='持续 '+valW(sum)+'　/　分时启动峰值 '+valW(peak)+'　/　'+source
 $('layout').innerHTML=ids.map((k,i)=>'<div><b>'+(i+1)+'　'+mods[k].name+'</b><small>'+valW(mods[k].ma)+'</small><span>'+['下移','上移'].map((txt,j)=>'<button data-offset="'+(2*j-1)+'" data-pos="'+i+'" '+(mods[k].top||(j?i===ids.length-1||mods[ids[i+1]]?.top:i===0)?'disabled':'')+' aria-label="'+mods[k].name+txt+'">'+(j?'↑':'↓')+'</button>').join('')+'</span></div>').join('')
 many('[data-offset]').forEach(el=>el.onclick=()=>{halt();const i=+el.dataset.pos,j=i+(+el.dataset.offset);[ids[i],ids[j]]=[ids[j],ids[i]];render()})
 draw(animate)
}
function halt(){clearInterval(tourTimer);tourTimer=null;$('tour').textContent='▶ 自动装配'}
function toggle(k){
 halt();if(ids.includes(k))ids=ids.filter(x=>x!==k)
 else{ids.push(k);ids.sort((a,b)=>Number(!!mods[a].top)-Number(!!mods[b].top))}
 render()
}
function move(){stopWatch();stop();$('build').scrollIntoView({behavior:reduced?'auto':'smooth'});const seq=generation;setTimeout(()=>{if(seq===generation)draw()},500)}
function loadKit(list,name,b='wifi'){halt();base=b;ids=list.slice();separated=false;render('',false);move()}
function preset(i){const j=jobs[i];loadKit(j.ids,j.tab,j.base)}
$('choices').innerHTML=Object.entries(bases).map(([k,b])=>'<button data-base="'+k+'">'+b.name+'<small>'+b.hint+'</small></button>').join('')
$('mods').innerHTML=Object.entries(mods).map(([k,m])=>'<button data-mod="'+k+'" title="'+m.desc+'"><i>＋</i><b>'+m.name.replace('舱','')+'</b></button>').join('')
many('[data-base]').forEach(el=>el.onclick=()=>{halt();base=el.dataset.base;render('',false)})
many('[data-mod]').forEach(el=>el.onclick=()=>toggle(el.dataset.mod))
$('reset').onclick=()=>{halt();ids=[];separated=false;render()}
$('power').onchange=()=>{halt();render('',false)}
$('explode').onclick=()=>{halt();separated=!separated;draw()}
$('bigKit').onclick=()=>loadKit(allKit,'',base)
$('save').onclick=()=>download(['ENV-02 · 概念配置',fullName(base,ids),$('quick').textContent,$('summary').textContent,$('verdict').textContent,...ids.map(k=>mods[k].name+'　'+mods[k].desc+'　'+valW(mods[k].ma)),'功耗为规划估算，硬件待验证。'].join('\r\n'),'ENV-02-'+bases[base].tag+'-选配.txt','text/plain')
$('tour').onclick=()=>{
 if(tourTimer)return halt()
 stopWatch();stop();separated=false;ids=[];render();$('tour').textContent='Ⅱ 停止装配'
 let step=0
 tourTimer=setInterval(()=>{ids=allKit.slice(0,++step);render('',false);const last=many('#tower .piece')[ids.length];if(!reduced)last.animate([{transform:'translateY(-55px)',opacity:0},{transform:'translateY(0)',opacity:1}],{duration:480});if(step===allKit.length)halt()},780)
}
function sheetState(){return encodeURIComponent(JSON.stringify([base,ids,$('power').value]))}
const savedState=document.documentElement.dataset.kitState
if(savedState){
 try{
 const [m,list,supply]=JSON.parse(decodeURIComponent(savedState))
 if(Object.keys(bases).includes(m)&&Array.isArray(list)&&list.length<=Object.keys(mods).length&&new Set(list).size===list.length&&(!list.includes('light')||list.at(-1)==='light')&&list.every(k=>Object.keys(mods).includes(k))&&['0','4.5','7.5','15'].includes(supply)){
 base=m;ids=list.slice();$('power').value=supply
 document.querySelector('.kicker').textContent='ENV-02　/　已选方案'
 document.querySelector('.hero p').textContent=bases[base].name+' · '+ids.length+' 只传感舱 · '+plan().source
 }
 }catch{}
}
$('make').onclick=()=>{
 halt()
 const copy=originalSheet.replace(/data-kit-state="[^"]*"/,'data-kit-state="'+sheetState()+'"')
 download(copy,'ENV-02-'+bases[base].tag+'-'+(ids.join('-')||'core')+'-选配手册.html','text/html')
 $('shareNote').textContent='已生成单文件 HTML，可离线转发。'
}
render('',false)
