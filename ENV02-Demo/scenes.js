"use strict";
const $=id=>document.getElementById(id), many=selector=>Array.from(document.querySelectorAll(selector)),reduced=matchMedia('(prefers-reduced-motion: reduce)').matches;
const pictures=@@pictures@@;
const jobs=[
{tab:"夜间实验",num:"01 / 06",img:"lab2",title:"凌晨 02:37，测试台还在运转吗？",base:"wifi",ids:["co2","cam"],start:120,brief:"一轮老化测试要跑整夜。值班工程师离开实验室后，从授权看板回放照度、振动和 CO₂ 趋势。",plus:"视觉舱在授权事件发生时抓拍仪表。比起反复打开直播，一条带时间的记录更方便第二天交接。",path:"Wi-Fi → 实验室服务 → 值班手机",traces:[["照度","lx",360,-320],["振动","mg",16,1],["CO₂","ppm",732,-19]],event:"灯光变暗，振动仍在，CO₂ 没有明显跃变。先核对定时照明，再通过授权快照确认仪表状态，不能只凭变暗判断停机。",extra:"视觉舱需物理遮挡、授权开启和保留期限。未获许可不采集影像。"},
{tab:"工厂工位",num:"02 / 06",img:"factory2",title:"换班后，粉尘从哪一步开始上升？",base:"usb",ids:["voc","pm"],start:840,brief:"把设备放在固定工位，电脑同步记录加工批次与周边环境。工程师可以把换料、开机、清洁三个时间点对到同一张图上。",plus:"颗粒物舱观察粉尘，VOC 舱补充气体变化。把异常片段打包交给下一班，减少靠口述还原现场的时间。",path:"USB → 工控机 → 内网看板",traces:[["PM2.5","μg/m³",14,54],["VOC","指数",98,5],["声级","dBA",51,18]],event:"颗粒物与声级同步上升，VOC 变化小。建议回查当时的工序和排风记录，不能据此直接认定污染来源。",extra:"PM 风扇可能影响声级，需做停扇基线或分时采样。仅用于环境趋势观察。"},
{tab:"AI 开发",num:"03 / 06",img:"ai2",title:"机械臂失手，是模型还是光线变了？",base:"usb",ids:["baro","light"],start:570,brief:"给每次抓取保留一份环境快照。通过电脑把照度、色温、光源频闪和气压背景写入任务日志，关联训练样本编号。",plus:"开发者按光照条件筛选失败样本，重放同一批任务。先做对照实验，再决定是否补采数据或重训。",path:"USB → 本地采集脚本 → AI 数据集",traces:[["照度","lx",680,-415],["色温","K",5350,-1420],["抓取成功率","%",97,-27]],event:"光照与色温一起下降，机器人日志中的成功率也在下降。建议固定曝光重测，分离环境变化和算法退化。",extra:"成功率由机器人侧提供。按主机时间对齐，保留时钟误差、空值和数据质量标签。"},
{tab:"数据留档",num:"04 / 06",img:"lab",title:"复测时，能否还原上一次的环境？",base:"ble",ids:["co2"],start:900,brief:"测试记录除了样机编号，还需要当时的环境。用常在线的蓝牙接收端，把环境变化按批次保存到电脑。",plus:"为报告附上采样间隔、舱号和缺测段。需要的只是 CSV 时，可以不接云服务，也不采集原始声音。",path:"BLE → 本地接收端 → CSV 报告",traces:[["CO₂","ppm",1160,-345],["温度","°C",26.3,-1.3],["湿度","%RH",43,7]],event:"CO₂ 回落时，温湿度也出现偏移。标注开窗或通风操作，比较不同批次是否在相近条件下完成。",extra:"基座没有大容量历史存储，接收端断连期间会有数据缺口。可试用下方 CSV 导出。"},
{tab:"仪表复核",num:"05 / 06",img:"camera",title:"旧仪表没有数据接口，怎么远程查看？",base:"wifi",ids:["cam"],start:1040,brief:"先获得现场许可，对准表盘，限定拍摄区域。将授权快照、触发原因和传感读数关联成一条记录。",plus:"后续可由本地视觉模型提出候选读数，低置信度结果交给人复核，避免把反光和遮挡误判成仪表异常。",path:"视觉舱独立联网 → 私有服务 → 人工复核",traces:[["照度","lx",580,340],["运动","mg",9,44],["识别置信度","%",96,-48]],event:"光照突变且识别置信度下降。暂停自动入库，检查反光、机位和原始快照。",extra:"置信度来自外部视觉模型的模拟输出。未来视觉舱需独立网络通道，五针总线只传事件与控制。"},
{tab:"居家新风",num:"06 / 06",img:"study",title:"不拍书房，也能复核新风吗？",base:"wifi",ids:["co2","voc"],start:448,brief:"早上 08:00，新风应该自动开启。家人不想装摄像头，出门后仍想知道换气是否带来变化。桌上的基座只记录声级和温度，CO₂ 舱跟踪通风，VOC 舱可补充观察装修材料的气味趋势。",plus:"在手机上对照计划时间。先看有没有风机启动的声音，再看接下来 15 分钟内 CO₂ 有没有回落。只有两个迹象不一致时才提醒家人复核。",path:"Wi-Fi → 家庭接收端 → 授权手机 · 无影像",traces:[["声级","dBA",31,9],["CO₂","ppm",1195,-16],["温度","°C",26.1,-0.3]],event:"声级上升，CO₂ 仍接近原来水平。先复核新风模式和进风口，再看是否有人留在房内。",extra:"声级不代表风量，CO₂ 也受人数和门窗状态影响。此例仅展示提醒逻辑。"}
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
usb:{name:'USB 数据版',tag:'USB',type:'规划 · 桌面直连',max:800,peak:950,rate:200,desc:'适合常驻电脑与实验脚本。拟用有线传输降低时延波动。需支持数据与足额供电的端口或有源扩展坞。',hint:'适合本地高速采集。跨地点访问需电脑转发，普通 USB 口不能默认按 3 A 使用。'},
ble:{name:'蓝牙版',tag:'BLE',type:'已有原理图 · 待验证',max:800,peak:950,rate:2,desc:'手机近场查看，按需订阅小数据帧。Type-C 仅供电。远程记录需常在线蓝牙网关或电脑。',hint:'适合手机近场与轻量记录。基础帧目标 218 B/s。需外接电源，远程访问另配网关。'},
wifi:{name:'Wi-Fi 版',tag:'Wi-Fi',type:'规划 · 远程接入',max:600,peak:750,rate:50,desc:'面向多工位联网与远程提醒。预留射频峰值余量，暂按较低的扩展功率分配。需网络与接收服务。',hint:'适合远程看板和事件提醒。需现场网络、常在线服务及访问授权，断网后不保证补传。'}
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
$('story').innerHTML='<div class="label">'+fullName(j.base,j.ids)+'</div><h3>'+j.title+'</h3><p>'+j.brief+'</p><p>'+j.plus+'</p><div class="label">'+j.path+'</div><button class="primary" id="useJob">装配这套方案　↗</button>'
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

