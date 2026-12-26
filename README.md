# ENV-02 · 多传感器 BLE 基座

ENV-02 是一个开源硬件工程，当前聚焦一台近距查看环境数据的桌面基座：设计以 ESP32-C3 为主控，采集温湿度、照度、声音原始信号和六轴运动，通过 BLE 上报，并与 M11 圆柱结构配合。

> **当前状态：A07 R1 工程评审版 + M11 结构试装件。尚未打样验证。** 还没有实机、完整可烧录固件或整机性能结论，不能把设计文件、数字自检或概念演示当成已验证产品。

## 当前基线

| 项目 | 当前内容 | 状态 |
| --- | --- | --- |
| 主板 | **A07 R1 · 多传感器 BLE 基座** | 工程评审；两套主板合计预算上限 ¥200，不是报价或成交价；未下单、未付款 |
| 主控与通信 | ESP32-C3-WROOM-02-N4；BLE 近距上报；USB-C 供电和 USB Serial/JTAG 下载通道 | 硬件设计；完整通信栈与固件未实现 |
| 温湿度 | AHT20，I²C 地址 `0x38` | 原理与布局设计；未实测 |
| 照度 | VEML7700-TR，I²C 地址 `0x10` | 原理与布局设计；未实测、未做整机光窗校准 |
| 运动 | LSM6DS3TR-C，三轴加速度与三轴角速度 | 原理与布局设计；未实测、未校准 |
| 环境声 | MSM261DDB020 数字 PDM 麦克风 | 已设计原始采样通路和算法自测；不是已校准的 dBA 声级计 |
| 结构 | **M11**：外径 Ø96 mm，基座高 30 mm，空舱增加 22 mm，叠装后高 52 mm | 结构试装件；A07 沿用 M11 轮廓与安装孔，未完成 A07 专属整机装配验证 |

**尚未完成的放行项：** A07 尚未在嘉立创 EDA 客户端开档复验，ERC/DRC 和厂方 DFM 均待完成；优惠资格、实际换料费、工程费与成交价未确认；USB 正反插、启动峰值、LDO 温升、无线射频、传感器精度、声学与光学性能均待首件实测。完整边界与首件检查见 [A07 说明](ENV-02-CORE/A07/README.md)。

## 从哪里开始

### 电路 A07

- [A07 设计与首件说明](ENV-02-CORE/A07/README.md)：设计决定、预算约束、文件与检查边界。
- [交互式布板、原理图和预算](ENV-02-CORE/A07/A07.html)、[原理图](ENV-02-CORE/A07/A07-Schematic.svg)、[布局](ENV-02-CORE/A07/A07-Layout.svg)、[三维装配外形](ENV-02-CORE/A07/A07-PCBA.step)。
- 制造与核对：[BOM](ENV-02-CORE/A07/Assembly/A07-BOM.csv)、[CPL](ENV-02-CORE/A07/Assembly/A07-CPL.csv)、[焊盘表](ENV-02-CORE/A07/Assembly/Pins.csv)、[自检记录](ENV-02-CORE/A07/verification.json)、[完整评审包](ENV-02-CORE/ENV02-CORE-A07-Review.zip)。当前交付是嘉立创 EDA 本地工程与评审资料，不含 A07 的正式 Gerber。

在 [A07 目录](ENV-02-CORE/A07) 下可直接运行自带反读脚本，不需要第三方 Python 包：

```powershell
python -X utf8 verify.py
```

脚本检查网表与焊盘的一致性并更新 [verification.json](ENV-02-CORE/A07/verification.json)。当前记录为 16 种物料、每板 31 个贴装位、121 个逻辑引脚、133 个实体焊盘、54 个过孔、195 段走线；`schematic_pcb`、`pcb_cpl`、`lib_pin_vs_pad` 为 `match`，但 `eda_drc`、`jlc_dfm`、`price`、`hardware` 仍是待办。这只是数字反读，不能代替 EDA/工厂检查或实测。

### 结构 M11

