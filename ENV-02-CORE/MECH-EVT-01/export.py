from model import *
import itertools
def write_assy(stem,closed):
    doc=cq.Assembly(name=stem)
    solids={}
    for n,(shape,c,g) in parts.items():
        if not closed and g==7:continue
        if not closed and n.startswith('J70'):shape=pogo((int(n[-1])-3)*3,F)
        doc.add(shape,name=n,color=cq.Color(*[v/255 for v in bytes.fromhex(c)]))
        solids[n]=shape
    fname='step/'+stem+'.step'
    doc.save(fname)
    reload=cq.importers.importStep(fname).val()
    assert reload.isValid() and len(reload.Solids())==len(solids)
    hits=[]
    for (u,a),(v,b) in itertools.combinations(solids.items(),2):
        p,q=a.BoundingBox(),b.BoundingBox()
        if any(getattr(p,k+'max')<=getattr(q,k+'min')+1e-6 or getattr(q,k+'max')<=getattr(p,k+'min')+1e-6 for k in 'xyz'):continue
        vol=a.intersect(b).Volume()
        if vol>1e-5:hits.append([u,v,round(vol,5)])
    print(stem,len(solids),hits,flush=True)
    return dict(count=len(solids),static_overlaps_mm3=hits)
results={k:write_assy(k,mode) for k,mode in [('ENV02_base',False),('ENV02_mated',True)]}
for tag,obj in [('A',pcba),('B',pcbb)]:
    top=cq.Workplane(obj=obj).faces('>Z').val()
    profile=cq.Workplane('XY').newObject([w.translate((0,0,-top.Center().z)) for w in top.Wires()])
    name='dxf/Board_'+tag+'_REF.dxf'
    cq.exporters.exportDXF(profile,name)
    drawing=ezdxf.readfile(name)
    assert drawing.units==4 and not drawing.audit().has_errors
    results[tag]=dict(loops=len(top.Wires()),elements=len(drawing.modelspace()))
results.update(rails=rails,studs=studs,B_mount=bp,contact_xy=pins,mic_xy=mic,free_tip=B+F,contact_z=K,compressed=F-H)
Path('check.json').write_text(json.dumps(results,indent=2),encoding='utf-8')

