from pathlib import Path
def change(name,fromto):
 p=Path(name);s=p.read_text(encoding='utf-8-sig')
 for old,new in fromto:
  assert old in s,old
  s=s.replace(old,new)
 p.write_text(s,encoding='utf-8',newline='\n')
change('build.cjs',[("'lab','camera'","'lab','camera','study'")])
change('scenes.js',[(' / 05',' / 06'),('''\n];\nconst bases''',''',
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
const bases'''),("const step=Math.min(1,Math.max(0,(i-32)/5))","const step=job===5?Math.min(1,Math.max(0,(i-31)/(ch===0?1:16))):Math.min(1,Math.max(0,(i-32)/5))"),("const i=+$('seek').value,j=jobs[job];","const i=+$('seek').value,j=jobs[job];"),("value=37","value=job===5?47:37"),("i<33?","i<(job===5?32:33)?"),("i<37?","i<(job===5?47:37)?"),("+'　'+j.extra}","""+'　'+j.extra
const [owner,rule,follow]=tasks[job]
$('nextAction').innerHTML='<div><small>谁来处理</small><strong>'+owner+'</strong></div><div><small>何时介入 · 示例规则</small><p>'+rule+'</p></div><div><small>如何复核</small><p>'+follow+'</p></div>'}"""),('width="28" height="70"','''width="'+(job===5?60:28)+'" height="70"''')])
change('index.tpl',[('<div class="routes"><div><strong>只做留档','<div id="nextAction"></div><div class="routes"><div><strong>只做留档'),('绿灯还亮着，风扇还在转吗？','绿灯还亮着，<wbr>风扇还在转吗？'),('一台基座，按任务叠加感知。','一台基座，<wbr>按任务叠加感知。'),('基座已有温湿度、声、光和六轴运动感知。再选专业舱，按需加入独立供电环。试试八舱组合，查看供电从哪一层分开。','先选连接方式，再按任务加舱。试试八舱组合，看看独立供电从哪一层开始。'),('一氧化碳和臭氧舱为研究选项','接触温度舱需外接探头，差压舱需配合气管；一氧化碳和臭氧舱为研究选项'.replace('；','。'))])
change('review.cjs',[('i<5;i++','i<6;i++'),("await click('#reset');","await click('#event');assert.equal(await field('#clock'),'08:15');await click('#reset');")])
change('watch.css',[('.watchfoot{display:block;', '''#nextAction{display:grid;grid-template-columns:1fr 2fr 2fr;gap:24px;background:#f0f6f3;padding:21px 26px;border-radius:14px;margin:14px 0;font-size:15px}#nextAction small{display:block;color:var(--green);font-weight:600;margin-bottom:4px}#nextAction strong{font-size:18px}.watchfoot{display:block;'''),('@media(max-width:760px){.split','@media(max-width:760px){h2{text-wrap:balance}#nextAction{grid-template-columns:1fr;gap:10px;font-size:14px;padding:14px}.split')])


