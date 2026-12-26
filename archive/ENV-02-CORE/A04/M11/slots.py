import re
def read_slots(text):
    slots=[]
    def point(command,prev=(0,0)):
        q=list(prev)
        for w,t in re.findall(r'([XY])(-?[\d.]+)',command):
            q['XY'.index(w)]=float(t)-50
        return q
    for line in text.splitlines():
        if 'G85' in line:
            a,b=line.split('G85')
            x=point(a)
            slots.append((x,point(b,x)))
    for a,b in re.findall(r'G0?0\s*([XY][\dXY.\s-]+)\s*M15\s*G0?1\s*([XY][\dXY.\s-]+)\s*M16',text):
        x=point(a)
        slots.append((x,point(b,x)))
    return slots
if __name__=='__main__':
    for src in ('G00X45.6750Y92.6300\nM15\nG01X45.6750Y93.0300\nM16\nG05','G00\nX45.6750Y92.6300\nM15\nG01Y93.0300\nM16\nG05','X45.6750Y92.6300G85X45.6750Y93.0300'):
        print(read_slots(src))

