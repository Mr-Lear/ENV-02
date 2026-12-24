from pathlib import Path
import base64,io
from PIL import Image
s=Path('demo.tpl').read_text('utf-8-sig')
for k in ['contact','deck']:
 b=io.BytesIO()
 Image.open(k+'.png').convert('RGB').save(b,'JPEG',quality=91)
 s=s.replace('@@'+k+'@@','data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode())
Path('M09.html').write_text(s,encoding='utf-8')
