from pathlib import Path
import csv
base=Path('CORE-EVT-A')
dst=Path('Release/Circuit')
bom=list(csv.reader((base/'CORE-A0.2-BOM.csv').open(encoding='utf-8-sig')))
for row in bom:
 if row[3]=='C165948':row[5]='Type-C 5V 受电与 USB FS'
 if row[3]=='C23140':row[1]='R317,R318,R702,R704';row[5]='USB FS / UART 串联 33 Ω';row[6:9]=['4','8','400']
bom.append(['PCB-A','D304','USBLC6-2SC6','C7519','SOT-23-6L','USB FS 双路低电容 ESD','1','2','100','https://www.lcsc.com/product-detail/C7519.html'])
with (dst/'CORE-A0.3-BOM.csv').open('w',encoding='utf-8-sig',newline='') as f: csv.writer(f).writerows(bom)
s=(base/'build.py').read_text(encoding='utf-8-sig').replace('A0.2','A0.3').replace('env-02/a02','env-02/a03').replace('len(parts)==84','len(parts)==87').replace('457,','460,').replace('457,','460,')
s=s.replace('无数据','USB FS').replace('数据脚和 SBU 均悬空','数据脚接图 05，SBU 悬空').replace('稳压与蓝牙主控','稳压与三模式主控').replace('合壳后只通过 BLE 调试','USB / BLE 调试').replace('GPIO19、20 不出线','GPIO19 / 20 接图 05').replace("12:'SENSOR_SDA',16:","12:'SENSOR_SDA',13:'MCU_DM',14:'MCU_DP',16:")
s=s.replace('D+:\'','D+:USB_DP\'').replace('D-:\'','D-:USB_DM\'')
s=s.replace('BLE / SENSOR BASE','USB BLE WIFI / SENSOR BASE').replace('4\',13,teal,','5\',13,teal,').replace('Four regions','Five regions').replace('3350','4800').replace('1560*(i%2)','1510*(i%3)').replace('1060*(i//2)','1060*(i//3)').replace('"A1"','"A0"')
s=s.replace('# Electrical integrity',"""
page('USB 全速设备接口','USB  /  DEVICE','USB-C → 双路 ESD → 33 Ω → ESP32-S3     |     D+ 接 GPIO20，D− 接 GPIO19','无 PD。上电前确认电源能力。连接电脑前验证冷启动及挂起功耗，禁止并接两个电源。')
zone(20,100,1460,390,'05A   USB 2.0 Full Speed','J301 座旁合并 A6 / B6 与 A7 / B7。D304 靠近连接器，R317、R318 靠近 U201。')
ic('D304',380,260,210,['1:I/O1:USB_DP','2:GND:GND','3:I/O2:USB_DM'],['6:I/O1:*USB_DP','5:VBUS:SYS_5V','4:I/O2:*USB_DM'],70)
for y,r,a,b,io in [(260,'R317','USB_DP','MCU_DP','U201.14   /   GPIO20'),(400,'R318','USB_DM','MCU_DM','U201.13   /   GPIO19')]:
 wire(a,(620,y),(880,y));lab(a,700,y);passive(r,'33R',920,y,a,b);lead(b,960,y,'R',80);note(1190,y,io,16)
note(90,260,'J301   A6 + B6',15);note(90,400,'J301   A7 + B7',15)
zone(20,515,720,425,'05B   布局与供电','USB 数据与电源能力分别判定。')
zone(760,515,720,425,'05C   样机验证','同一 U201 集成 2.4 GHz Wi-Fi 与 BLE，USB 不另占 UART0。')
for col,lines in [(60,['D304 引脚 1 / 6 和 3 / 4 分别同网，按流通式走线。','D304.5 接过压保护后的 SYS_5V，D304.2 就近接地。','差分阻抗目标 90 Ω，保持连续参考地，避开天线与开关节点。','R317、R318 由实测确定最终阻值，初值 33 Ω。','CC 未明确宣告 3 A 时，禁止启动上舱。']),(800,['首烧与失效恢复沿用 TP205…TP210，使用 3.3 V 工装。','先验证空载 USB 两种插向的枚举、挂起与唤醒。','复测欠压、掉电、拔线和反灌。核查断电后数据线注入。','记录 BLE 及 Wi-Fi 并发时的电源跌落与温升。','仅在限流电源下验证短路锁断、末端压降与温升。'])]:
 for j,t in enumerate(lines):note(col,622+j*63,t,15)
# Electrical integrity""")
(dst/'build.py').write_text(s,encoding='utf8')
s=(base/'check.py').read_text(encoding='utf-8-sig').replace('A0.2','A0.3').replace('==84','==87').replace('==302','==312').replace("13:'NC',14:'NC'","13:'MCU_DM',14:'MCU_DP'").replace("'A6':'NC','B6':'NC','A7':'NC','B7':'NC'","'A6':'USB_DP','B6':'USB_DP','A7':'USB_DM','B7':'USB_DM'").replace("'MIC61':{","'R317':{1:'USB_DP',2:'MCU_DP'},'R318':{1:'USB_DM',2:'MCU_DM'},'D304':{1:'USB_DP',2:'GND',3:'USB_DM',4:'USB_DM',5:'SYS_5V',6:'USB_DP'},\n'MIC61':{")
(dst/'check.py').write_text(s,encoding='utf8')
