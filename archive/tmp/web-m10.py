import base64,re
from pathlib import Path
p=Path('sensor-device/index.html')
s=p.read_text('utf8')
assert 'M06 基座剖面图' in s
s=s.replace('M06 设计阶段','M10 结构打样').replace('M06 基座剖面图','M10 基座剖面图').replace('M06　·','M10　·').replace('32.5 mm 基座','30 mm 基座').replace('height=32.5','height=30').replace('选满 12 舱','模拟 12 舱')
s=s.replace('USB 数据版','USB 直连').replace('蓝牙版已有原理图。多舱供电升级、视觉与远程服务为规划，尚未实测。','同一主板预留三种连接方式。当前为工程样机设计，传感舱、远程服务及图像能力待验证。').replace('蓝牙版','蓝牙近场').replace('Wi-Fi 版','Wi-Fi 远程')
s=s.replace('<div id="choices">','<b>一台基座，选择连接方式</b><div id="choices">')
s=re.sub('蓝牙和 Wi-Fi 共用同一供电设计.*?</p>', '蓝牙和 Wi-Fi 演示按 5 V / 3 A 独立供电。15 W 输入下，扩展舱合计持续预算 4 W，错峰启动上限 4.75 W。</p>',s)
s=re.sub('启动峰值按逐层启动估算。.*?</p>', '12 舱为组合演示。功耗与尺寸为估算，实装数量还取决于压降、重心与温升。断电换舱，旋合后再通电。</p>',s)
s=s.replace('三种基座有什么区别？','连接方式怎么选？').replace('USB 直连电脑，蓝牙近场查看，Wi-Fi 远程值守。无线版只在基座接一根电源线。USB 版供电取决于主机。','在工位用 USB 直连电脑，近场用蓝牙查看，长期监测用蓝牙配网后转 Wi-Fi。基座只接一根 Type-C 线，主机供电需确认端口能力。')
s=s.replace('断电换舱，光谱舱置顶。','断电并待接口放电后，对准宽槽，俯视顺时针轻转约 4° 至止挡。反向解锁，最上层装回同色顶盖。')
s=re.sub(r'<img src="data:image/webp;base64,[^"]+" alt="M10 基座剖面图">','<img loading="lazy" src="data:image/png;base64,'+base64.b64encode(Path('ENV-02-CORE/MECH-M10-Flat/angle.png').read_bytes()).decode()+'" alt="M10 闭合基座，前侧光窗与侧边通风孔">',s)
s=s.replace('limit=Math.min(10,Math.max(0,input-(usb?2.5:5)))*200','limit=input===15?800:0').replace('over=peak>limit&&input>0','over=sum>limit||peak>950||input<7.5')
s=s.replace("!input?'请确认 USB 端口能提供的功率。':over?'超过主机预算，可换高功率端口或无线基座。':source+'　·　扩展预算 '+limit/200+' W（规划）'","!input?'请先确认主机供电。':input<7.5?'低于 1.5 A，基座启动待验证。':!limit?'仅供基座。扩展需端口明确宣告 5 V / 3 A。':sum>limit?'持续功耗超过 4 W，请减少舱数。':peak>950?'启动超过 4.75 W，请调整顺序或减舱。':source+' · 扩展余量 '+valW(limit-sum)+'（估算）'")
s=s.replace("limit?Math.min(sum/limit*100,100)+'%':'0'","limit?Math.min(sum/limit*100,100)+'%':sum?'100%':'0'")
assert 'M06' not in re.sub('[a-zA-Z0-9+/=]{220,}','[pic]',s) and '10 W' not in s and '32.5 mm' not in s and '扩展余量' in s and 'M10 基座剖面图' not in s
p.write_text(s,'utf8',newline='\n')

