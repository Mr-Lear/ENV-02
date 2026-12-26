from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
files=[Path(n) for n in ['README.md','M07.html','fit.json','assembled.png','explode.png','lid.png','bottom.png','capbottom.png','model.py','stack.py','twist.py','inspect_fit.py','motion.py','dimensions.json','visual.py','mesh.py','demo.tpl','page.py']]+list(Path('CAD').glob('*'))
with ZipFile('ENV-02-M07.zip','w',ZIP_DEFLATED) as z:
    for f in files:
        data=f.read_bytes()
        if f.suffix=='.step':assert data.startswith(b'ISO-10303-21')
        if f.suffix=='.html':assert data.startswith(b'<!doctype')
        z.writestr(f.as_posix(),data)
with ZipFile('ENV-02-M07.zip') as z:
    assert z.testzip() is None
    print(len(z.namelist()),Path('ENV-02-M07.zip').stat().st_size)
