from pathlib import Path
import csv, json
s=Path('build.py').read_text('utf8')
s=s[:s.index("if not file.exists():")]+"assert file.is_file(),file\n"+s[s.index("parts={};"):];s=s.replace('SJ301、SJ201 为常闭铜桥。断开 SJ201 后测降压输出。','SJ301、SJ201 装配时焊通。断开 SJ201 后测降压输出。').replace('SJ701 默认闭合','SJ701 装配时焊通').replace('U801 选高有效','SJ302 装配时焊通。U801 选高有效').replace("'CLOSED'","'BRIDGE'").replace('draw((-10,0),(10,0))','draw((-10,0),(6,-8))')
s=s.replace('# Four regions','# Five regions')
if "csvout('PCB-A-BOM.csv'" not in s:
 s += """
# BOM for PCB-A assembly only. Keep the spring contacts on PCB-B separate.
with file.open(encoding='utf-8-sig') as f: populated=list(csv.reader(f))[1:]
assert all(len(set(row[1].split(',')))==int(row[6]) and int(row[6])*2==int(row[7]) and int(row[6])*100==int(row[8]) for row in populated)
jlc=[['Comment','Designator','Footprint','LCSC Part #']]+[[r[2],r[1],r[4].split('-侧视')[0].split('-底进声')[0],r[3]] for r in populated if r[0]=='PCB-A']
assert len(jlc)==44 and {r for row in jlc[1:] for r in row[1].split(',')}=={r for r,c in parts.items() if c[3]=='PCB-A'}
csvout('PCB-A-BOM.csv',jlc)
"""
Path('build.py').write_text(s,encoding='utf8')
s=Path('check.py').read_text('utf8')
if '82 SMT' not in s:
 s+="""
a={r:row[3] for row in csvrows('PCB-A-BOM.csv') for r in row[1].split(',')}
assert a=={r[2]:r[7] for r in csvrows('PinMap.csv') if r[1]=='PCB-A' and r[8]=='YES'}
assert len(a)==82 and len(set(a.values()))==43
for k in ['R203','R204','D61','SJ201','SJ301','SJ302','SJ701']:assert k not in a
assert len(groups)==56
print('PCB-A PASS  82 SMT positions / 43 distinct order codes. PCB-B: 5 hand-fitted pins.')
"""
Path('check.py').write_text(s,encoding='utf8')