- [M11 装配、软料与下单说明](ENV-02-CORE/Release/Mechanical/装配与下单.html)
- [9 个打印分件 STL](ENV-02-CORE/Release/M11-Print-9pcs.zip)、[试配 6 件包](ENV-02-CORE/Release/M11-Fit-6pcs.zip)、[锁扣 3 件试样](ENV-02-CORE/Release/M11-Lock-3pcs.zip)、[M11 机械资料包](ENV-02-CORE/Release/M11-Mechanical.zip)
- [M11 参数化源文件与重建说明](ENV-02-CORE/MECH-M11-Print/README.md)

M11 的空舱只用于验证外形、旋锁与装拆，不包含可工作的扩展电路。A07 的 [外形适配记录](ENV-02-CORE/A07/fit.json) 仅比较名义器件包络与 M11 中筒，没有完成声孔密封、光窗视场、整机公差或实物装配验证。

### 协议与代码资产

- [BLE 数据接口草稿](ENV-02-CORE/数据接口.md) 记录了早期 CORE 的 GATT 服务、环境/运动帧和维护命令设想；其中调试、扩展供电与 OTA 仍是待实现约定，未在 A07 上验证。
- [帧编码实现](ENV-02-CORE/firmware/core_frame.c) 与 [头文件](ENV-02-CORE/firmware/core_frame.h) 只负责把温湿度和运动采样打包成两类小端二进制帧。
- [固定测试向量](ENV-02-CORE/tests/frame_vectors.c) 和 [Python 解码器](ENV-02-CORE/tools/decode.py) 用于主机侧帧格式自检；不涉及实际 BLE、ESP-IDF、驱动或采样调度。A07 的 [声学/照度/六轴算法自测](ENV-02-CORE/A07/test_sensor.c) 也只在主机上验证数学换算，不包含真实 I²S、A 计权或声压标定。

## 展示与演示

- [ENV-02 交互产品手册](sensor-device/index.html) 是可直接打开的离线单文件概念演示。数据、曲线、提醒和选配结果均为模拟，用来说明产品情景与交互方式；**不连接设备，也不代表 A07 已实现远程监控、视觉、多舱叠装或自动控制**。
- 当前演示只保留统一的 ENV-02 基座配置，不再把基座分成三种连接模式；其余画面与内容沿用原演示。本轮没有把概念演示改写成 A07 产品说明书，解读当前硬件状态请以本 README 和 A07 说明为准。
- [sensor-device](sensor-device) 保留静态演示页、预览图和独立站点标记；旧演示生成源码已随历史资料归档。

## 目录

| 路径 | 内容 |
| --- | --- |
| [ENV-02-CORE/A07](ENV-02-CORE/A07) | 唯一现行主板：设计工程、BOM/CPL、SVG/STEP、验证脚本与自检记录 |
| [ENV-02-CORE/MECH-M11-Print](ENV-02-CORE/MECH-M11-Print) | 唯一现行结构源文件及说明；依赖早期引脚表与生产文件的只读核对脚本已改接归档路径 |
| [ENV-02-CORE/Release](ENV-02-CORE/Release) | 只保留 M11 的机械模型、STL/STEP、装配说明与试配包 |
| `ENV-02-CORE/firmware`、`tests`、`tools` | 保留的帧编码与主机测试工具，不是完整固件 |
| [sensor-device](sensor-device) | 当前对外展示的交互概念演示 |
| [archive](archive/README.md) | 已移出现行目录的旧版本、早期资料与重复演示；仅供追溯，不再维护 |

此前目录中的 A0.4、A0.4 D030、A05、A06，M01–M10 结构研究，A0.2 方案，旧版多份产品手册和重复演示源码已经移入 [archive](archive/README.md)。归档保留完整文件和恢复说明，没有删除历史资料，也不再把旧版本列为可选现行硬件。

## 使用边界

- 本项目是工程验证中的开源硬件设计，不是成品、计量器具、消防报警器或生命安全设备。
- 未完成组装、上电检查和校准前，不要按已验证产品使用或引用性能指标。首次上电前先核对 5 V/3V3 对地阻值、钽电容极性和焊接方向；具体步骤以 A07 说明与后续首件记录为准。
- 当前没有实测报价、实测功耗、实测精度或无线覆盖结论。预算、功耗、尺寸和适配分析只用于设计取舍，不构成成交价或性能承诺。
