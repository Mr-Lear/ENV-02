from pathlib import Path
s=Path('../MECH-M08-Symmetric/visual.py').read_text('utf-8-sig').replace('from symmetric import *','from flat import *')
s=s[:s.index('    target=vec')]+'''    target=vec((0,0,{'front':15.3,'angle':15,'open':26,'base':16,'module':11,'detail':10,'bottom':15}[name]))
'''+s[s.index('    cam=target'):]
s=s[:s.index('    asm=unit()')]+'''    asm=assembly(False)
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
'''+s[s.index("    print('Rendering'"):s.index('for n in sys.argv'):]
s+="""
for n in sys.argv[1:]:
 if n=='front': view(n,1320,560,[0,-370,0],59,48)
 if n=='angle': view(n,1210,700,[120,-300,83],59,48)
 if n=='open': view(n,980,860,[140,-300,158],62,32)
 if n=='base': view(n,1060,820,[108,-270,218],61,40)
 if n=='module':view(n,1200,900,[75,-215,279],58,52)
 if n=='detail':view(n,1100,534,[0,-70,235],16,48)
 if n=='bottom':view(n,980,820,[62,-174,233],64,32)
"""
Path('visual.py').write_text(s,encoding='utf-8')
