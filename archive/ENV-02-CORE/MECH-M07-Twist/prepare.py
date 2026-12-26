from pathlib import Path
old=Path('../MECH-M06-half')
for f in ('model.py','dimensions.json','stack.py'):
 s=(old/f).read_text('utf-8-sig')
 if f=='model.py':
  s=s[:s.index('# Latch slots')]+s[s.index('lid=lid.cut(rect(0,5'):]
  s=s.replace('if stl and A<20:', 'if False:').replace('concept M06','M07, inherited M06 envelopes')
  s=s[:s.index('# Mating gauge')]+'Z=S+3.5\n'
 if f=='stack.py':
  s=s[:s.index("if __name__")].replace("a=build('A') if not gauge else dict(parts)","a=dict(parts)")
 Path(f).write_text(s,encoding='utf-8')
