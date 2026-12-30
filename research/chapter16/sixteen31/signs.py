"""Recover the delayed sign of every length-14 parent without building atlas14."""
from collections import Counter
from pathlib import Path
import sys

sys.path[:0] = ['research/chapter16/census13', 'exploration']
from flags import word
from two_units import first, ghosts


def opposite(n):
    p = [0]
    for _ in range(n):
        p = [3*x+b for x in p for b in (0,2,1)]
    return p


def main(directory, jets, boundary, exe):
    # Store parent signs in a dense array. Index 0**14 is not a tie.
    signs = bytearray(3**14)
    high = bytearray(3**14)
    classes = Counter()
    sample = {}

    def record(index, sign, depth, kind):
        assert signs[index]==0 and sign in (1,2)
        signs[index]=sign
        high[index]=kind=='generated'
        classes[kind,sign]+=1
        key = (kind,sign)
        # First and last modest-depth representatives with a nonzero initial digit.
        if index>=3**13 and depth<=180:
            sample[key,'first'] = min(sample.get((key,'first'),(index,depth)),(index,depth))
            sample[key,'last'] = max(sample.get((key,'last'),(index,depth)),(index,depth))

    with jets.open() as f:
        for line in f:
            if not line.startswith('ordinary '):
                continue
            _,_,_,i,x,h,A,_ = line.split()
            if 2*int(h)==3*int(x):
                for a in (1,2):
                    record(3*int(i)+a,int(A[0]),int(h),'two units')

    heads = {}
    with boundary.open() as f:
        for line in f:
            if line.startswith('12 boundary '):
                _,_,i,_,_,_,B = line.split()
                heads[int(i)]=int(B[0])
    assert len(heads)==7236
    with (directory/'atlas12').open() as f:
        for i,row in enumerate(f):
            d,e,_,_ = map(int,row.split())
            if 3*e<4*d:
                continue
            if 3*e==4*d:
                a=heads.pop(i)
                record(9*i+a,3-a,2*d,'boundary')
            else:
                kind='generated' if i%3 and e==2*d else 'other zero'
                for a in (1,2):
                    record(9*i+a,a,2*d,kind)
    assert not heads and sum(classes.values())==1429838 and sum(high)==314060

    # Split the index into two halves for digitwise negation.
    neg=opposite(7)
    count=0
    for i,b in enumerate(signs):
        if not b:
            continue
        top,tail=divmod(i,3**7)
        j=neg[top]*3**7+neg[tail]
        assert b+signs[j]==3 and high[i]==high[j]
        count+=i<j
    print('parent signs',*sorted(classes.items()))
    print('opposite sign and same high status on negated pairs',count)

    def order(s,cap):
        (v,),=ghosts(exe,[(s,cap-1,1)])
        return first(v)[0]

    def endpoints(s,r,b):
        assert order(s,r+1)==r
        assert order(s+str(3-b),2*r+1)==2*r < order(s+str(b),8*r)
        return order(s+'0'+str(3-b)*2,8*r),order(s+'0'+str(b)*2+'0',8*r)

    mismatches=0
    assert len(sample)==16 and len(set(sample.values()))==16
    for i,r in sorted(sample.values()):
        u=word(14,i)
        b=signs[i]
        f,g=endpoints(u,r,b)
        left=endpoints(u+'0'+str(3-b),2*r,3-b)
        right=endpoints(u+'0'+str(b),2*r,b)
        assert left==(8*r+f,14*r) and right==(14*r,8*r+g)
        assert (left[0]!=right[1])==bool(high[i])
        mismatches+=left[0]!=right[1]
    print('direct parent controls',len(sample),'child stems',2*len(sample),'unequal flips',mismatches)


if __name__=='__main__':
    if not __debug__ or len(sys.argv)!=5:
        raise SystemExit('Use python3 -B signs.py ATLAS JETS13 SURVEY GHOST with assertions')
    main(*map(Path,sys.argv[1:4]),sys.argv[4])
