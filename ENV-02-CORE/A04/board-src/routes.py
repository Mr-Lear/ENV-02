# Frozen unrelated tracks from A0.3; six obsolete test point branches removed.
import json
from pathlib import Path
o=json.loads(Path('baseline.json').read_text())
def track(n,l,*xy):
 o['tr'].append(dict(n=n,l=l,w=.15,xy=xy))
def via(n,x,y):
 o['vias'].append(dict(n=n,x=x,y=y))
# Move CC2 sense elbow clear of the square ground pad.
cc=next(t for t in o['tr'] if t['n']=='CC2_SENSE' and [-32.75,13.6] in t['xy'])
k=cc['xy'].index([-32.75,13.6])
cc['xy'][k-1:k+2]=[[-23.95,22.95],[-33.1,13.8],[-33.1,12.8]]
# GND and 3V3 connect directly to internal planes via plated barrels.
via('TX0_PAD',-34.75,12.95)
track('TX0_PAD',0,(-34.75,11.5),(-34.75,12.95))
track('TX0_PAD',1,(-34.75,12.95),(-26.47,12.95),(-23.92,15.5))
track('U0RXD',0,(-31.85,8.9),(-31.85,12.2),(-30.05,14),(-22.88,14),(-21.38,15.5))
track('BOOT',0,(-19.25,11.5),(-19.25,15.09),(-18.84,15.5))
via('MCU_EN',-29,-15)
track('MCU_EN',0,(-31.75,-15),(-29,-15))
track('MCU_EN',1,(-16.30,15.5),(-16.30,11.3),(-22.8,4.8),(-22.8,.35),(-30.85,-7.70),(-30.85,-13.15),(-29,-15))
Path('out.json').write_text(json.dumps(o))
