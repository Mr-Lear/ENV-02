from pathlib import Path
import csv,json,sys,subprocess,pymupdf
def rows(p):
 with open(p,'r',encoding='utf-8-sig') as f:return list(csv.reader(f))[1:]
def state(p):return {r[2]+'.'+r[3]:r[5] for r in rows(p)}
old=state('../../CORE-EVT-A/PinMap.csv');new=state('PinMap.csv')
assert set(old)<=set(new)
change={r:(v,new[r])for r,v in old.items() if new[r]!=v};adds={r:v for r,v in new.items() if r not in old}
assert set(change)=={'U201.13','U201.14','J301.A6','J301.A7','J301.B6','J301.B7'} and all(v[0]=='NC' for v in change.values())
assert len(adds)==10
assert set(v.split('.')[0]for v in adds)=={'D304','R317','R318'}
pdf=pymupdf.open('output/pdf/ENV02-CORE-SCH.pdf');assert len(pdf)==5
assert all('A0.3' in p.get_text() for p in pdf)
assert all(s in pdf[4].get_text() for s in ('D304','R317','R318','USB_DM','USB_DP','MCU_DM','MCU_DP'))
f=subprocess.run([sys.executable,'-X','utf8','check.py'],check=True,capture_output=True)
out={'scope':'Electrical connectivity only. Layout, assembly, native DRC and measurements are separate.','schematic_pdf_pages':len(pdf),'legacy_pins':len(old),'pins':len(new),'changed':change,'added':adds,'tests':f.stdout.decode('utf-8').splitlines()}
print(out)
Path('verification.json').write_text(json.dumps(out,indent=2),encoding='utf8')
