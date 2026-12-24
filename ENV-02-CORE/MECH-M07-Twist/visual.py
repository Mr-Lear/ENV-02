from twist import *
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
    target=vec((0,0,{'explode':49,'flat':24,'bottom':29,'capbottom':29,'lid':18,'assembled':20}[name]))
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
    asm=stack7(name!='lid')
    if name=='lid':
        asm.pop('Cap')
    for tag,(s,c,g) in asm.items():
        if tag=='Ring':
            if name=='explode':s=rot(s,20).translate((0,0,34))
            if name=='flat':s=rot(s,20).translate((0,0,15))
        if name=='explode':
            if tag=='Core' or tag.startswith('Pad'): s=s.translate((0,0,15))
            if tag=='Gauge':s=s.translate((0,0,59))
        if name=='flat' and tag in ['Core','Gauge','Pad0','Pad1','Pad2','Pad3','Pad4']:continue
        if tag in ['03_Sleeve','05_Lid']:c='e5e1d7'
        if tag=='04_Optical_window':c='203338'
        if tag=='Ring':c='1e807a'
        if tag=='Core':c='c3c9cd'
        if tag.startswith('ball'):c='f3bb54'
        if name=='bottom':
            if tag!='Ring':continue
            s=collar.rotate((0,0,29),(1,0,29),180)
        if name=='capbottom':
            if tag!='Ring':continue
            s=cap.rotate((0,0,29),(1,0,29),180)
        scene[tag]=mesh(s,finish(c,.4 if c in (silver,gold) else .12,.36))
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

for name in sys.argv[1:]:
    if name=='explode':view(name,930,1170,[136,-305,170],64,32)
    if name=='lid':view(name,1020,882,[88,-225,290],59,32)
    if name=='flat':view(name,1050,875,[155,-260,130],60,32)
    if name=='assembled':view(name,1140,700,[140,-310,100],61,32)
    if name in ('bottom','capbottom'):view(name,1060,768,[150,-250,214],61,32)
