from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'orbit5'))
from rows import np, silent, Counter
from exact import reduce
from functools import lru_cache

def vector(i,v):
    n={7046:1387,7054:1379,8036:757,8074:1159}[i]
    a=np.zeros(n,dtype=np.int32)
    a[0]=int(v[0])
    for item in v[1:]:
        k,b=map(int,item.split(':'))
        a[k]=b
    return a

@lru_cache(None)
def key(i,v):
    if not v:return b''
    j=i+(4374 if i<8000 else 2916)
    b,_=reduce(vector(i,v),4*6561+i,14*6561+j)
    b[1::2]=b[1::2]*int(next((z for z in b[1::2] if z),1))%3
    return bytes(b.astype(np.uint8))


def decode(i,t,sx,z):
    if i==7046:
        if sx==2:
            return 0
        return 243 if z[1368] or z[1386] else 459
    if i==7054:
        return 162 if z[1363] else 243
    if i==8036:
        return 27 if z[702] or z[756] else 45
    if i==8074:
        return 81 if z[900] or (t==1 and not z[1158]) else 153
    return {6742:9,7048:27,7052:162,8026:9,8186:27,8188:27}[i]


def check(path):
    words=silent(17)
    assert len(words)==268
    seen=set()
    hist=Counter()
    sharp={}
    with open(path) as f:
        for k,line in enumerate(f):
            w,r,i,t,sx,*v=line.split()
            assert w==words[k%268]
            i,t,sx=map(int,(i,t,sx))
            b=key(i,tuple(v))
            assert decode(i,t,sx,b)==int(r),(w,k//268,r,i)
            seen.add((i,t,sx,b))
            hist[i,int(r)]+=1
            if k<268 and w in ('11121112112121222','11121122112121222'):
                sharp[w]=(t,sx,b)
    assert k+1==968*268
    a,b=sharp.values()
    assert a[:2]==b[:2] and a[2][:-1]==b[2][:-1] and a[2][-1]!=b[2][-1]
    print('histories',k+1,'distinct signatures',len(seen))
    for pair,count in sorted(hist.items()):
        print(*pair,count)
    print('sharp pair at 12806',*sharp,a[2][-1],b[2][-1])


if __name__=='__main__':
    check(sys.argv[1])
