from pathlib import Path
from PIL import Image
import io,base64
s=Path('demo.tpl').read_text('utf-8-sig').replace('@@mesh@@',Path('geo.json').read_text())
for k in ['assembled','lid','bottom','capbottom']:
 b=io.BytesIO();Image.open(k+'.png').convert('RGB').save(b,'JPEG',quality=91)
 s=s.replace('@@'+k+'@@','data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode())
Path('M07.html').write_text(s,encoding='utf8')
print(len(s))
