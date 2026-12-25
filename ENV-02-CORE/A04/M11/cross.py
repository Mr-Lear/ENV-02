from audit import *
from shapely import Polygon
d=Path('../Release/PCB-A')
z=zipfile.ZipFile(d/'CORE-A04-Gerber.zip')
t=z.read('NPTH.drl').decode().replace('\r','')
xy=lambda t:[(float(x)-50,float(y)-50)for x,y in re.findall(r'X([\d.]+)Y([\d.]+)',t)]
do('A_gerber_NPTH',all(any(close(h[:2],p)for p in xy(t))for h in holes) and len(xy(t))==7 and all(f'C{x:.4f}'in t for x in [2.4,.5,.6]))
t=z.read('PTH.drl').decode().replace('\r','')
from slots import read_slots
slots=read_slots(t)
do('A_USB_slots',len(slots)==4 and all(any(close(i,(x,y-l/2)) and close(j,(x,y+l/2))for i,j in slots)for x in [-4.325,4.325]for y,l in [(42.83,.4),(38.65,.7)]))
do('A_wire_holes',all(any(close((x,27.5),p)for p in xy(t))for x in [-6,-3,0,3,6]))
do('A_J201_PTH',all(any(close((x,15.5),v) for v in xy(t)) for x in [-29,-26.46,-23.92,-21.38,-18.84,-16.30]))
t=z.read('CORE-A04.GKO').decode()
actual=Polygon([(float(x)/1e6-50,float(y)/1e6-50)for x,y in re.findall(r'X(\d+)Y(\d+)D0[12]',t)])
do('A_outline_geometry',actual.is_valid and actual.hausdorff_distance(outline)<.005)
q={r[0]:[float(r[1].replace('mm',''))-50,float(r[2].replace('mm',''))-50,float(r[4])]for r in list(csv.reader((d/'PCB-A-CPL.csv').open(encoding='utf-8-sig')))[1:]}
do('A_CPL_ref_centers',all(close(q[k],v)for k,v in {'J301':(0,40.356,180),'U52':(0,-43.5,180),'U51':(39.5,0,0),'U201':(-31.75,0,90),'MIC61':(16.3976,-34.3507,0)}.items()))
Path('../Release/Mechanical/REFERENCE/interfaces.json').write_text(json.dumps(ans,indent=2))

