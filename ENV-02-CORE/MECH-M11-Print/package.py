from pathlib import Path
import zipfile,re
d=Path('../Release/Mechanical')
guide=Path('guide.html').read_text(encoding='utf-8-sig').replace('主板位置基于布板源，针板按 Gerber 钻孔和板框核对。','主板按 Gerber 板框、USB 槽、线孔、固定孔及 CPL 关键器件中心核对，针板按 Gerber 钻孔和板框核对。')
(d/'装配与下单.html').write_text(guide,encoding='utf8')
for link in re.findall('(?:href|src)="([^"]+)"',guide):
    if not link.startswith('https'):assert (d/link).exists(),link
assert len(list((d/'STL').glob('*.stl')))==9 and len(list((d/'STEP').glob('*.step')))==9
for zname,files in [('M11-Print-9pcs.zip',(d/'STL').glob('*.stl')),('M11-Mechanical.zip',d.rglob('*'))]:
    fn=d.parent/zname
    with zipfile.ZipFile(fn,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
        for f in sorted(files):
            if f.is_file():
                k=f.name if '9pcs' in zname else f.relative_to(d)
                z.writestr(str(k).replace(chr(92),'/'),f.read_bytes())
    with zipfile.ZipFile(fn) as z:
        assert z.testzip()==None
        assert all(z.read(k).startswith(b'ISO-10303-21')for k in z.namelist() if k.endswith('.step'))
        print(fn,len(z.namelist()),fn.stat().st_size)

