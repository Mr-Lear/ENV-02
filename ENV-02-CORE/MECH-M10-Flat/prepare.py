from pathlib import Path
import json
def old(k):return (Path('../MECH-M08-Symmetric')/k).read_text('utf-8-sig')
def put(k,s):Path(k).write_text(s,encoding='utf-8')
d=json.loads(old('dimensions.json'))
d.update(seat_z=26.5,seat_to_B=5.16)
put('dimensions.json',json.dumps(d,indent=2))
s=old('model.py').replace('M07, inherited M06','M10, inherited M06').replace('T=S-8.5','T=19.5').replace('B<K<S','B<S<K').replace('ring(39,34,0,1)','cyl(47.25,0,1)')
s=s[:s.index('lid=lid.cut(cyl(18')]+s[s.index('lid=lid.cut(rect(0,0,28.6'):]
s=s.replace('pins,1.25,B-.1,S+1','pins,1.16,B-.1,B+3.93').replace('lid=lid.cut(rect(0,5','lid=holes(lid,pins,.72,B+3.9,S+.2)\nlid=lid.cut(rect(0,5')
s=s.replace('cyl(.45,B+3.65,B+length,x)','cyl(.45,B+3.65,B+length-.45,x),cq.Solid.makeSphere(.45,(x,0,B+length-.45),angleDegrees1=-90)')
put('model.py',s)
put('stack.py',old('stack.py').replace('M06 assembly','M10 assembly'))
s=old('foundation.py')
put('basis.py',s[:s.index('# Angles CCW')]+s[s.index('def export'):])
s=old('verify.py')
put('pairs.py',s[:s.index('r={')].replace('from symmetric','from basis'))
