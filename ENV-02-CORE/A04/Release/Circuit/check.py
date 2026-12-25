"""Run using python -X utf8 check.py with kiutils 1.4.8 installed."""
from pathlib import Path
import csv, json
from collections import defaultdict
from kiutils.schematic import Schematic
root=Path(__file__).resolve().parent
def csvrows(name):
 with (root/name).open(encoding='utf-8-sig') as f:return list(csv.reader(f))[1:]
expected={r[2]+'.'+r[3]:r[5] for r in csvrows('PinMap.csv')}
bom={r:row[3] for row in csvrows('CORE-A0.4-BOM.csv') for r in row[1].split(',')}
assert len(bom)==87 and len(expected)==312
groups={r[0]:set(r[2].split()) for r in csvrows('Netlist.csv')}
for n in groups:assert groups[n]=={k for k,w in expected.items() if w==n}
def compare(source,pads,lines,names,nc,lc):
 assert len(pads)==len(expected) and lc==bom
 adj=defaultdict(set);tag=defaultdict(set)
 for a,b in lines:adj[a].add(b);adj[b].add(a)
 for pt,n in names:tag[pt].add(n)
 result={}
 for key,pt in pads.items():
  if pt in nc:
   assert pt not in adj and pt not in tag;result[key]='NC';continue
  todo=[pt];seen=set();found=set()
  while todo:
   z=todo.pop()
   if z not in seen:
    seen.add(z);found.update(tag[z]);todo.extend(adj[z])
  assert len(found)==1,(key,found)
  result[key]=found.pop()
 assert result==expected,[(k,t,expected.get(k)) for k,t in result.items() if expected.get(k)!=t]
 print(f'{source} PASS  {len(lc)} populated BOM references / {len(pads)} pins / {len(lines)} segments / {len(nc)} NC / {len(set(result.values()))-1} nets')
 return result
s=Schematic.from_file(str(root/'ENV02.kicad_sch'),encoding='utf-8')
def pos(v,x=0,y=0):return round(v.X+x,4),round(v.Y+y,4)
lib={c.entryName:c for c in s.libSymbols}
pads={};lc={}
for c in s.schematicSymbols:
 fields={pr.key:pr.value for pr in c.properties};r=fields['Reference']
 if fields['LCSC']:lc[r]=fields['LCSC']
 for unit in lib[c.entryName].units:
  for pin in unit.pins:pads[r+'.'+pin.number]=pos(c.position,pin.position.X,-pin.position.Y)
res=compare('KiCad',pads,[tuple(pos(a) for a in l.points) for l in s.graphicalItems],[(pos(l.position),l.text) for l in s.labels],{pos(x.position) for x in s.noConnects},lc)
doc=json.loads((root/'ENV02-EasyEDA-Std.json').read_text(encoding='utf8'))
pads={};names=[];nc=set();lines=[];lc={}
for z in doc['shape']:
 a=z.split('~')
 if a[0]=='LIB':
  parts=z.split('#@$');values=parts[0].split('~')[3].split(chr(96));fields=dict(zip(values[::2],values[1::2]))
  ref=next(h.split('~')[12] for h in parts if h.startswith('T~P~'))
  if fields['Supplier Part']:lc[ref]=fields['Supplier Part']
  for h in parts:
   if h.startswith('P~'):
    g=h.split('^^');a=g[0].split('~')
    assert a[3]==g[4].split('~')[4]
    pads[ref+'.'+a[3]]=tuple(map(int,g[1].split('~')))
 elif a[0]=='N':names.append(((int(a[1]),int(a[2])),a[5]))
 elif a[0]=='W':
  x,y,u,v=map(int,a[1].split());lines.append(((x,y),(u,v)))
 elif a[0]=='O':nc.add((int(a[1]),int(a[2])))
compare('EasyEDA Std',pads,lines,names,nc,lc)
for prefix,table in {
'J201':{1:'GND',2:'3V3',3:'TX0_PAD',4:'U0RXD',5:'BOOT',6:'MCU_EN'},
'R205':{1:'U0TXD',2:'TX0_PAD'},
'U201':{1:'GND',2:'3V3',3:'MCU_EN',4:'PDM_CLK_SRC',5:'PDM_RX',7:'SYS_5V_SENSE',9:'RS485_DIR',10:'U1TXD',11:'U1RXD',12:'SENSOR_SDA',13:'MCU_DM',14:'MCU_DP',17:'SENSOR_SCL',18:'IMU_INT1',19:'ENUM_DRV',20:'EXT_EN',21:'EXT_FAULT_N',27:'BOOT',36:'U0RXD',37:'U0TXD',38:'CC2_SENSE',39:'CC1_SENSE',40:'GND',41:'GND'},
'U301':{1:'UV_SET',2:'OV_SET',3:'NC',4:'IN_FLT_N',5:'VBUS_RAW',6:'SYS_5V',7:'DVDT',8:'GND',9:'ILM',10:'NC'},
'U401':{1:'GND',2:'SW',3:'BUCK_IN',4:'FB',5:'BUCK_EN',6:'BST'},
'U801':{1:'EXT_IN',2:'GND',3:'EXT_EN',4:'EXT_FAULT_N',5:'ILIM',6:'EXT_5V'},
'U701':{1:'RS_R',2:'RS485_DIR',3:'RS485_DIR',4:'RS_D',5:'GND',6:'RS485_A',7:'RS485_B',8:'3V3'},
'J301':{'A5':'CC1','B5':'CC2','A6':'USB_DP','B6':'USB_DP','A7':'USB_DM','B7':'USB_DM','A8':'NC','B8':'NC'},
'R317':{1:'USB_DP',2:'MCU_DP'},'R318':{1:'USB_DM',2:'MCU_DM'},'D304':{1:'USB_DP',2:'GND',3:'USB_DM',4:'USB_DM',5:'SYS_5V',6:'USB_DP'},
'MIC61':{1:'MIC_DATA',2:'MIC_LR',3:'GND',4:'MIC_CLK',5:'V_MIC'},
'U51':{1:'NC',2:'V_AHT',3:'SENSOR_SCL',4:'SENSOR_SDA',5:'GND',6:'NC'},
'U52':{1:'SENSOR_SCL',2:'3V3',3:'GND',4:'SENSOR_SDA'},
'U53':{1:'GND',2:'GND',3:'GND',4:'IMU_INT1',5:'3V3',6:'GND',7:'GND',8:'3V3',9:'NC',10:'NC',11:'NC',12:'3V3',13:'SENSOR_SCL',14:'SENSOR_SDA'}
}.items():
 for k,net in table.items():assert res[f'{prefix}.{k}']==net,(prefix,k)
for i,net in enumerate(['EXT_5V','GND','RS485_A','RS485_B','ENUM_OUT'],1):
 assert all(res[k+'.1']==net for k in ('WA'+str(i),'WB'+str(i),'J'+str(700+i)))
print('Pin assignment and harness order PASS. Not a substitute for native ERC or bench validation.')

a={r:row[3] for row in csvrows('PCB-A-BOM.csv') for r in row[1].split(',')}
assert a=={r[2]:r[7] for r in csvrows('PinMap.csv') if r[1]=='PCB-A' and r[8]=='YES'}
assert len(a)==82 and len(set(a.values()))==43
for k in ['R203','R204','D61','SJ201','SJ301','SJ302','SJ701']:assert k not in a
assert len(groups)==56
print('PCB-A PASS  82 SMT positions / 43 distinct order codes. PCB-B: 5 hand-fitted pins.')
