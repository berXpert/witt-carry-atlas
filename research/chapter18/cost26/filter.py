from runpy import run_path
from itertools import product

step=run_path('../support/check.py')['step']
def live():
    def visit(w,A,B):
        if len(w)<23:
            for p,q in product((1,2),repeat=2):
                yield from visit(w+str(p)+str(q),*step(A,B,p,q))
            return
        l=A[0]
        for p in (1,2):
            s=(p-B[0])%3
            if not s:continue
            v=s*(B[1]+p*l*A[1])%3
            z=s*l*(v-s*p)+v-l*A[1]
            q=-z*s*l%3
            if not q:continue
            if any((b+p*l*a)%3 for a,b in zip(A[2:],B[2:])):continue
            yield w,p,s,q
    for i in (1,2):
        yield from visit(str(i),(3-i,),(i,))

if __name__=='__main__':
    for w,p,s,q in live():
        print(int(w[:11].translate(str.maketrans('12','01')),2),w[11:],p,s,q)
