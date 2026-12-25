# ENV-02 CORE A0.4 · J201 烧录口

**主板裸板上传 [CORE-A04-Gerber.zip](Release/PCB-A/CORE-A04-Gerber.zip)**。已上传 A0.3 的订单需换文件并重新核对预览。整套资料包不能直接作为 Gerber 上传。详见[下单与首件检查](Release/PCB-A/下单与首件检查.md)。

[烧录接线图](Release/PCB-A/J201.pdf) · [主板装配图](Release/PCB-A/PCB-A-Assembly.pdf) · [五页电路图](Release/Circuit/output/pdf/ENV02-CORE-SCH.pdf) · [贴片 BOM](Release/PCB-A/PCB-A-BOM.csv) · [贴片坐标](Release/PCB-A/PCB-A-CPL.csv)

![J201 引脚图](Release/PCB-A/J201.png)

## 变更与装配

- A0.3 的六个测试点改为 J201 单排金属化通孔，默认不焊排针。元件面俯视，USB-C 朝上。1 脚为左侧方盘，2 脚直接接板上 3.3 V 电源，仅作电压参考。不要按旧测试点编号顺序接线。
- 四层板厚 1.6 mm，J201 孔径 1.00 mm，焊盘 1.80 mm，间距 2.54 mm。坐标单位 mm，板心为 Gerber (50,50)。J201 在左上固定孔与 ESP32 之间。装壳前烧录最方便。检修时需先断电，拆下顶盖和触点板所在的上盖组件，不能只摘装饰盖。常规排针和插头未按合壳常驻设计。
- 更改 UART0、BOOT、EN 走线及 CC2 检测线局部路径。保留 499 Ω TX 串阻及原有 EN 复位网络。USB 数据、供电及五触点扩展定义不变。J201 不含自动复位电路。主板 BOM 与 CPL 同 A0.3，43 种 82 个贴片位号。首件仍须按[电路说明](Release/Circuit/README.md)检查四处焊桥。
- 结构打印件沿用 M11，触点板 PCB-B 无改动。[新版基座](Release/Mechanical/REFERENCE/M11-Base.step) 和 [叠加空舱](Release/Mechanical/REFERENCE/M11-Stack.step) 已同步孔位。[主板 STEP](Release/Mechanical/REFERENCE/PCB-A04.step) 仅用于装配外形与接口避让，非制板文件。

| 脚 | 板端功能 | 原测试点 | Gerber X | Y | 工装连接 |
|---|---|---|---:|---:|---|
| 1 | GND | TP210 | 21.00 | 65.50 | 公共地 |
| 2 | 3V3 | TP209 | 23.54 | 65.50 | 高阻检测或悬空 |
| 3 | TX0 | TP205 | 26.08 | 65.50 | RX |
| 4 | RX0 | TP206 | 28.62 | 65.50 | TX |
| 5 | BOOT / GPIO0 | TP207 | 31.16 | 65.50 | 开漏拉低 |
| 6 | EN | TP208 | 33.70 | 65.50 | 开漏复位 |

## 验证范围

[原理图回读](Release/Circuit/verification.json) · [四层 CAM 回读](Release/PCB-A/CAM-readback.json) · [结构接口](Release/Mechanical/REFERENCE/interfaces.json) · [装配检查](Release/Mechanical/REFERENCE/assemblies.json)

已按两种原理图回读 312 个引脚，PCB-A 302 个逻辑引脚，310 个物理焊盘中心。用导出的 Gerber、钻孔和开窗检查网络与针序。STEP 检查仅覆盖标称模型，工装按 16.5 × 4 mm 直插空间估算。尚无实板烧录、厂方 DFM、贴片旋转角确认、实际治具公差或信号完整性测试。当前资料不含可烧录的完整应用固件。

## 从源码复现

在完整目录的副本中执行。Windows、Python 3.11、微软雅黑，依赖 reportlab、pymupdf、kiutils、shapely、gerbonara。STEP 另需 cadquery、ezdxf。PCB-A 生成器直接使用预提取焊盘数据，沿用既有布线的部分存放在 baseline.json，J201 相关手工布线见 routes.py。电路交换图供编辑和查线，PCB 使用脚本生成。

1. 在 Release/Circuit 运行 `python -X utf8 build.py` 和 `python -X utf8 check.py`。
2. 在 board-src 依次运行 `python lay.py`、`python routes.py`、`python -c "from build import *;verify()"`、`python silk.py`、`python -X utf8 draw_assy.py`。
3. 在 board-src 运行 `python -X utf8 ../check-a.py`，再运行 `python -X utf8 pinout.py`。
4. 在 M11 运行 `python -X utf8 cross.py` 和 `python -X utf8 release.py asm`。所有生成命令只在副本中执行，以免覆盖本次交付的校验基准。
