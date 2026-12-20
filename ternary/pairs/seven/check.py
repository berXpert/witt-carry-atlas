from series import series
import csv
from math import prod
from functools import lru_cache
@lru_cache(None)
def verify(w,d):
    v=series(w,d)
    assert not any(v[:d]) and v[d],(w,d,next((k for k,a in enumerate(v) if a),None))
    return v[d]
if __name__=='__main__':
    count=0
    for s,d,w,kind in list(csv.reader(open('spectrum.csv')))[1:]:
        assert ''.join(str(len(a)) for a in w.split('0') if a)==s
        assert prod((2 if int(i)%2 else 4)*3**((int(i)-1)//2) for i in s)<=144
        verify(w,int(d))
        count+=1
    print('All',count,'shape-order witnesses verified by integer ghost equations.')
