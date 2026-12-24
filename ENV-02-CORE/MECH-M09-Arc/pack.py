from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import json
d=json.loads(Path('check.json').read_text())
assert not any(d[k] for k in ('cold_pairs','sense_pairs','cap_pairs'))
assert len(d['theta_lift_deflection_overlap'])==30 and d['samples']==12005
files=[*Path('CAD').glob('*'),*[Path(n) for n in ('M09.html','README.md','check.json','contact.png','deck.png','macro.png','demo.png','dimensions.json','model.py','stack.py','foundation.py','symmetric.py','pairs.py','tracks.py','interlock.py','verify.py','show.py','demo.tpl','page.py','test.cjs','pack.py')]]
with ZipFile('ENV-02-M09.zip','w',ZIP_DEFLATED) as z:
 for p in files:
    b=p.read_bytes()
    if p.suffix=='.step':assert b.startswith(b'ISO-10303-21')
    if p.suffix=='.html':assert b'@@' not in b and b.startswith(b'<!doctype')
    z.writestr(p.as_posix(),b)
with ZipFile('ENV-02-M09.zip') as z:
 assert z.testzip() is None
 print(len(z.namelist()),Path('ENV-02-M09.zip').stat().st_size)
