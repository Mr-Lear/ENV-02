# ENV-02 M02 顶盖对比

打开 [方案评审页](ENV02-M02.html) 查看两套方案、四张图片和打样计划。该页面可独立离线使用。A 为全盖，B 为中央盖。拆盖图为翻转展示，装拆动作沿轴线。图中印字、配色、螺钉头与插座内部仅用于显示。

- step/ENV02_M02_A.step 和 step/ENV02_M02_B.step 是带盖样机，step/ENV02_M02_gauge.step 是共用接口锁合试件。Cap_A、Cap_B 为单独盖体。
- stl 仅供试形。两只盖子与 M02 承座配套，分别测试。三处限位分布半径 29 mm，锁合面高 61 mm，请勿套用旧模型支承位置。中央盖外圈三处塞盖的固定方式待试验，当前留有装配间隙。
- 必须验证上拔操作、侧向偏载和卡钩弹性。暂未做注塑拔模、圆角优化及量产公差设计。供电、声学、天线、传感器和线束仍需联合布局。图中电子件为占位模型。
- Python 3.11，CadQuery 2.6.1，ezdxf 1.4.5。运行 python verify.py 重新生成几何和静态干涉检查记录。模型参数位于 dimensions.json。脚本按当前设计尺寸开发，改动后需复核装配。
- 渲染使用 Mitsuba 3.9.1、OpenCV、Pillow 和 Arial 字体。设置环境变量 SAMPLES=96 后运行 python render.py 2 A-closed B-closed A-lift B-lift，再运行 python package.py。若更改参数，请同步更新 review.template.html 的说明和数值。

