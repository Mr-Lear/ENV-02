from stack import *
import json
m=full()
# Check against the delivered assembly (without cable) before assigning mass.
original=cq.importers.importStep('../MECH-M06-half/M06-body.step').val()
assert len(m)==len(original.Solids())==64
v0=sum(s.Volume() for s,_,_ in m.values())
assert abs(original.Volume()-v0)<.1
bom=list(csv.reader((root.parent/'CORE-EVT-A/CORE-A0.2-BOM.csv').read_text(encoding='utf-8-sig').splitlines()))[1:]
print('BOM',len(bom),sum(int(i[6]) for i in bom))
data=[]
def row(label,tag,weights,note,center=None):
    s=m[tag][0] if tag in m else None
    xyz=s.Center().toTuple() if center==None else center
    vol=s.Volume()/1000 if s else 0
    data.append([label,tag,vol,*xyz,*weights,note])
def solid(label,tag,rho,note):
    v=m[tag][0].Volume()/1000
    row(label,tag,[v*r for r in rho],note)
for k in ['01_Base','03_Sleeve','05_Lid','Cover_A','12_B_Support','J301_Edge_mask','Acoustic_path_REF']:
    solid('壳体与塑胶结构',k,[1.05,1.13,1.20],'实心等效，PC+ABS 中值 1.13')
for k in ['02_Rubber_foot','MIC_PCB_gasket','MIC_wall_gasket','04_Optical_window']:
    solid('脚垫、密封及光窗',k,[.9,1.15,1.35],'弹性件和光窗综合假设')
for tag,t,cu in [('10_PCB_A_REF',1.6,[.028,.063,.098]),('11_PCB_B_REF',.6,[.014,.028,.049])]:
    v=m[tag][0].Volume()/1000
    row('两块裸板',tag,[v*(fr+(8.96-fr)*c/t) for fr,c in zip([1.80,1.85,1.90],cu)],'FR4 与保留铜分体积计算，未计孔铜阻焊')
for k in m:
    if k.startswith('Screw_'):
        solid('14 枚螺钉',k,[6.7,7.85,9.2],'简化芯径及头部体积，等效系数包含螺纹和头槽不确定性')
    if k.startswith('J70'):
        row('电子件与装配',k,[.05,.09,.13],'单针估计，不以外廓作为实心铜')
for k,w in [('U201_REF',[1.7,2.3,2.6]),('J301_REF',[.45,.75,1.05]),('L401_REF',[.45,.8,1.1])]:
    row('电子件与装配',k,w,'单件估计，U201 已含屏蔽盖')
row('电子件与装配','Other mounted parts',[.65,1.25,2.1],'余下芯片、传感器及阻容合计，位置暂居中',(0,0,12.6))
row('电子件与装配','Harness',[.4,.7,1.1],'五根短线合计',(0,16,16.5))
row('电子件与装配','Assembly',[.5,1.2,2.5],'全部焊料、胶材及小件预留',(0,0,13.5))
with open('mass.csv','w',encoding='utf-8-sig',newline='') as f:
    wr=csv.writer(f)
    wr.writerow(['类别','实体或估算项','实体体积 cm3（0为合并项）','x mm','y mm','z mm','低 g','中 g','高 g','口径'])
    for d in data:wr.writerow([round(x,5) if type(x)==float else x for x in d])
def total(ds):return [sum(d[i] for d in ds) for i in range(6,9)]
groups={label:total([d for d in data if d[0]==label]) for label in dict.fromkeys(d[0] for d in data)}
groups['合计']=total(data)
for k,v in groups.items():print(k,[round(x,3) for x in v])
def one(k):return next(i for i in data if i[1]==k)
mass=groups['合计'][1]
cx,cy,cz=[sum(d[i]*d[7] for d in data)/mass for i in range(3,6)]
lidg=one('05_Lid')[7]
capg=one('Cover_A')[7]
print('xyz',cx,cy,cz,'lid',lidg,'cap',capg)
# Cylindrical keepout with an optional 304 disk, adhesive and insulating cover.
env=cyl(21,3.2,7.2)
assert env.isValid()
gap={}
for key,(s,c,g) in m.items():
    assert env.intersect(s).Volume()<1e-5,key
    gap[key]=env.distance(s)
print('nearest',sorted(gap.items(),key=lambda x:x[1])[:6])
plate=cyl(20,3.5,6.5)
plate.exportStep('M06-plate-D40x3.step')
env.exportStep('M06-keepout-D42x4.step')
preview=cq.Assembly(name='Optional_ballast')
for k,s,c in [('Base',bottom,'cacfd2'),('Adhesive_ref',cyl(19.8,3.2,3.5),'364451'),('Disk',plate,'c99648'),('Film_ref',cyl(20.2,6.5,6.7),'637a8a')]:
    preview.add(s,name=k,color=cq.Color(*[v/255 for v in bytes.fromhex(c)]))
preview.save('M06-ballast-study.step')
for k in ['M06-plate-D40x3.step','M06-keepout-D42x4.step','M06-ballast-study.step']:
    assert cq.importers.importStep(k).val().isValid()
report=dict(groups=groups,xyz=[cx,cy,cz],lid=lidg,cap=capg,capZ=one('Cover_A')[5],lidZ=one('05_Lid')[5],plate_g=plate.Volume()*.0079,clearance=gap)
Path('result.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
for light in [0,.4]:
    for t in [0,2,3]:
        p=report['plate_g']*t/3
        M=mass+p-lidg*light
        z=(mass*cz+p*(3.5+t/2)-lidg*light*report['lidZ'])/M
        print('scenario',light,t,*[round(i,3) for i in [M,z,.4*M*.00981,M*.00981*38/13.5]])

