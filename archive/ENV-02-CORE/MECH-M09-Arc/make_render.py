from pathlib import Path
s=Path('../MECH-M08-Symmetric/visual.py').read_text(encoding='utf-8-sig').replace('from symmetric import *','from interlock import *')
s=s[:s.index('    target=vec')]+'''    target=vec((0,0,{'contact':11,'deck':17,'macro':12,'whole':19}[name]))
'''+s[s.index('    cam=target'):]
s=s[:s.index('    asm=unit()')]+'''    asm=powered()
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
'''+s[s.index("    print('Rendering'"):s.index('for n in sys.argv'):]
s+="""
for n in sys.argv[1:]:
 if n=='contact':view(n,1020,810,[58,-210,270],59,44)
 if n=='macro':view(n,1120,746,[0,-125,340],21,52)
 if n=='deck':view(n,1060,810,[42,-190,246],63,42)
"""
Path('show.py').write_text(s,encoding='utf-8')
