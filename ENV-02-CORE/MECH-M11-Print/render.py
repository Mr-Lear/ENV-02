from release import *
sys.path.insert(0,str(root.parents[1]/'archive'/'tmp'/'renderlib'))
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
    target=vec((0,0,{'parts':180,'locked':26,'flip':8,'port':15,'front':15.3,'angle':15,'open':26,'base':16,'module':11,'detail':10,'bottom':15}[name]))
    cam=target+vec(eye)*(.62 if name=='parts' else .42)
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

    items=asm(name in ('parts','locked','flip'))
    for tag,(sh,c,g) in items.items():
        if name=='parts':
            if g==9 or tag in ('MIC_PCB_gasket','MIC_wall_gasket'):continue
            dz={1:0,2:40,3:90,4:124,5:124,6:171,8:210}[g]
            if tag=='UpperLock' or tag.startswith('Upper_'):dz=261
            if tag=='Cap':dz=309
            sh=sh.translate((0,0,dz))
        if name=='flip':
            if tag!='UpperShell':continue
            sh=sh.rotate((0,0,S),(0,1,S),180).translate((0,0,15-S))
        if tag in ('01_Base','Cap'):c='aeb9bf'
        if tag in ('03_Sleeve','05_Lid','Underside','dummy'):c='f1ede4'
        if tag=='04_Optical_window':c='1c3033'
        if tag=='02_Rubber_foot':c='848e92'
        if tag.endswith('_land'):c='dcac68'
        scene[tag]=mesh(sh,finish(c,.58 if tag.endswith('_land') else .43 if tag in ('01_Base','Cap') else .05,.34))
    print('Rendering',name,w,h,flush=True)
    img=mi.render(mi.load_dict(scene),spp=int(os.getenv('SAMPLES',spp)))
    v=np.array(img)
    v=np.maximum(v,0)*.95
    v=np.where(v>.75,.75+.25*(1-np.exp(-4*(v-.75))),v)
    samples=np.uint8(np.clip(v**(1/2.2)*255,0,255))
    import cv2
    img=Image.fromarray(cv2.bilateralFilter(samples,7,31,1.7))
    img.save(str(base/'REFERENCE'/(name+'.jpg')),quality=94)
    print(name,perf_counter()-start,flush=True)




for n in sys.argv[1:]:
 if n=='parts':view(n,700,2230,[118,-308,103],69,40)
 if n=='locked':view(n,1180,840,[112,-310,77],60,30)
 if n=='port':view(n,1080,780,[128,300,154],60,24)
 if n=='flip':view(n,1080,800,[75,-225,217],59,24)
