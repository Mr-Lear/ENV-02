from pathlib import Path
r=Path('../MECH-M06-half/render.py').read_text('utf-8-sig')
r=r[:r.index("    if name=='front'")]+'''    asm=stack7(name!='lid')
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
'''+r[r.index("    print('Rendering'"):r.index("if __name__")]
r=r.replace('from wire import *','from twist import *').replace('target=vec((0,0,16.25)) if name!="low" else vec((0,51,15.5))',"target=vec((0,0,{'explode':49,'flat':24,'bottom':29,'capbottom':29,'lid':18,'assembled':20}[name]))")
r+="""
for name in sys.argv[1:]:
    if name=='explode':view(name,930,1170,[136,-305,170],64,32)
    if name=='lid':view(name,1020,882,[88,-225,290],59,32)
    if name=='flat':view(name,1050,875,[155,-260,130],60,32)
    if name=='assembled':view(name,1140,700,[140,-310,100],61,32)
    if name in ('bottom','capbottom'):view(name,1060,768,[150,-250,214],61,32)
"""
Path('visual.py').write_text(r,encoding='utf8')
