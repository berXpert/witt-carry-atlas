"""Check each face of the joint precision rectangle."""
import numpy as np
from scan import head, pairs, filtration, ghosts, graph, trits, run


def power(u,i):
    n = len(u)
    v = np.zeros(n,dtype=np.int32)
    v[0] = 1
    while i:
        if i%2:
            v = np.convolve(v,u)[:n]%3
        u = np.convolve(u,u)[:n]%3
        i //= 2
    return v


def substitute(p,base,unit):
    # Horner evaluation of sum p_i t^i U^(base+i).
    n = len(p)
    u = np.zeros(n,dtype=np.int32)
    u[:len(unit)] = unit
    v = np.zeros(n,dtype=np.int32)
    for a in reversed(p):
        v[1:] = np.convolve(u,v)[:n-1]%3
        v[0] = a
    v = np.convolve(v,power(u,base))[:n]%3
    v[::3]=0
    return trits(v)


def align(p,q,base):
    # Triangular solution. Fix zero at every free stabilizer slot.
    i,a = head(p)
    assert head(q)==(i,a)
    n = len(p)-i
    u = np.zeros(n,dtype=np.int32)
    u[0] = 1
    for d in range(1,n):
        if (i+d)%3:
            u[d] = (q[i+d]-evaluate(p[i:i+d+1],base+i,u[:d+1]))*a*i%3
    assert substitute(p,base,u)==q
    return u


def evaluate(p,base,u):
    # Coefficient of relative degree len(p)-1 before projection.
    v = power(u,base)
    total = 0
    for k,a in enumerate(p):
        total += int(a)*int(v[len(p)-1-k])
        if k+1<len(p):
            v = np.convolve(v,u)[:len(p)-k-1]%3
    return total


tests = {9:(14,'21121','21221'),27:(53,'1221121','1221122'),
         81:(160,'211122122','212212212'),243:(479,'21212221221','22211122211')}


def check(all_data):
    for word,offset in [('12111222122',428),('12121212212',422)]:
        sig = filtration(all_data[243][word],243)
        assert sig[:6]==(2,1,(296,2),(296,2),(2430,486,(404,1)),(2538,431,(offset,1)))
        print('shortened cut',word,sig[:6])
    for m,(end,v,w) in tests.items():
        data = all_data[m]
        def short(r):
            return filtration((*r[:3],r[3][:end+1],r[4][:end+1],r[5]),m)
        assert not pairs(data,short)
        a,b = data[v],data[w]
        assert a[:2]==b[:2] and a[2]!=b[2]
        for word,A,B in ghosts([v,w],6*m-1):
            assert graph(A[2*m:],B[4*m:],m)==data[word]
        print(m,v,w,'depths',a[2],b[2],'sharp exclusive',4*m+end+1,14*m+end+1)
        for i,j in ((3,4),(4,3)):
            u = align(a[i],b[i],(4 if i==3 else 14)*m)
            out = substitute(a[j],(4 if j==3 else 14)*m,u)
            first = next(k for k,(l,r) in enumerate(zip(out,b[j])) if l!=r)
            assert first==end
            print('align','E' if i==3 else 'H','other first difference',first,
                  'f/t',''.join(map(str,u)))
        if m==27:
            u = list(map(int,'20021001020000020022'))
            assert all(substitute(a[i],base,u)==b[i] for i,base in ((3,108),(4,378)))
            print('D3 negative alignment verified')


if __name__=='__main__':
    check(run())
