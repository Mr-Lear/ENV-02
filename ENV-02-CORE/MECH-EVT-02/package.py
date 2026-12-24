from pathlib import Path
import re,base64,zipfile,json,os
os.chdir(Path(__file__).parent)
checks=json.loads(Path('checks.json').read_text())
assert not any(a['overlap_mm3'] for a in checks.values())
src=Path("review.template.html").read_text(encoding="utf-8-sig")
def embed(m):
    blob=Path(m[1]+'.png').read_bytes()
    assert blob.startswith(b'\x89PNG') and int.from_bytes(blob[16:20],'big')>=920
    return 'data:image/png;base64,'+base64.b64encode(blob).decode('ascii')
output=re.sub(r'@@(.*?)@@',embed,src)
assert output.count('data:image/png;base64,')==4 and '@@' not in output
Path('ENV02-M02.html').write_text(output,encoding='utf-8')
with zipfile.ZipFile('ENV02-M02.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    for pattern in ['*.py','*.json','*.png','*.html','step/*.step','stl/*.stl','README.md']:
        for p in Path('.').glob(pattern):z.write(p)
with zipfile.ZipFile('ENV02-M02.zip') as z:
    assert z.testzip()==None
    print(z.namelist())

