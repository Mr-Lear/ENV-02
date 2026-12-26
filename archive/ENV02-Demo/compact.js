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
$('save').onclick=()=>download(['ENV-02 · 概念配置',fullName(base,ids),$('quick').innerText,$('summary').textContent,$('verdict').textContent,...ids.map(k=>mods[k].name+'　'+mods[k].desc+'　'+valW(mods[k].ma)),'功耗为规划估算，硬件待验证。'].join('\r\n'),'ENV-02-'+bases[base].tag+'-选配.txt','text/plain')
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
