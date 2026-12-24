from stack import *
from collections import defaultdict
import ezdxf.math
eda=root.parent/'CORE-EVT-A'
netlist=json.loads((eda/'ENV02-native-netlist.json').read_text(encoding='utf-8-sig'))
components={a['props']['Designator']:a['props'] for a in netlist['components'].values()}
place={'J301':(0,usb0,180),'U201':(-28.055,0,90),'MIC61':(*pos(38.8-32.06*.0254,mic_angle),25),
       'U51':(39.5,0,0),'U52':(0,-43.6,180),'U53':(0,0,0),
       **{n:(x,y,90 if n=='U701' else 0) for n,(x,y,_,_,_) in blocks.items()}}
def draw_board(pcb,tag):
    f=cq.Workplane(obj=pcb).faces('>Z').val()
    w=[w.translate((0,0,-f.Center().z)) for w in f.Wires()]
    name='dxf/PCB_'+tag+'_REF.dxf'
    cq.exporters.exportDXF(cq.Workplane('XY').newObject(w),name)
    doc=ezdxf.readfile(name)
    assert doc.units==4 and not doc.audit().has_errors
    from ezdxf import edgesmith,edgeminer
    entities=list(doc.modelspace())
    edges=list(edgesmith.edges_from_entities_2d(entities))
    loops=list(edgeminer.find_all_simple_chains(edgeminer.Deposit(edges,gap_tol=1e-5)))
    assert all(edgeminer.is_loop(chain,gap_tol=1e-5) for chain in loops)
    assert len(loops)+sum(e.dxftype()=='CIRCLE' for e in entities)==len(w)
    print(name,len(w),'closed loops')
    pcb.exportStep('step/Board_'+tag+'_REF.step')
    pcb.exportStl('stl/Board_'+tag+'_REF.stl',relative=False,tolerance=.01,angularTolerance=.07)
def rows():
    for ref,(x,y,t) in place.items():yield ['A',ref,components[ref].get('Supplier Part',''),x,y,t,'EDA_ORIGIN_TRIAL']
    for board,items,prefix,first in [('A',tp,'TP',205),('A',wa,'WA',1),('B',wb,'WB',1),('B',pins,'J',701)]:
        for i,(x,y) in enumerate(items):yield [board,prefix+str(first+i),net(prefix+str(first+i)),x,y,0,'PAD_CENTER']
    for board,items,d in [('A',studs,2.4),('B',bp,2.3)]:
        for i,(x,y) in enumerate(items):yield [board,'Mount'+str(i+1),'D'+str(d),x,y,0,'MOUNT_TRIAL']
    yield ['A','MIC_PORT','D0.50',*mic,0,'NPTH_TRIAL']
def check_pads():
    idmap={components[ref]['Footprint']:ref for ref in place}
    found=defaultdict(list)
    ref=None
    for ln in next((eda/'ENV02-CORE-EVT-A').rglob('*.esch2')).read_text(encoding='utf-8-sig').splitlines():
        if '||' not in ln:continue
        h,b=ln.rstrip('|').split('||',1)
        t=json.loads(h)['type']
        if t=='DOCHEAD':ref=idmap.get(json.loads(b).get('uuid'))
        if not ref or t!='PAD':continue
        o=json.loads(b)
        x,y,t=place[ref]
        cx,cy=o['centerX']*.0254,o['centerY']*.0254
        d=o['defaultPad']
        a=radians(t)
        if d['padType']=='POLYGON':
            path=d['path']
            assert all(isinstance(v,(int,float)) or v=='L' for v in path),ref
            coords=[v*.0254 for v in path if v!='L']
            pts=list(zip(coords[::2],coords[1::2]))
        else:
            ang=radians(o['padAngle'])
            pts=[(cx+u*cos(ang)-v*sin(ang),cy+u*sin(ang)+v*cos(ang)) for u in [-d['width']*.0127,d['width']*.0127] for v in [-d['height']*.0127,d['height']*.0127]]
        globalpts=[(x+i*cos(a)-j*sin(a),y+j*cos(a)+i*sin(a)) for i,j in pts]
        found[ref].append((o['num'],globalpts))
    from OCP.BRepClass import BRepClass_FaceClassifier
    from OCP.gp import gp_Pnt
    from OCP.TopAbs import TopAbs_OUT
    top=cq.Workplane(obj=pcba).faces('>Z').val()
    fails=[]
    for ref,groups in found.items():
        for name,points in groups:
            for x,y in points:
                if BRepClass_FaceClassifier(top.wrapped,gp_Pnt(x,y,A),1e-5).State()==TopAbs_OUT:
                    fails.append((ref,name,round(x,3),round(y,3)))
                    break
    assert set(found)==set(place)
    print('EDA pad count',sum(len(v) for v in found.values()),'failures',fails[:20])
    out={'pad_records':{ref:len(g) for ref,g in found.items()},'outside':fails}
    Path('pad-check.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':
    with open('mount.csv','w',encoding='utf-8-sig',newline='') as f:
        wr=csv.writer(f)
        wr.writerow(['Board','Ref','Part_or_net','X_mm','Y_mm','CCW_deg','Reference'])
        for board,ref,item,x,y,t,role in rows():wr.writerow([board,ref,item,round(x,5),round(y,5),t,role])
    check_pads()
    draw_board(pcba,'A')
    draw_board(pcbb,'B')

