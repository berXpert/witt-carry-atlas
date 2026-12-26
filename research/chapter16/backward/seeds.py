"""Check corrected auxiliary precision through degree 21."""
from pathlib import Path
import sys
import subprocess
from tempfile import TemporaryDirectory


def certify(chapter):
    sys.path.insert(0,str(chapter/'forecast'))
    from generate import build
    # Scan rows start at degree two, so use only words with order >=2.
    with TemporaryDirectory() as tmp:
        build(chapter/'ancestry/scan.cpp',Path(tmp))
        rows = {n: subprocess.check_output([str(Path(tmp)/'rows'),str(n)]).splitlines()
                for n in range(3,7)}

    def poly(s):
        p = list(map(int,rows[len(s)][int(s,3)][:20].decode()))
        return [0,0]+p

    def mul(a,b):
        return [sum(a[i]*b[k-i] for i in range(k+1))%3 for k in range(22)]

    for s in ('102','201','0102','0201'):
        a,x,y = map(poly,(s,s+'0',s+'00'))
        b = [(j-i)%3 for i,j in zip(a,x)]
        abx = mul(mul(a,b),x)
        a2 = mul(a,a)
        a3 = mul(a2,a)
        a5 = mul(a3,a2)
        assert all((y[i]-x[i]+abx[i]-a3[i]+a5[i])%3==0 for i in range(22))
        print(s,'pass')


if __name__ == '__main__':
    certify(Path(__file__).resolve().parents[1])
