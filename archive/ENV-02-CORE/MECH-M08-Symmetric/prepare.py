from pathlib import Path
d=Path('../MECH-M07-Twist')
for f in ['model.py','stack.py','dimensions.json']:
 Path(f).write_text((d/f).read_text('utf-8-sig'),encoding='utf-8')
s=(d/'twist.py').read_text('utf-8-sig')
s=s[:s.index('def ball')].replace('track=41\n','')+s[s.index('def export'):s.index("if __name__")]
Path('foundation.py').write_text(s,encoding='utf-8')
s=(d/'visual.py').read_text('utf-8-sig')
s=s[:s.index('    asm=stack7')]+'''    asm=unit()
    if name=='base':asm.pop('Cap')
    for tag,(sh,c,g) in asm.items():
        if tag=='Cap' and name=='open':
            sh=rot(sh,20).translate((0,0,26))
        if name=='underside':
            if tag!='Cap':continue
            sh=cap.rotate((0,0,29),(1,0,29),180).translate((0,0,-23))
        if tag in ('01_Base','Cap'):c='aeb9be'
        if tag in ('03_Sleeve','05_Lid'):c='eeeae3'
        if tag=='04_Optical_window':c='202e34'
        scene[tag]=mesh(sh,finish(c,.48 if tag in ['Cap','01_Base'] else .07,.33))
'''+s[s.index("    print('Rendering'"):s.index("for name in sys.argv[1:]")]
s=s.replace('from twist import *','from symmetric import *')
s=s[:s.index('    target=vec')]+'''    target=vec((0,0,{'front':16.6,'angle':16.6,'open':30,'base':18,'underside':6}[name]))
'''+s[s.index('    cam=target'):]
s+="""
for n in sys.argv[1:]:
 if n=='front': view(n,1450,628,[0,-380,0],59,64)
 if n=='angle': view(n,1210,724,[124,-300,91],60,48)
 if n=='open': view(n,1070,1000,[140,-300,172],60,48)
 if n=='base': view(n,1020,870,[138,-280,304],60,40)
 if n=='underside':view(n,1020,870,[110,-240,336],60,40)
"""
Path('visual.py').write_text(s,encoding='utf-8')
