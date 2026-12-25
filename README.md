# ENV-02 · 模块化环境感知终端

ENV-02 把声音、光照、温湿度和运动感知集成在圆柱基座中，按使用场景叠加独立传感器模块。目标是让实验室、设备值守和 AI 应用能共用一套环境数据采集平台。

**当前为 M11 结构与 A0.4 电路的工程样机设计，待实物验证。** 上层空壳用于验证旋锁装配。演示中的扩展模块及远程功能属于产品设想，固件目录目前提供数据帧编解码代码。

## 从哪里开始

- [交互演示](sensor-device/index.html) 可下载后在浏览器打开，体验基座和扩展模块的组合。
- [A0.4 主板与烧录接口](ENV-02-CORE/A04/README.md) 已将六个分散测试点改为 J201 单排 2.54 mm 通孔。[主板打样与首件检查](ENV-02-CORE/A04/Release/PCB-A/下单与首件检查.md)
- [M11 结构及 A0.3 历史资料](ENV-02-CORE/Release/) 包含电路、PCB、结构模型与装配说明。下载后打开目录中的 `从这里开始.html`。
- [触点板说明](ENV-02-CORE/Release/PCB-B/README.md) 与 M11 打印件继续沿用。
- [开源项目工作指引](ENV-02-CORE/ENV-02-开源项目工作指引.md) 记录项目方向和验证计划。欢迎在 [Issues](https://github.com/Mr-Lear/ENV-02/issues) 分享应用需求、测试记录和改进建议。

## 目录说明

| 目录 | 内容 |
| --- | --- |
| [ENV-02-CORE](ENV-02-CORE/) | 基座硬件、结构迭代、固件与测试 |
| [ENV02-Demo](ENV02-Demo/) | 产品演示与场景素材 |
| [sensor-device](sensor-device/) | [独立网页仓库](https://github.com/Mr-Lear/sensor-device) 的文件快照，两个仓库分别更新 |
| [Pre-research](Pre-research/) | 早期产品定义与方案研究 |

根目录及历史设计目录保留早期方案。核对当前样机规格时主板请查阅 `ENV-02-CORE/A04`，打印件请查阅 `ENV-02-CORE/Release`，避免混用不同版本的文件。
