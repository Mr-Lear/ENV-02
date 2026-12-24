from symmetric import *
import math
from itertools import combinations
def check(items):
    bad=[]
    for (k,(s,_,_)),(m,(t,_,_)) in combinations(items.items(),2):
        b,c=s.BoundingBox(),t.BoundingBox()
        if any(getattr(b,i+'max')<=getattr(c,i+'min')+1e-6 or getattr(c,i+'max')<=getattr(b,i+'min')+1e-6 for i in 'xyz'):continue
        v=s.intersect(t).Volume()
        if v>1e-5:bad.append([k,m,v])
    return bad
