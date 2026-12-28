"""Recheck the frozen cuts and the sharp common relative endpoint."""
from collections import Counter
from pathlib import Path
import sys

from rows import head, np, silent
from scan import groups, load
from canon import analyze, ops
from prefix import compare, motion, norm
from exact import last, reduce


def check_short():
    for i in (1,2):
        for n in (8,9,10,11,18,27,40):
            j=i+3
            h=np.array([(k*k+1)%3 if (j+k)%3 else 0 for k in range(n)])
            z,p=reduce(h,i,j)
            piv,_,canon=ops['stabilizer'](i,j,h)
            assert np.array_equal(z,canon) and [k for k,d in piv]==p
            assert motion(h,i,j)==(p[0] if p else n)


def truncate(data,n):
    return {w:(x,s,d,c,e[:n],h[:n]) for w,(x,s,d,c,e,h) in data.items()}


def report(data,m):
    for sign in (1,-1):
        pairs=list(groups(data,m,sign))
        unequal=[p for p in pairs if p[2]]
        print('sign',sign,'same heads',len(unequal),'after shifts',
              sum(a==b for _,_,_,a,b in unequal))


def sharp(data,m,end):
    # Directly compare two canonical prefixes from the latest separation.
    names={729:('1211111121222','1211112121222'),
           2187:('121211212222111','121221212222111'),
           6561:('11121112112121222','11121122112121222')}
    w,z=names[m]
    a,b=data[w],data[z]
    assert a[:2]==b[:2] and (a[3]!=b[3] if m==729 else a[2]!=b[2])
    out=[]
    for x,s,d,c,e,h in (a,b):
        v,l,i,j=norm(e,h,m,end-head((h-head(e)[1]*head(h)[1]*e)%3)[0])
        assert l+len(v)==end and i%2==0
        def normalize_slow():
            return ops['normalize'](e[i-4*m:i-4*m+len(v)].astype(np.int64),
                                    (h-head(e)[1]*head(h)[1]*e)[l:end].astype(np.int64)%3,i,j)
        assert np.array_equal(v,normalize_slow())
        canon,piv=reduce(v,i,j)
        out.append((head(e),head(h),l,canon))
    assert out[0][:3]==out[1][:3]
    left,right=(a[-1] for a in out)
    assert np.array_equal(left[:-1],right[:-1]) and left[-1]!=right[-1]
    print('sharp',w,z,'offsets',a[2],b[2],'last trits',int(left[-1]),int(right[-1]))


def run(folder):
    check_short()
    for length,count,cut in ((13,20,1413),(15,280,3933),(17,1340,12807)):
        m=3**(length//2)
        data=load(folder/(str(length)+'.npz'))
        assert len(data)==count and set(data)=={'0'*z+w for w in silent(length) for z in range(5)}
        assert all(len(e)==len(h)==2*m for *_,e,h in data.values())
        print('units',length,'ties',count,'offsets',sorted(Counter(a[2] for a in data.values()).items()))
        fixed={}
        for row in data.values():
            key=row[:2]+(row[5].tobytes(),)
            value=row[3] if m==729 else row[2]
            fixed.setdefault(key,set()).add(value)
        assert all(len(values)==1 for values in fixed.values())
        print('fixed H conflicts 0')
        if length==13:
            analyze(data,m)
        else:
            print('surplus 729')
            report(truncate(data,m+729),m)
            print('full')
            report(data,m)
        short=truncate(data,cut)
        print('relative cut',cut)
        if m==729:
            analyze(short,m)
        else:
            report(short,m)
            remaining=compare(short,m)
            assert not last(short,m,remaining)
        sharp(data,m,cut)


if __name__=='__main__':
    run(Path(sys.argv[1]))
