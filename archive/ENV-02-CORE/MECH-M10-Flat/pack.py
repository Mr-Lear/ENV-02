from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import base64,io,json
from PIL import Image
pics=['module','detail','base','open','angle','front','bottom']
def uri(k):
 s=io.BytesIO()
 Image.open(k+'.png').convert('RGB').save(s,'JPEG',quality=92)
 return 'data:image/jpeg;base64,'+base64.b64encode(s.getvalue()).decode()
html="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ENV-02 · M10 平底接口</title><style>
*{box-sizing:border-box}body{margin:0;background:#eef2f1;color:#163834;font:16px/1.6 "Microsoft YaHei",sans-serif}main{max-width:1120px;margin:auto;padding:25px 18px}small{color:#157263;letter-spacing:1px;font-weight:bold}h1{margin:6px 0 16px;font-size:clamp(24px,3vw,36px)}figure{margin:0;background:white;overflow:hidden;border-radius:16px}img{width:100%;display:block}figcaption{padding:14px 18px}figcaption b{display:block}p{margin:3px 0 0;font-size:14px;color:#536b68}section{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin:14px 0}section img{aspect-ratio:1.35;object-fit:cover}nav{display:flex;gap:8px;flex-wrap:wrap;margin:20px 0 12px}button{padding:8px 16px;border:none;border-radius:100px;background:white;cursor:pointer;font:inherit;font-size:14px;color:inherit}button[aria-pressed=true]{background:#075a51;color:white}#gallery img{height:min(48vw,490px);object-fit:contain;background:#d5d9db}aside{padding:15px 0}a{color:#006458} @media(max-width:690px){section{grid-template-columns:1fr}button{font-size:13px;padding:6px 12px}figcaption{padding:12px}}
</style><main><small>ENV-02　 /　 M10　平底旋锁</small>
<h1>底面平放，锁头藏在盖下。</h1>
<section><figure><img src="@@module@@" alt="模块底面"><figcaption><b>模块朝下的一面</b><p>五个金属圆点，三个浅锁孔。触点内缩 0.04 mm。</p></figcaption></figure>
<figure><img src="@@base@@" alt="下层接收面"><figcaption><b>基座或模块朝上的一面</b><p>对准宽口，轻按顺拧 4°。三点软垫压紧止晃，反拧取下。</p></figcaption></figure></section>
<nav><button>合盖</button><button>正面</button><button>揭盖</button><button>圆点特写</button><button>底部脚垫</button></nav>
<figure id="gallery"><img id="img" src="@@angle@@" alt="产品细节"><figcaption id="info">Ø96 × 30 mm　·　上下端带各 3.5 mm</figcaption></figure>
<aside><p>桌面静置试样。模块圆筒为展示占位。断电装拆，防晃、寿命和接触可靠性需实测。</p><p>参考　<a href="https://www.mi.com/global/support/faq/details/KA-230264/">小米手环 9</a>　<a href="https://www.mi.com/tw/support/faq/details/KA-608473/">小米 C701</a>　<a href="https://support.apple.com/en-gb/108361">Apple Smart Connector</a></p></aside></main>
<script>const img=document.getElementById('img'),info=document.getElementById('info'),buttons=[...document.querySelectorAll('button')],src=[img.src,'@@front@@','@@open@@','@@detail@@','@@bottom@@'],notes=[info.textContent,'两道接缝各 0.4 mm，保留同色直角端带。','单机和叠装共用一件顶盖。','圆点直径 2.52 mm，间距 3 mm。底面看，最右侧接 5 V。','主基座采用整片平底脚垫，桌面侧不露螺钉。'];buttons.forEach((b,i)=>b.onclick=()=>{img.src=src[i];info.textContent=notes[i];buttons.forEach((v,j)=>v.setAttribute('aria-pressed',i===j))});buttons[0].click()</script></html>"""
for k in pics:html=html.replace('@@'+k+'@@',uri(k))
assert '@@' not in html and html.count('data:image/jpeg')==7
Path('M10.html').write_text(html,encoding='utf-8')
files=[*Path('CAD').glob('*'),*[Path(k+'.png') for k in pics],*[Path(k) for k in ('M10.html','README.md','check.json','dimensions.json','model.py','stack.py','basis.py','pairs.py','flat.py','verify.py','visual.py','pack.py')]]
with ZipFile('ENV-02-M10.zip','w',ZIP_DEFLATED) as z:
 for f in files:
    data=f.read_bytes()
    if f.suffix=='.step':assert data.startswith(b'ISO-10303-21')
    z.writestr(f.as_posix(),data)
with ZipFile('ENV-02-M10.zip') as z:assert z.testzip() is None;print(len(z.namelist()),Path('ENV-02-M10.zip').stat().st_size)
