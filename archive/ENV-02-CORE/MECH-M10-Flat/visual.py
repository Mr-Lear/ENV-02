from flat import *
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
    target=vec((0,0,{'front':15.3,'angle':15,'open':26,'base':16,'module':11,'detail':10,'bottom':15}[name]))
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
    asm=assembly(False)
    if name=='base':asm.pop('Cap')
    if name in ('module','detail'):
        asm={**coins,'Underside':(panel,white,7),'dummy':(cyl(48,S+2.80,S+11.8).cut(cyl(14,S+2.75,S+4.3)),white,7)}
    for tag,(sh,c,g) in asm.items():
        if tag=='Cap' and name=='open':sh=rot(sh,4).translate((0,0,24))
        if name in ('module','detail'):
            sh=sh.rotate((0,0,S),(0,1,S),180).translate((0,0,12-S))
        if name=='bottom':
            sh=sh.rotate((0,0,15),(0,1,15),180)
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
    img.save(name+'.png')
    print(name,perf_counter()-start,flush=True)



for n in sys.argv[1:]:
 if n=='front': view(n,1320,560,[0,-370,0],59,48)
 if n=='angle': view(n,1210,700,[120,-300,83],59,48)
 if n=='open': view(n,980,860,[140,-300,158],62,32)
 if n=='base': view(n,1060,820,[108,-270,218],61,40)
 if n=='module':view(n,1200,900,[75,-215,279],58,52)
 if n=='detail':view(n,1100,534,[0,-70,235],16,48)
 if n=='bottom':view(n,980,820,[62,-174,233],64,32)
