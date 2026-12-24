from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from base64 import b64encode
d=Path
def pic(stem):return 'data:image/png;base64,'+b64encode(d(stem+'.png').read_bytes()).decode()
s="""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>M08 · 两件式旋锁</title>
<style>*{box-sizing:border-box}body{font:16px/1.6 "Microsoft YaHei",sans-serif;color:#112d2e;background:#edf1ef;margin:0}main{max-width:1120px;padding:4vw 20px;margin:auto}header,nav{display:flex;gap:10px;align-items:center;justify-content:space-between;flex-wrap:wrap}b,small{color:#00776a}h1{font-size:clamp(26px,3vw,38px);margin:10px 0}figure{margin:0;border-radius:14px;overflow:hidden;background:white}figcaption{padding:14px 20px}img{width:100%;display:block}.set{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:20px 0}button{font:inherit;border:0;cursor:pointer;background:white;border-radius:24px;padding:8px 18px;color:#124541}button.on{background:#0c4742;color:white}nav{justify-content:flex-start;margin:15px 0}#hero{aspect-ratio:2/1;object-fit:contain;background:#e6eae9}.set img{aspect-ratio:1.44;object-fit:cover}p{font-size:14px;color:#576868} @media(max-width:680px){.set{grid-template-columns:1fr}button{font-size:14px}}</style>
<main><header><b>ENV-02　 /　M08</b><small>Ø96 × 32.5 mm　·　结构试样</small></header>
<h1>直接拧顶盖，上下保持对称。</h1>
<nav><button class="on">合盖</button><button>正面</button><button>打开</button></nav>
<figure><img id="hero" alt="M08 单机"><figcaption id="cap"></figcaption></figure>
<div class="set"><figure><img src="@@underside@@"><figcaption><b>盖背</b>　三个短锁耳承力，两条长弧弹片提供阻力。</figcaption></figure><figure><img src="@@base@@"><figcaption><b>基座</b>　宽耳对宽口，顺时针转 20° 锁定。反拧后提起。</figcaption></figure></div>
<p>弹片越过凸点时需要向内退让约 0.30 mm。手感、松旷和寿命待打样。此版仅针对单机顶盖。</p></main>
<script>const pics=['@@angle@@','@@front@@','@@open@@'],txt=['外圈同色、等高、直角边。锁紧机构全部藏在盖内。','上盖 3.5 mm　 /　上下接缝各 0.4 mm　 /　底圈 3.5 mm','只拆下一件顶盖。中心五针固定在基座。'],btns=[...document.querySelectorAll('button')];btns.forEach((b,i)=>b.onclick=()=>{document.getElementById('hero').src=pics[i];document.getElementById('cap').textContent=txt[i];btns.forEach(k=>k.classList.toggle('on',k===b))});btns[0].click()</script></html>"""
for k in ['front','open','base','angle','underside']:s=s.replace('@@'+k+'@@',pic(k))
d('M08.html').write_text(s,encoding='utf8')
files=[*d('CAD').glob('*'),*d('.').glob('*.png'),*d('.').glob('*.py'),d('README.md'),d('fit.json'),d('dimensions.json'),d('M08.html')]
with ZipFile('M08.zip','w',ZIP_DEFLATED) as z:
 for f in files:z.writestr(f.as_posix(),f.read_bytes())
with ZipFile('M08.zip') as z:assert z.testzip()==None;print(z.namelist())

