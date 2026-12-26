from interlock import *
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
    target=vec((0,0,{'contact':11,'deck':17,'macro':12,'whole':19}[name]))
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
    asm=powered()
    for tag,(sh,c,g) in asm.items():
        if name in ('contact','macro'):
            if g!=7:continue
            sh=sh.rotate((0,0,28),(0,1,28),180).translate((0,0,-17))
            if tag=='Body':c='e5e1da'
            if tag.startswith('J70'):c='f8bf58'
            if tag=='Module_board':c='12695b'
        if name=='deck' and g==7:continue
        if tag=='01_Base':c='aeb9be'
        if tag in ('03_Sleeve','05_Lid'):c='eeeae3'
        if tag=='04_Optical_window':c='202e34'
        scene[tag]=mesh(sh,finish(c,.38 if c in ('f8bf58','aeb9be') else .06,.34))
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



for n in sys.argv[1:]:
 if n=='contact':view(n,1020,810,[58,-210,270],59,44)
 if n=='macro':view(n,1120,746,[0,-125,340],21,52)
 if n=='deck':view(n,1060,810,[42,-190,246],63,42)
