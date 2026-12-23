"""Separate raw coefficient evaluations. No forecast is used by the tracker."""
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import sys

def read(path, n):
    data = path.read_bytes()
    print(path.name, sha256(data).hexdigest())
    rows = data.splitlines()
    assert len(rows)==3 and all(len(v)==n and not v.strip(b'012') for v in rows)
    return rows

def powers(r):
    while r:
        yield r
        r //= 3

def word(h,early):
    return '1'*(6*h-1)+('2'+'1'*9 if early else '1'*6+'2'+'1'*3)+'2'

def track(h, rows, early):
    j0 = 3*h
    # Actual signs from the fork onward, including the final digit.
    x = [1 if c=='1' else -1 for c in word(h,early)[6*h-1::2]]
    mu = [0 if early else 1]
    for z in x[1:]:
        mu.append((mu[-1]-z+1)%3-1)
    s = 3**(j0-1)
    odd, neg, pos = rows
    y = neg if early else pos

    @lru_cache(None)
    def get(i,d):
        # P and U of pair j0+i at normalized index 3^i*s+d.
        if not i:
            assert -s <= d <= s
            return odd[s+d]-48, y[s+d]-48
        r = s*3**(i-1)
        assert -r <= d <= r, (h,early,i,d,r)
        a,b = get(i-1,d//3) if d%3==0 else (0,0)
        z,m = x[i-1],mu[i-1]
        if d == -r:
            mix = z-m*m
        elif i==1 and early and d==r:
            mix = get(0,r)[0]+get(0,-r//3)[0]-get(0,0)[1]**2
        elif (m==-1 and d>=0) or d==r:
            # W = U - m P^2. At a negative boundary W is the old cube
            # plus its correction. The positive tie uses the sibling.
            assert z==1 and m in (1,-1)
            def w(e):
                if m==1:
                    assert i==1 and not early
                    return neg[s+e]-48
                assert i>=2 and mu[i-2]==0
                return (get(i-2,e//3)[1] if e%3==0 else 0) - (e==r)
            mix = m*w(d)
            if d==r:
                mix += m*sum(get(i-1,-k)[0]*w(k) for k in powers(r//3))
                mix += m*get(i-1,0)[0]*w(0)-w(0)**2
        else:
            assert -r < d <= r//3
            p,u = get(i-1,d)
            mix = -z*p+m*u
            if d==r//3:
                mix -= get(i-1,-r//3)[1]**2
        pnext = (a+mix-(d==r))%3
        square = pnext + (get(i,-r)[0]**2 if d==r else 0)
        unext = (b+(m**4 if d==r else 0)-x[i]*square)%3
        return pnext, unext
    return get

def direct(ghost,word,cap):
    data=check_output([ghost,word,'0',str(cap)])
    assert len(data)==cap+2 and data[-1:]==b'\n'
    return data[:-1]

def run(folder,ghost,full):
    for h in range(1,6):
        r = 3**(3*h-1)
        if h==1:
            rows = [direct(ghost,w,(a+2)*r)[a*r:] for w,a in
                    [('11111',2),('111112',4),('111111',4)]]
        else:
            rows = read(folder/f'seed{h}',2*r+1)
            if h<=3 or (full and h==4):
                for v,w,a in zip(rows,['1'*(6*h-1),'1'*(6*h-1)+'2','1'*(6*h)],[2,4,4]):
                    assert direct(ghost,w,(a+2)*r)==b'0'*(a*r)+v
        differences = []
        for early in [True,False]:
            get = track(h,rows,early)
            w = word(h,early)
            assert len(w)==6*h+10 and w.count('2')==2 and w[::2]=='1'*(3*h+5)
            target = 5*243*r+9*r
            values = [get(5,k)[1] for k in powers(9*r)]
            print('word',w,'degree',target,'descending shifts', ''.join(map(str,values)))
            if h<=2 or (full and h==3):
                data=direct(ghost,w,target)
                assert values==[data[5*243*r+k]-48 for k in powers(9*r)]
            differences.append(values)
        print('difference',''.join(str((a-b)%3) for a,b in zip(*differences[::-1])))
        print('negative sibling samples',''.join(chr(rows[1][r+k]) for k in powers(r)))

if __name__=='__main__':
    run(Path(sys.argv[1]),sys.argv[2],'--full' in sys.argv)
