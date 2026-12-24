# M11 机械装配源文件

在本目录使用已配置的 Python 3.11 运行。参考旧 M10 的外形，M11 的生成输入以此目录的 model.py、dimensions.json、stack.py、flat.py、release.py 为准。读取 ../CORE-EVT-A/PinMap.csv 获取五线通道。cadquery、ezdxf、mitsuba 模块分别取自工程 tmp/cadlib、tmp/renderlib。核验还需要 ../board-src 和 ../Release 中两板的生产文件。

```powershell
python -X utf8 release.py
python -X utf8 render.py parts locked flip port
python -X utf8 cross.py
python -X utf8 package.py
```

- release.py 可单独传入 parts、pose、asm。分别生成硬件分件、旋合姿态校验、总装及短线检查。输出放在 ../Release/Mechanical。
- cross.py 对比生产源、实际 Gerber 钻孔及板框和贴片中心。板框单位 mm，基座圆心为原点，Y 正向为 Type-C 方向。A 版图圆心平移至 (50,50)，B 平移至 (14,8)。铜层、电气、器件引脚对应关系与所有焊点及实物装配须另外复核。
- package.py 将 guide.html 写入装配包，在 ../Release 下输出 M11-Mechanical.zip、M11-Print-9pcs.zip，并重新读取验证。分件 STEP、STL 已自动移至独立局部坐标，需看位置关系时打开 REFERENCE 下的装配 STEP。
- 不要混用 M10 的针孔尺寸和 M11 的承座。空舱只做装拆试样。实际装配参阅 ../Release/Mechanical/装配与下单.html。

