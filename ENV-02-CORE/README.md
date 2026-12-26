# ENV-02 CORE · A07 + M11 工程资料

**现行基线只有两条：电路 A07 R1（多传感器 BLE 基座）与结构 M11（旋锁试装件）。** 两者都还没有实物验证；A07 未下单、未付款，完整固件和正式 Gerber 不在当前交付内。先读[仓库主 README](../README.md) 了解状态与边界。

| 现行内容 | 入口 | 说明 |
| --- | --- | --- |
| A07 主板 | [设计与首件说明](A07/README.md) · [交互式布板与预算](A07/A07.html) · [原理图](A07/A07-Schematic.svg) · [布局](A07/A07-Layout.svg) | ESP32-C3、AHT20、VEML7700、LSM6DS3TR-C、PDM 麦克风；16 种物料、每板 31 个贴装位；两套主板预算上限 ¥200 |
| A07 生产/核对资料 | [BOM](A07/Assembly/A07-BOM.csv) · [CPL](A07/Assembly/A07-CPL.csv) · [焊盘表](A07/Assembly/Pins.csv) · [verification.json](A07/verification.json) · [评审压缩包](ENV02-CORE-A07-Review.zip) | 数字反读通过，不代表 EDA DRC、厂方 DFM 或硬件验证通过 |
| M11 结构 | [装配、软料与下单说明](Release/Mechanical/装配与下单.html) · [9 件打印包](Release/M11-Print-9pcs.zip) · [试配包](Release/M11-Fit-6pcs.zip) · [M11 源文件](MECH-M11-Print/README.md) | Ø96 mm；基座高 30 mm，空舱使叠装高 52 mm；空舱只用于机械试装 |
| 协议和代码 | [BLE 数据接口草稿](数据接口.md) · [帧编码](firmware/core_frame.c) | 帧编解码和 A07 数值算法的主机自测，不是完整 ESP-IDF 固件 |

## 当前不要混用

- A07 **没有**配套的新结构定型或新的 PCB-B 触点板；它沿用 M11 的轮廓与安装孔。M11 文档中的“主板/针板”指早期两板方案，不是 A07 的组成部分。
- 旧电路 A0.2、A0.3、A0.4、A04-D030、A05、A06 与 M01–M10 均已归档，不是现行选项。它们的工程、BOM、Gerber 或坐标不得用于 A07 下单。
- A07 的预算上限、器件报价、标称封装 A07-PCBA.step 和拟合结果均不等于实测或成交结果；尚未完成厂方核对。
- 当前演示页是产品情景模拟，不是硬件操作界面，也不表示远程、视觉、多舱或 AI 功能已实现。

## 归档与重建

历史文件和旧演示统一放在[仓库归档目录](../archive/README.md)。A07 的 `build.py`/`fit.py` 仍会把归档中的 A05 旧工程与 A04 的 M11 参考作为只读输入；M11 的部分核对脚本也读取归档的 A0.2 引脚表、早期生产文件与生成源。归档只是依赖和追溯，不是恢复旧版本为当前方案。

在当前目录运行主机反读检查：

```powershell
python -X utf8 A07/verify.py
```

重建 A07 的完整说明见 [A07 说明](A07/README.md#从源码复现)；该脚本会改动生成文件，务必在副本中执行。M11 重建见 [M11 源文件说明](MECH-M11-Print/README.md)。
