from pathlib import Path
from runpy import run_path
from itertools import product
import gc
import sys

trip=run_path(str(Path(__file__).resolve().parents[1]/"tripling/check.py"))
arc=trip["arc"]
order=trip["order"]
N=int(sys.argv[1])
assert N>=1242 and __debug__
for head in product("12",repeat=6):
    pair=arc["ghost_reader"](N)
    for tail in product("12",repeat=5):
        w="".join(head+tail)
        a,b=pair(w)
        if (order(a),order(b))!=(486,972):
            continue
        x,y=pair(w[:-1])
        s=b[972]
        assert (order(x),order(y))==(324,486)
        assert s==x[324] and (y[648]-a[648])%3==int(w[-1])
        g=[s*c%3 for c in a[486:729]]
        e=[(s*r-q)%3 for r,q in zip(b[972:],arc["power"](a,2,3)[972:])]
        assert all(i in trip["slots"] for i,c in enumerate(g) if c)
        assert all(i in trip["slots"][1:] for i,c in enumerate(e[:243]) if c)
        print(w,s,*[g[i] for i in trip["slots"]],s*y[648]%3,"".join(map(str,e[162:])))
    del pair
    gc.collect()
