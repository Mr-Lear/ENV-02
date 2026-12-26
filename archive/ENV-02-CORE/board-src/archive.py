from fp import *
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
p=Path('../Release/Source');p.mkdir(exist_ok=True)
with ZipFile(p/'PCB-A-source.zip','w',ZIP_DEFLATED) as z:
 z.writestr('README.md',"""# PCB-A 源文件

在独立空目录中解压。Python 3.11 + Shapely 2.2，Node.js 24。可选装配图依赖 ReportLab、PyMuPDF 与 Windows 微软雅黑字体。使用本包内按原库提取的焊盘数据和 Circuit 的引脚表，所有坐标以板心为原点，+Y 后方，单位 mm。以下命令在解压后的 board-src 目录内执行，生成结果位于同级 Release/PCB-A。本生成器仅针对现有网表和布局，修改时需重新核对手工走线、阻抗、铜环、最小间距及网络回读。

    python lay.py
    python routes.py
    node routing.js
    python silk.py
    python -c "from build import *;verify()"
    python draw_assy.py

out.json 是自动布线快照。若无需重算，可跳过前三步，直接从 python silk.py 开始。verify 只做几何筛查，需要独立做生产文件回读和制造审核。""")
 for f in ['lay.py','routes.py','routing.js','review.py','build.py','silk.py','out.json','assembly.py','draw_assy.py']:
  txt=Path(f).read_text(encoding='utf-8-sig')
  if f=='draw_assy.py':txt=txt.split('f=pm.open(')[0]
  z.writestr('board-src/'+f,txt)
 src=Path('fp.py').read_text(encoding='utf-8-sig')
 z.writestr('board-src/fp.py',"import json,csv\nFP=json.load(open('pads.json',encoding='utf8'))\n"+src[src.index('nets={};foot={}'):src.index("if __name__")])
 z.writestr('board-src/pads.json',json.dumps({k:[{a:p[a] for a in ['centerX','centerY','num','defaultPad','padAngle']} for p in v] for k,v in FP.items()},indent=1))
 for f in ['Release/Circuit/PinMap.csv','Release/Circuit/PCB-A-BOM.csv','CORE-EVT-A/Footprint-Map.csv']:z.write('../'+f,f)

