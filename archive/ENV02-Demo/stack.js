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

