"""Check the fifteen-unit depth rule directly at the stop, using integer ghosts."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'orbit5'))
from rows import graph, head, np, silent
from prefix import norm


def probe(word):
    buf = subprocess.check_output([sys.argv[1]], input=f'{word} 13121 2\n'.encode())
    a,b = (np.frombuffer(row,dtype=np.uint8).astype(np.int32)-48 for row in buf.split())
    assert len(a)==len(b)==13122
    x,s,r,_,e,h = graph(a[4374:8748],b[8748:],2187)
    i,t = head(e)
    j,u = head(h)
    assert i==j and -t*u%3==x*s%3
    if i!=2690:
        assert {2350:0,2674:3,2728:9}[i]==r
        return i,r,()
    v,l,_,_ = norm(e,h,2187,271)
    assert l==3662 and (0 if v[162] else 27 if v[270] else 51)==r
    return i,r,tuple((int(k)+l,int(v[k])) for k in np.flatnonzero(v))


if __name__=='__main__':
    words = silent(15)
    assert len(words)==56
    with ThreadPoolExecutor(4) as pool:
        for z in (0,6,13):
            results = Counter(pool.map(probe,('0'*z+w for w in words)))
            print('zeros',z)
            for key,n in sorted(results.items()):
                print(key,n)
