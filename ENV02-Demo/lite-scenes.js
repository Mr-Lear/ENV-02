"use strict";
const $=id=>document.getElementById(id), many=selector=>Array.from(document.querySelectorAll(selector)),reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
const pictures=@@pictures@@;
const jobs=[
{tab:"夜间实验",num:"01 / 06",img:"lab2",title:"凌晨 02:37，测试台还在运转吗？",base:"wifi",ids:["co2","cam"],start:120,traces:[["照度","lx",360,-320],["振动","mg",16,1],["CO₂","ppm",732,-19]],event:"灯光变暗，振动仍在，CO₂ 没有明显跃变。先核对定时照明，再通过授权快照确认仪表状态，不能只凭变暗判断停机。",extra:"视觉舱需物理遮挡、授权开启和保留期限。未获许可不采集影像。"},
{tab:"工厂工位",num:"02 / 06",img:"factory2",title:"换班后，粉尘从哪一步开始上升？",base:"usb",ids:["voc","pm"],start:840,traces:[["PM2.5","μg/m³",14,54],["VOC","指数",98,5],["声级","dBA",51,18]],event:"颗粒物与声级同步上升，VOC 变化小。建议回查当时的工序和排风记录，不能据此直接认定污染来源。",extra:"PM 风扇可能影响声级，需做停扇基线或分时采样。仅用于环境趋势观察。"},
{tab:"AI 开发",num:"03 / 06",img:"ai2",title:"机械臂失手，是模型还是光线变了？",base:"usb",ids:["baro","light"],start:570,traces:[["照度","lx",680,-415],["色温","K",5350,-1420],["抓取成功率","%",97,-27]],event:"光照与色温一起下降，机器人日志中的成功率也在下降。建议固定曝光重测，分离环境变化和算法退化。",extra:"成功率由机器人侧提供。按主机时间对齐，保留时钟误差、空值和数据质量标签。"},
{tab:"数据留档",num:"04 / 06",img:"lab",title:"复测时，能否还原上一次的环境？",base:"ble",ids:["co2"],start:900,traces:[["CO₂","ppm",1160,-345],["温度","°C",26.3,-1.3],["湿度","%RH",43,7]],event:"CO₂ 回落时，温湿度也出现偏移。标注开窗或通风操作，比较不同批次是否在相近条件下完成。",extra:"基座没有大容量历史存储，接收端断连期间会有数据缺口。可试用下方 CSV 导出。"},
{tab:"仪表复核",num:"05 / 06",img:"camera",title:"旧仪表没有数据接口，怎么远程查看？",base:"wifi",ids:["cam"],start:1040,traces:[["照度","lx",580,340],["运动","mg",9,44],["识别置信度","%",96,-48]],event:"光照突变且识别置信度下降。暂停自动入库，检查反光、机位和原始快照。",extra:"置信度来自外部视觉模型的模拟输出。未来视觉舱需独立网络通道，五针总线只传事件与控制。"},
{tab:"居家新风",num:"06 / 06",img:"study",title:"不拍书房，也能复核新风吗？",base:"wifi",ids:["co2","voc"],start:448,traces:[["声级","dBA",31,9],["CO₂","ppm",1195,-16],["温度","°C",26.1,-0.3]],event:"声级上升，CO₂ 仍接近原来水平。先复核新风模式和进风口，再看是否有人留在房内。",extra:"声级不代表风量，CO₂ 也受人数和门窗状态影响。此例仅展示提醒逻辑。"}
];
const tasks=[
['值班工程师','照度突降时先查照明计划。若振动同步消失，再请求复核机器状态。','把定时关灯记作正常事件，下次同一时段减少重复提醒。'],
['换班班长','把粉尘突增前后十分钟与工单时间对齐，分别标记换料、加工、清洁。','交接时附工序编号和排风记录，下一班在相同负荷下复测。'],
['机器人开发者','从失败样本反查色温和照度，排除相机曝光被自动调节的影响。','锁定曝光和光源，重复同一批抓取任务，保存模型版本与成功率。'],
['实验记录员','给开窗、开门与样机上电打时间标记。蓝牙中断的时段单独标成缺测。','随批次提交 CSV、校准日期与接收端时钟偏差，复测时沿用同一模板。'],
['远程巡检员','出现强反光或画面抖动时，暂停自动抄表，保留授权事件快照。','人工核对表盘和单位，标记可信读数后再写入设备日志。'],
['家庭成员','08:00 声级升高后观察 15 分钟。若 CO₂ 降幅不足 100 ppm，发一条复核提示。','对照开窗、在室人数和设备档位。保留趋势即可，不需要上传原始声音。']
]
const bases={
usb:{name:'USB 数据版',tag:'USB',hint:'电脑供电'},
ble:{name:'蓝牙版',tag:'BLE',hint:'独立 15 W'},
wifi:{name:'Wi-Fi 版',tag:'Wi-Fi',hint:'独立 15 W'}
};
const mods={
co2:{name:'CO₂ 舱',code:'CO₂',desc:'二氧化碳 · 通风趋势',ma:145,peak:265,h:24},
pm:{name:'颗粒物舱',code:'PM',desc:'PM1 / 2.5 / 10',ma:300,peak:470,h:32},
voc:{name:'VOC 舱',code:'VOC',desc:'挥发性有机物趋势',ma:80,peak:150,h:22},
hcho:{name:'甲醛舱',code:'HCHO',desc:'HCHO · 需交叉验证',ma:95,peak:155,h:24},
baro:{name:'气压舱',code:'BARO',desc:'气压 · 日内变化',ma:22,peak:35,h:15},
mag:{name:'磁场舱',code:'MAG',desc:'三轴磁场 · 姿态参考',ma:28,peak:42,h:16},
light:{name:'光谱舱',code:'RGB · IR',desc:'RGB / IR / UV / CCT / 频闪',ma:115,peak:170,h:22,top:true},
cam:{name:'视觉舱',code:'CAM',desc:'侧视快照 · 独立联网',ma:380,peak:550,h:35},
probe:{name:'接触温度舱',code:'TEMP',desc:'外接探头 · 机壳温升',ma:38,peak:65,h:18},
dp:{name:'差压舱',code:'ΔP',desc:'双气管 · 滤网压差',ma:58,peak:100,h:26},
co:{name:'CO 舱',code:'CO',desc:'一氧化碳趋势 · 研究',ma:45,peak:86,h:23},
o3:{name:'臭氧舱',code:'O₃',desc:'O₃ 趋势 · 研究',ma:62,peak:98,h:25}
};
const fullName=(base,ids)=>[bases[base].name,...ids.map(k=>mods[k].name)].join(' ＋ ');
function download(text,name,type){
const url=URL.createObjectURL(new Blob(['\ufeff',text],{type:type+';charset=utf-8'})),a=document.createElement('a');a.href=url;a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),3000)}
let job=0,data=[],timer;
const clock=i=>[Math.floor((jobs[job].start+i)/60),(jobs[job].start+i)%60].map(n=>String(n).padStart(2,'0')).join(':');
function stop(){clearInterval(timer);timer=null;$('play').textContent='▶ 播放'}
function showJob(index){
stop();job=index;const j=jobs[job];$('seek').value=job===5?47:37
many('#tabs button').forEach((b,i)=>b.setAttribute('aria-pressed',i===index))
$('sceneImg').src=pictures[j.img];$('sceneImg').alt=j.tab+' · '+fullName(j.base,j.ids)+'场景设想'
$('sceneTag').textContent=j.num+'　/　'+j.tab+' · 概念图'
const copy=['灯光变暗，振动还在。先核对照明计划，再看仪表。','把粉尘曲线对准换料和加工时间，快速找到要复查的工序。','把抓取失败的时间和光照变化对齐，再用相同光线复测。','把每批样机的温湿度和 CO₂ 导出为 CSV，方便复测。','用授权快照复核表盘，反光时转交人工确认。','对照风机声与 CO₂ 曲线，检查定时换气的效果。']
$('story').innerHTML='<div class="label">'+fullName(j.base,j.ids)+'</div><h3>'+j.title+'</h3><p>'+copy[job]+'</p><button class="primary" id="useJob">使用这套组合 ↗</button>'
$('useJob').onclick=()=>preset(index)
data=j.traces.map(([name,unit,v,d],ch)=>Array.from({length:60},(_,i)=>{
const step=job===5?Math.min(1,Math.max(0,(i-31)/(ch===0?1:16))):Math.min(1,Math.max(0,(i-32)/5)),drift=Math.sin(i*.75+ch)*.016+Math.cos(i*.21)*.013,slow=1-0.35*Math.min(1,Math.max(0,(i-43)/14))
return +Math.max(0,v+v*drift+d*step*slow).toFixed(unit==='°C'?1:0)}))
$('trace').innerHTML=data.map((arr,c)=>{
let min=Math.min(...arr),range=Math.max(1,Math.max(...arr)-min),points=arr.map((v,i)=>i*4+','+(61-(v-min)/range*52).toFixed(1)).join(' ')
return '<article><div><small>'+j.traces[c][0]+' · '+j.traces[c][1]+'</small><b></b></div><svg viewBox="0 0 236 70"><rect x="128" y="0" width="'+(job===5?60:28)+'" height="70" fill="#e7c57723"/><polyline fill="none" stroke="'+['#83ecd1','#ffd196','#81c3ff'][c]+'" stroke-width="2.5" points="'+points+'"/><path d="M0 0V70" stroke="white" stroke-dasharray="3 3"/></svg></article>'}).join('');frame()
}
function frame(){
const i=+$('seek').value,j=jobs[job];$('clock').textContent=clock(i)
many('#trace b').forEach((b,c)=>b.textContent=data[c][i]);many('#trace path').forEach(p=>p.setAttribute('transform','translate('+i*4+' 0)'))
$('reason').textContent=(i<(job===5?32:33)?'事件前 · 比对三条信号的基线。':i<(job===5?47:37)?'变化中 · 继续观察接下来几分钟。':'事件复盘 · '+j.event)+'　'+j.extra
const [owner,rule,follow]=tasks[job]
$('nextAction').innerHTML='<div><small>谁来处理</small><strong>'+owner+'</strong></div><div><small>何时介入 · 示例规则</small><p>'+rule+'</p></div><div><small>如何复核</small><p>'+follow+'</p></div>'}
$('tabs').innerHTML=jobs.map((j,i)=>'<button data-index="'+i+'">'+j.tab+'</button>').join('')
many('#tabs button').forEach((b,i)=>b.onclick=()=>showJob(i))
$('play').onclick=()=>{if(timer)return stop();if(+$('seek').value>=37)$('seek').value=22;$('play').textContent='Ⅱ 暂停';frame();timer=setInterval(()=>{$('seek').value=+$('seek').value+1;frame();if(+$('seek').value>=59)stop()},300)}
$('event').onclick=()=>{stop();$('seek').value=job===5?47:37;frame()}
$('seek').oninput=()=>{stop();frame()}
$('csv').onclick=()=>{const j=jobs[job];download(['数据类型,时刻,'+j.traces.map(t=>t[0]+' ('+t[1]+')').join(','),...data[0].map((_,i)=>['模拟',clock(i),...data.map(a=>a[i])].join(','))].join('\r\n'),'ENV02-'+j.tab+'-模拟.csv','text/csv')}
showJob(0)

