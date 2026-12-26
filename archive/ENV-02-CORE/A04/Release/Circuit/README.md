# ENV-02 CORE A0.4 基座电路

[五页原理图](output/pdf/ENV02-CORE-SCH.pdf) · [主板贴装 BOM](PCB-A-BOM.csv) · [整机电子物料](CORE-A0.4-BOM.csv) · [网络](Netlist.csv) · [逐脚定义](PinMap.csv) · [回读结果](verification.json)

A0.4 保留 A0.3 的 USB 数据与扩展设计，把六个独立烧录测试点改为 J201 单排通孔。同一套硬件支持 USB、BLE、Wi-Fi。**只买主板贴装时使用 PCB-A-BOM.csv**，含 43 种、82 个实装位号。整机物料表另含 5 个 C7471692 单针，后焊到 PCB-B。WA / WB 为连线焊孔，SJ 为装配焊桥，TP 为测试点。R203、R204、D61 不装。线束、外壳、泡棉、紧固件和供电配件另计。

## 连接复核

- **已核对逻辑连线**　相对 A0.3 仅将 TP205 至 TP210 替换为 J201，按 GND、3V3、TX、RX、BOOT、EN 重新排序。共 312 个引脚、56 个有效网络、24 个 NC。以导线和标签重建 KiCad 与 EasyEDA 标准版两份原理图，均与逐脚表和用料一致。此检查覆盖电气连接，不包含专业版转换、PCB 实际铜皮、结构公差或实机功能。
- **输入**　[U301 TPS259470L](https://www.ti.com/lit/ds/symlink/tps25947.pdf) 采用欠压启动约 4.40 V、过压切断约 5.58 V，典型保护电流约 2.51 A。考虑阈值、0.1% 电阻和漏电公差，接近 5.5 V 的电源可能触发过压，建议使用稳压 5 V。下降关断典型约 4.00 V，低于降压器保证输入下限 4.2 V，实测掉压前须先停扩展。U301.4 只到上拉与 TP303，未接主控，主控不能直接读取前级故障脚。
- **降压**　[U401 AP62250WU-7](https://www.diodes.com/part/view/AP62250) 的 EN 有内部上拉，TP401 浮空自动启动。FB 取 31.6 kΩ 和 10 kΩ，标称 0.8 × (1 + 31.6 / 10) = 3.328 V。检查 BST 与 SW 间的 C403、输入输出电容回路及天线周边禁布。
- **数据**　A6/B6 接 D304.1/6，过 R317 至 GPIO20。A7/B7 接 D304.3/4，过 R318 至 GPIO19。[USBLC6-2SC6](https://www.st.com/resource/en/datasheet/usblc6-2.pdf) 的引脚 5 接受保护的 SYS_5V，引脚 2 近地。USB 差分目标 90 Ω，33 Ω 串阻放主控端。检查数据线在输入关断时的反灌和静电路径。固件可选 TinyUSB CDC，调试、首烧保留 UART0。USB OTG 与 USB 串行 JTAG 共用内部 PHY。[模组引脚](https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf) · [乐鑫 USB 指南](https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/usb_device.html)
- **传感器**　[I²C 温湿度](https://www.aosong.com/userfiles/files/media/Data%20Sheet%20AHT20.pdf) 0x38、[照度](https://www.vishay.com/docs/84286/veml7700.pdf) 0x10、[六轴](https://www.st.com/resource/en/datasheet/lsm6ds3tr-c.pdf) 0x6A。各项用 7 位地址。面对 U52 的侧向窗口、引脚朝下时左侧为 1 脚。U53.10/11 悬空。对照 [MIC61 数据表第 9 页](https://datasheet.lcsc.com/datasheet/pdf/4732fd1b8099cceafb7b7f7d38df0b2c.pdf?productCode=C27636198)，元件面俯视、声孔位于下方时，左上 1 为 DATA，右上 5 为 VDD，环形 3 为地。声孔中心距下边 1.04 mm。首件需检查无锡膏堵孔，按器件要求避免液洗。合壳后复测声孔、遮光、射频及稳压器自热造成的温湿度偏差，校准前不宣称绝对 dBA。
- **上舱**　[U701 THVD1410](https://www.ti.com/lit/ds/symlink/thvd1410.pdf) 115200、8N1 半双工。上电方向下拉，只有首端与最末端接 120 Ω。WA1…5 一一对应 WB1…5、J701…705，依次为 EXT_5V、GND、RS485_A、RS485_B、ENUM_OUT，按丝印编号焊接，翻板时不要按视觉左右接线。[U801 TPS2553DBVR-1](https://www.ti.com/lit/ds/symlink/tps2553-1.pdf) 高有效，故障锁断。R801 为 23.7 kΩ，典型动作约 1.09 A，所有上舱共用 0.80 A 持续、0.95 A 受控峰值预算。

## 装配与首测

1. 断电检查引脚方向与焊接。SJ301、SJ201、SJ302、SJ701 在裸板上开路，装配时分别手工焊通。分段调试可先只闭合 SJ301，测 TP302 与 TP402，确认降压输出正常后断电再闭合 SJ201。SJ302 接入扩展支路，SJ701 接通端接。复测四个桥的导通和对地短路，带载复核温升。
2. 先接可限流的合规 5 V 供电，空舱测试。确认 TP301、TP302、TP402 电压和启动波形，EXT_EN 应拉低，测 TP801。首烧使用 3.3 V UART，[J201](../PCB-A/J201.pdf) 的 1 脚共地、2 脚电压参考、3 脚接工装 RX、4 脚接工装 TX、5 脚 BOOT、6 脚 EN。工装不反供电。当前交付不含完整固件，功能测试需测试程序。
3. **电脑 USB 口需单独验证**。先记录上电至枚举的峰值电流、输入浪涌与挂起功耗，再测试正反插、拔插及欠压恢复。默认电流档不允许直接启用射频大负载和扩展。ROM 阶段早于软件读取 CC，若实测超出端口能力，需要硬件启动门控。不得同时接电脑和外部电源。
4. 基座独立供电推荐 5 V / 1.5 A 以上。只有 CC 明确宣告 3 A 且输入电压合格才允许打开扩展。5 V / 3 A 是电源能力，整机设计连续预算 2 A。断电旋合后先测绝缘和针序，再分级加载，记录 3V3、末端 5 V、保护触发与温升。塑料空壳用于机械验证，不能验证电连接。

## 文件用途

[标准版交换图](ENV02-EasyEDA-Std.json) 和 [KiCad 原理图](ENV02.kicad_sch) 用于编辑、查线。封装字段只作规格提示，不能用它们覆盖已布局的 PCB。原 A0.2 专业版工程未同步本次 USB 变更。嘉立创裸板下单须用对应板的已核验 Gerber / 钻孔，贴装还须按同版 CPL 逐件确认朝向。此文件夹里的电路资料只能配合相应制板文件使用。

在副本目录中用 Python 3.11 和 reportlab、Windows 微软雅黑字体运行 build.py 可重建原理图与物料表。check.py 使用 kiutils 读取两种交换格式，逐脚比对。
