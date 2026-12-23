"""Check raw scalar endpoints and transitions on all short sign patterns."""
from functools import lru_cache
from itertools import product
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
import sys


def endpoints():
    checked = 0
    for k in range(1,16):
        n, p = 3**k, 3**(k//2)
        top = 6*p if k%2 else 10*p//3
        low = high = 1
        for i in range(1,top+1):
            low, a = divmod(low*(n+1-i),i)
            high, b = divmod(high*(3*n+1-i),i)
            assert not a and not b
            for unit in (-1,1):
                x = (high-3*low)*(unit if i%2==0 else 1)
                # Work with 3 D_k, modulo 9, to keep the divided endpoint.
                if k%2:
                    coeff = {4*p:-3*unit,5*p:-3,6*p:unit}.get(i,0)
                else:
                    coeff = {2*p:3*unit,3*p:0 if k==2 else -3,top:-3*unit}.get(i,0)
                assert (x-n*coeff)%(9*n)==0, (k,i,unit)
                checked += 1
    print('Inclusive scalar coefficients',checked)


def raw_endpoints(ghost):
    @lru_cache(None)
    def trits(w):
        r = 3**((len(w)-1)//2)
        cap = (4 if len(w)%2 else 6)*r
        data = check_output([ghost,w,'0',str(cap)])
        assert len(data)==cap+2 and data[-1:]==b'\n'
        return [x-48 for x in data[:-1]]

    def power(a,k,stride):
        # Coefficient of a(t) a(t^stride), thanks to cubing in F_3.
        return sum(x*a[k-stride*i] for i,x in enumerate(a) if 0 <= k-stride*i < len(a))

    tests = 0
    for j in range(3,7):
        r = 3**(j-1)
        for digits in product('12',repeat=j):
            w = ''.join('1'+x for x in digits)
            odd = even = 0
            for i,c in enumerate(digits,1):
                x = 1 if c=='1' else -1
                X,Y = trits(w[:2*i-1]),trits(w[:2*i])
                s = 3**(i-1)
                even -= x*power(X,6*s,1)
                if i<j:
                    odd += x*power(X,10*s,3)-power(Y,10*s,1)
                    even += power(Y,18*s,3)
            assert (X[10*r//3]-odd)%3 == (2-j)%3
            assert (Y[6*r]-even)%3 == (2-j)%3
            tests += 2
    print('Unrolled endpoint residuals',tests)


def controls(ghost, rows, folder):
    terms = 0
    for start in range(3,6):
        r = 3**(start-1)
        count = 0
        for digits in product('12',repeat=start+1):
            word = ''.join('1'+x for x in digits)
            def direct(w,cap):
                data = check_output([ghost,w,'0',str(cap)])
                assert len(data)==cap+2 and data[-1:]==b'\n'
                return data[:-1]
            X, Y = folder/'odd', folder/'even'
            X.write_bytes(direct(word[:-3],6*r))
            Y.write_bytes(direct(word[:-2],8*r))
            for suffix, w, head in [(['--odd'],word[:-1],6*r),([],word,12*r)]:
                got = check_output([rows,word,str(start),X,Y,str(3*r),*suffix])
                full = direct(w,head+6*r)
                assert b'0'*head + got == full+b'\n', (word,suffix)
                terms += len(full)
            count += 1
        print('Transitions at j',start,'sign patterns',count)
    print('Raw coordinate positions',terms)


if __name__=='__main__':
    endpoints()
    raw_endpoints(sys.argv[1])
    with TemporaryDirectory() as tmp:
        controls(*sys.argv[1:],Path(tmp))
