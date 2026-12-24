from pathlib import Path
import hashlib,zipfile,json,re,io,shutil,struct,csv
p=Path('ENV-02-CORE/Release')
(p/'产品说明书.html').write_bytes(Path('sensor-device/index.html').read_bytes())
a=p/'PCB-A'
b=p/'PCB-B'
def digest(f): return hashlib.sha256(f.read_bytes()).hexdigest()
assert digest(a/'CORE-A03-Gerber.zip')==json.loads((a/'CAM-readback.json').read_text())['sha256']
for f in [p/'从这里开始.html',p/'Mechanical/装配与下单.html']:
 for u in re.findall(r'(?:href|src)="(.+?)"',f.read_text('utf-8-sig')):
  if not u.startswith(('https:','data:','#')):
   assert (f.parent/u).exists(),u
def pack(dst,fs,base):
 with zipfile.ZipFile(dst,'w',8,compresslevel=6) as z:
  for f in sorted(fs):
   z.writestr(str(f.relative_to(base).as_posix()),f.read_bytes())
 with zipfile.ZipFile(dst) as z:
  assert not z.testzip()
  print(dst.name,len(z.namelist()),dst.stat().st_size)
def test(z):
 assert not z.testzip()
 for n in z.namelist():
  data=z.read(n)
  if n.endswith('.zip'):test(zipfile.ZipFile(io.BytesIO(data)))
  if n.endswith('.csv'):assert '\x00' not in data.decode('utf-8-sig')
  if n.endswith('.pdf'):assert data.startswith(b'%PDF')
  if n.endswith('.stl'):assert len(data)==84+50*struct.unpack('<I',data[80:84])[0]
  if n.endswith('.step'):assert data.startswith(b'ISO-10303-21')
  if n.endswith(('.GTL','.G1','.G2','.GBL','.GKO')):assert b'M02*' in data and b'MOMM' in data
  if n.endswith('.drl'):assert data.startswith(b'M48')
with zipfile.ZipFile(p/'M11-Mechanical.zip') as z:
 for n in z.namelist():
  assert z.read(n)==(p/'Mechanical'/n).read_bytes(),n
smt=p/'A03-SMT.zip'
pack(smt,[a/f for f in ('PCB-A-BOM.csv','PCB-A-CPL.csv','PCB-A-Assembly.pdf','下单与首件检查.md')],a)
mats=p/'Source/M11-model-source.zip'
pack(mats,[f for f in Path('ENV-02-CORE/MECH-M11-Print').iterdir() if f.suffix in ['.py','.json','.html']],Path('ENV-02-CORE/MECH-M11-Print'))
(p/'Source/check-a.py').write_bytes(Path('tmp/check-a.py').read_bytes())
files=[f for f in p.rglob('*') if f.is_file() and ('__pycache__' not in f.parts) and f.name not in ['M11-Mechanical.zip','A03-SMT.zip','SHA256.txt']]
(p/'SHA256.txt').write_text(''.join(digest(f)+'  '+f.relative_to(p).as_posix()+'\n' for f in sorted(files)),encoding='utf8')
dst=p.parent/'ENV02-M11-A03.zip'
pack(dst,files+[p/'SHA256.txt'],p)
for f in [dst,smt,p/'M11-Mechanical.zip']:
 with zipfile.ZipFile(f) as z:test(z)
print('PASS')

