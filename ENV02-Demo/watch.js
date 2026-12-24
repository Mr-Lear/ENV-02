let mode='all',watchTimer,reviewed=false
const at=t=>'02:'+String(30+t).padStart(2,'0')
const logSignals=[
['台面振动','mg',i=>[18,19,18,17,18,19,18,5,3,3,4,3,4,3,3,4,3,3,4,3,3][i]],
['环境声级','dBA',i=>[59,58,59,58,59,60,59,45,42,43,42,42,42,43,42,43,42,42,43,42,42][i]],
['机壳温度','°C',i=>+(32+(i<9?0:Math.min(8.2,(i-9)*1.15))).toFixed(1)]
]
const observed=t=>logSignals.map(([name,unit,fn])=>name+' '+fn(t)+' '+unit).join('　')
function watchFrame(){
const t=+$('minute').value,pic=mode==='pic',hidden=mode==='data',alert=!pic&&t>=8,hot=t>=13
many('[data-view]').forEach(el=>el.setAttribute('aria-pressed',el.dataset.view===mode))
$('watchClock').textContent=at(t)
$('state').textContent=pic?'外部机位 · 静帧':t<7?'基线稳定':t===7?'变化 1 分钟':hot?'温升持续':'变化已持续 2 分钟'
$('stamp').textContent=hidden?'传感模式　/　A03':'CAM 01　/　示意静帧'
$('masked').hidden=!hidden
$('ledTag').hidden=hidden
$('signals').innerHTML=pic?'<div class="blind">绿灯亮着，外壳遮住了内部风扇。<br>仅凭这张图，你会叫人回实验室吗？</div>':logSignals.map(([name,unit,fn],k)=>{
const points=Array.from({length:t+1},(_,i)=>i*6+','+(32-(fn(i)-[0,38,30][k])*[1.42,1.28,2.65][k]).toFixed(1)).join(' ')
return '<div><span>'+name+'</span><b>'+fn(t)+' <em>'+unit+'</em></b><svg viewBox="0 0 124 36" aria-hidden="true"><path d="M0 32H124" stroke="#325456"/><polyline fill="none" points="'+points+'" stroke="'+['#9dd3ff','#83f1ce','#ffbd78'][k]+'" stroke-width="2.4"/></svg></div>'}).join('')
$('watchHint').textContent=pic?'切换到「画面＋传感」，查看同一时刻的变化。':t<7?'从 02:30 起记录基线。接收端逐分钟比较三条曲线。':t===7?'声级与振动同时下降。等下一分钟复核，避免短暂波动误报。':hot?'机壳较基线上升 '+(logSignals[2][2](t)-32).toFixed(1)+' °C。温升已追加到同一条事件。':'先变化的是振动和声级。需要对照设备运行计划。'
$('moments').innerHTML=(pic?[[0,'开始观察'],[7,'外观无变化'],[14,'绿灯仍亮']]:[[0,'记录基线'],[7,'声振下降'],[8,'触发提醒'],[14,'机壳升温']]).map(([s,n])=>'<button data-t="'+s+'" aria-pressed="'+(s<=t)+'">'+at(s)+'　'+n+'</button>').join('')
many('[data-t]').forEach(b=>b.onclick=()=>seekWatch(+b.dataset.t))
$('inbox').textContent=alert?'模拟手机通知　/　A03　·　02:38　'+(reviewed?'已确认收到':'待确认'):'值守记录　/　A03'
$('alertTitle').textContent=pic?'只能确认指示灯亮着。':alert?(hot?'运行特征改变，机壳温度随后升高':'台面振动和声级同步降低'):'暂未触发组合提醒'
$('action').textContent=pic?'补充声级和台面振动数据，判断是否值得进一步核查。':alert?'先查计划停机记录，再核对控制器转速和散热状态。'+(reviewed?'已在演示中标记收到，现场结果待补。':'请值班人确认收到，保留给下一班复核。'):'模拟规则要求振动低于 8 mg 且声级低于 48 dBA，连续两次满足才提醒。阈值只适用于这段示例。'
$('ack').textContent=pic?'叠加传感数据':alert?(reviewed?'撤销模拟确认':'确认收到提醒'):'跳至提醒时刻'
$('exportIncident').hidden=!alert
$('jump').textContent=pic?'跳至 02:44':'定位提醒'
$('loadWatch').textContent=hidden?'装配无摄像头方案 ↗':'装配这套值守方案 ↗'
}
function stopWatch(){clearInterval(watchTimer);watchTimer=null;$('run').textContent='▶ 回放'}
function seekWatch(t){stopWatch();$('minute').value=t;watchFrame()}
many('[data-view]').forEach(el=>el.onclick=()=>{mode=el.dataset.view;watchFrame()})
$('minute').oninput=()=>seekWatch(+$('minute').value)
$('jump').onclick=()=>seekWatch(mode==='pic'?14:8)
$('run').onclick=()=>{if(watchTimer)return stopWatch();stop();if(+$('minute').value>=14)seekWatch(0);$('run').textContent='Ⅱ 暂停';watchTimer=setInterval(()=>{$('minute').value=+$('minute').value+1;watchFrame();if(+$('minute').value===20)stopWatch()},620)}
$('ack').onclick=()=>{stopWatch();if(mode==='pic')mode='all';else if(+$('minute').value<8)return seekWatch(8);else reviewed=!reviewed;watchFrame()}
$('exportIncident').onclick=()=>{const end=+$('minute').value;download(['A03 老化台 · 模拟交接记录','02:38 声振同步下降 · '+(reviewed?'已确认收到，现场待复核':'待确认'),mode==='data'?'纯数值记录，无影像':'外部机位示意，指示灯亮',...Array.from({length:end+1},(_,i)=>at(i)+'　'+observed(i)),$('action').textContent,'现场复核结果（待填写）'].join('\r\n'),'A03-模拟交接.txt','text/plain')}
$('loadWatch').onclick=()=>{stopWatch();loadKit(mode==='data'?['co2','voc','probe']:['co2','voc','probe','cam'],'A03 值守',['probe'])}
watchFrame()
