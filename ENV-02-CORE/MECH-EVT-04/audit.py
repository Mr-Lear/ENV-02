from stack import *
from itertools import combinations
result={}
def test(label,asm,save=True):
    issues=[]
    for n,(s,c,g) in asm.items():
        assert s.isValid() and len(s.Solids())==1,n
    bb={n:s.BoundingBox() for n,(s,c,g) in asm.items()}
    for n,m in combinations(asm,2):
        if not save and 9 not in (asm[n][2],asm[m][2]): continue
        u,v=bb[n],bb[m]
        if any(getattr(u,a+'max')<getattr(v,a+'min')+1e-6 or getattr(v,a+'max')<getattr(u,a+'min')+1e-6 for a in 'xyz'):continue
        vol=asm[n][0].intersect(asm[m][0]).Volume()
        if vol>1e-5:issues.append([n,m,round(vol,6)])
    print(label,len(asm),issues,flush=True)
    if save:
        doc=cq.Assembly(name='M04_'+label)
        for n,(s,c,g) in asm.items():
            doc.add(s,name=n,color=cq.Color(*[v/255 for v in bytes.fromhex(c)]))
        path='step/M04_'+label+'.step'
        doc.save(path)
        obj=cq.importers.importStep(path).val()
        assert obj.isValid() and len(obj.Solids())==len(asm)
    result[label]=dict(count=len(asm),overlaps_mm3=issues,scope='all' if save else 'wires_only')
def main():
    normal=full()
    test('closed',normal)
    test('service6',full(6))
    test('mated',full(gauge=True))
    for h in range(1,6):test('wire_'+str(h),full(h),False)
    dims={}
    for n,p in [('12x6',plug),('14x8',plug_big)]:
        dims[n]={'shell_overlap_mm3':round(p.intersect(body).Volume(),3),'mask_distance_mm':round(p.distance(parts['J301_Edge_mask'][0]),3)}
    result['fit']=dict(plug_gauges=dims,wire_mm=run,wa=wa,wb=wb,tip_clearance_mm=[round(normal['Cover_A'][0].distance(normal['J70'+str(i)][0]),3) for i in range(1,6)],
                       wire_lift_centrelines={h:profile(h) for h in [0,6]},wire_to_lid=[round(normal['WB'+str(i)][0].distance(parts['05_Lid'][0]),3) for i in range(1,6)])
    Path('checks.json').write_text(json.dumps(result,indent=2))
    print(result['fit']['plug_gauges'],result['fit']['wire_to_lid'])
    assert not any(q.get('overlaps_mm3') for q in result.values())
if __name__=='__main__':main()

