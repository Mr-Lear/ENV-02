from wire import *
sys.path.insert(0,str(root.parents[1]/'tmp/renderlib'))
import mitsuba as mi
mi.set_variant('scalar_rgb')
import numpy as np
from PIL import Image
from time import perf_counter
import drjit as dr
dr.set_thread_count(min(12,os.cpu_count() or 4))
Tr=mi.ScalarTransform4f
def rgb(v):return dict(type='rgb',value=v)
def vec(v): return np.array(v,dtype=float)
def finish(c,metal=0.,rough=.38):
    v=(np.array(list(bytes.fromhex(c)))/255)**2.2
    return dict(type='principled',base_color=rgb(v.tolist()),metallic=metal,roughness=rough)
def mesh(shape,style):
    vv,ff=shape.tessellate(.016,.065)
    vert=np.array([v.toTuple() for v in vv],np.float32)
    tri=np.array(ff,'i')
    xyz=vert[tri]
    normals=np.cross(xyz[:,1]-xyz[:,0],xyz[:,2]-xyz[:,0])
    vn=np.zeros_like(vert)
    normals/=np.maximum(1e-10,np.linalg.norm(normals,axis=1)[:,None])
    for i in range(3):np.add.at(vn,tri[:,i],normals)
    vn/=np.maximum(1e-10,np.linalg.norm(vn,axis=1)[:,None])
    props=mi.Properties()
    props['bsdf']=mi.load_dict(style)
    m=mi.Mesh('cad',len(vv),len(ff),props,has_vertex_normals=True)
    p=mi.traverse(m)
    p['vertex_positions']=vert.flatten()
    p['faces']=tri.astype('uint32').flatten()
    p['vertex_normals']=vn.flatten()
    p.update()
    return m
def view(name,w,h,eye,scale,spp,explode=False):
    start=perf_counter()
    mode='A'
    dz={g:0 for g in range(9)}
    dz[8]=80
    target=vec((0,0,27 if name=='stack' else 32.5))
    target=vec((0,0,16.25)) if name!="low" else vec((0,51,15.5))
    cam=target+vec(eye)*.45
    scene={'type':'scene','integrator':dict(type='path',max_depth=3),
        'sensor':dict(type='orthographic',to_world=Tr.look_at(origin=cam.tolist(),target=target.tolist(),up=[0,0,1]) @ Tr.scale([scale,scale,scale]),
        film=dict(type='hdrfilm',width=w,height=h,filter=dict(type='gaussian',stddev=.5)),sampler=dict(type='independent',sample_count=spp))}
    scene['environment']=dict(type='constant',radiance=rgb([.27,.29,.31]))
    def light(key,loc,width,height,power,tint):
        scene[key]=dict(type='rectangle',to_world=Tr.look_at(origin=(target+loc).tolist(),target=target.tolist(),up=[0,0,1]) @ Tr.scale([width,height,1]),
                  emitter=dict(type='area',radiance=rgb((vec(tint)*power).tolist())))
    light('softbox',[-145,-160,225],155,120,2.15,[1,.965,.905])
    light('rim',[70,145,175],130,82,2.4,[.92,.967,1])
    light('fill',[180,-108,49],64,112,.82,[1,.98,.95])
    scene['ground']=dict(type='rectangle',to_world=Tr.scale([2000,2000,1]),bsdf=dict(type='diffuse',reflectance=rgb([.78,.805,.82])))
    if name=='front':
        del scene['ground']
        scene['wall']=dict(type='rectangle',to_world=Tr.translate([0,108,55]) @ Tr.rotate([1,0,0],90) @ Tr.scale([260,180,1]),bsdf=dict(type='diffuse',reflectance=rgb([.83,.85,.88])))
    opened=name in ('stack','section')
    asm=full(6 if name=='service' else 0)
    if name=='section':
        keep=rect(-50,0,100,120,-1,75)
    if name=="low":asm.update(cable())
    for tag,(s,c,g) in asm.items():
        if name=='stack' and g in (3,6,8):continue
        if name=='section':
            if s.BoundingBox().xmin>=-.00001:continue
            if s.BoundingBox().xmax>.00001:s=s.intersect(keep)
            if not s.Solids():continue
        if g==7:continue

        if tag=='J301_REF' and name!='section':
            s=s.cut(capsule(8.3,2.75,A+1.7,ri-4,ri))
            scene['tongue']=mesh(capsule(6.6,.66,A+1.7,ri-4,ri-1.3).translate((0,0,dz[g] if explode else 0)),finish(ink))
            scene['dark']=mesh(capsule(8.3,2.75,A+1.7,ri-3.99,ri-3.98).translate((0,0,dz[g] if explode else 0)),finish('0b121c'))
        metal=.78 if c in (gold,silver) else .02
        rough=.26 if c in (silver,gold,'507885') else .42
        if tag in ('03_Sleeve','05_Lid'):c='e1ded5'
        if tag=='04_Optical_window':c='243b45'
        if tag in ('01_Base','Cover_A'):metal=.49;rough=.39
        if explode and g==8:s=s.rotate((0,0,S+2),(310,142,S+2),-72)
        scene[tag]=mesh(s.translate((0,0,dz[g] if explode else 0)),finish(c,metal,rough))
    print('Rendering',name,w,h,flush=True)
    img=mi.render(mi.load_dict(scene),spp=int(os.getenv('SAMPLES',spp)))
    v=np.array(img)
    v=np.maximum(v,0)*.95
    v=np.where(v>.75,.75+.25*(1-np.exp(-4*(v-.75))),v)
    samples=np.uint8(np.clip(v**(1/2.2)*255,0,255))
    import cv2
    img=Image.fromarray(cv2.bilateralFilter(samples,7,31,1.7))
    img.save(name+'.png')
    print(name,perf_counter()-start,flush=True)
if __name__=='__main__':
    for name in sys.argv[1:]:
        if name=='face':view('face',1140,754,[140,-310,123],62,80)
        if name=='low':view('low',1380,562,[345,150,94],126,80)
        if name=='section':view('section',1170,610,[360,0,35],60,76)
