from twist import *
import base64,numpy as np
def b64(data):return base64.b64encode(data.tobytes()).decode()
def triangulate(name,shape,color):
    v,f=shape.tessellate(.03,.10)
    v=np.array([i.toTuple() for i in v])
    f=np.array(f,dtype=np.uint32)
    q=v[f];n=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0])
    n/=np.maximum(1e-12,np.linalg.norm(n,axis=1)[:,None])
    normals=np.zeros_like(v)
    for i in range(3):np.add.at(normals,f[:,i],n)
    normals/=np.maximum(1e-12,np.linalg.norm(normals,axis=1)[:,None])
    return [name,color,b64(np.rint(v*400).astype('<i2')),b64(np.rint(normals*127).astype('i1')),b64(f)]
d=stack7()
meshes=[]
for name,(s,c,g) in d.items():
    if g in (9,4,5) and not name.startswith('J70'):continue
    if name.startswith(('TP','W','U','L','RF','Acoustic','10_PCB','11_PCB','J301')):continue
    if name.startswith('ball'):c='ed9329'
    if name=='Ring':c='218f86'
    if name=='Gauge':c='ebe8de'
    if name=='Core':c='979fa5'
    if name=='05_Lid':c='ede8df'
    if name=='04_Optical_window':c='243338'
    meshes.append(triangulate(name,s,c))
for name,s,c in [('Cap',cap,'bac3c8'),('Index',anglebox(-90,47.93,.15,.85,29.12,32.43),'ff9815'),('Closed',anglebox(-90,47.93,.15,.8,26,28.55),'117367'),('Open',anglebox(-70,47.93,.15,.8,26,28.55),'c38232')]:
    meshes.append(triangulate(name,s,c))
for i,s in enumerate(ears):
    meshes.append(triangulate('Ear'+str(i),s,'eba048'))
Path('geo.json').write_text(json.dumps(meshes))
print([m[0] for m in meshes])
