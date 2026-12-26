"""Run from MECH-M11-Print, checks current PCB source and B drill file."""
import csv, os, sys, zipfile, re, math, json
from pathlib import Path
work=Path(__file__).resolve().parent
sys.path.insert(0,str(work.parents[1]/'archive'/'ENV-02-CORE'/'board-src'))
os.chdir(work.parents[1]/'archive'/'ENV-02-CORE'/'board-src')
from lay import pads,holes,outline,pts,polar,Point,rect
os.chdir(work)
ans={}
close=lambda x,y:math.dist(x,y)<.003
byref=lambda r:{p['p']:(p['x'],p['y']) for p in pads if p['r']==r}
def do(label,flag):
    ans[label]=bool(flag)
    print(label,flag)
    assert flag
do('A_studs',all(any(close(h,(*polar(35,a),2.4)) for h in holes)for a in [42,132,222,318]))
lands=[p for p in pads if not p['r'].startswith('TP')]
do('A_standoff_copper_clear',all(Point(*polar(35,a)).distance(rect(p))>=2.3 for p in lands for a in [42,132,222,318]))
do('A_rail_clear',all(outline.distance(Point(*polar(44.3,a)))>3.7 for a in [60,150,245]))
do('A_mic',close(byref('MIC61')['3'],polar(38.8,-65)) and any(close(h,(*polar(38.8,-65),.5)) for h in holes))
do('A_U52_outward',byref('U52')['1'][0]<0 and close(pts['U52'][:2],(0,-43.5)))
do('A_U51_U201',close(pts['U51'][:2],(39.5,0)) and close(pts['U201'],(-28,0,90)))
do('A_USB_opening',close(pts['J301'],(0,40.356,180)) and all(close(byref('J301')[p],(x,y))for p,x,y in [('1',-4.325,38.65),('2',-4.325,42.83),('3',4.325,42.83),('4',4.325,38.65)]) and all(any(close(h,(x,39.15,.6))for h in holes)for x in [-2.9,2.9]))
do('A_wire',all(close(pts[f'WA{i+1}'][:2],(x,27.5))for i,x in enumerate([-6,-3,0,3,6])))
z=zipfile.ZipFile('../../archive/ENV-02-CORE/Release-legacy/PCB-B/ENV02-B-Gerber.zip')
def drilled(typ,d):
    t=z.read('ENV02-B-'+typ+'.drl').decode()
    assert f'C{d:.3f}' in t
    return set((float(x)-14,float(y)-8)for x,y in re.findall(r'X([\d.]+)Y([\d.]+)',t))
do('B_pins_and_wires',drilled('PTH',1)=={(x,y)for x in [-6,-3,0,3,6] for y in [0,5]})
do('B_mounts',drilled('NPTH',2.3)=={(x,y)for x in [-11,11]for y in [-5,5]})
do('B_outline',set((int(x),int(y))for x,y in re.findall(r'X(\d+)Y(\d+)',z.read('ENV02-B.GKO').decode()[60:]))=={(x,y)for x in [0,28000000]for y in [0,16000000]})
Path('../Release/Mechanical/REFERENCE/interfaces.json').write_text(json.dumps(ans,indent=2))
