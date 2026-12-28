from runpy import run_path

def live():
    for w,A,B in run_path('../support/check.py')['histories'](9):
        l=A[0]
        for p in (1,2):
            s=(p-B[0])%3
            if not s:continue
            W=[s*(b+p*l*a)%3 for a,b in zip(A[1:],B[1:])]
            z=s*l*(W[0]-s*p)+W[0]-l*A[1]
            q=-z*s*l%3
            if not q:continue
            if any((s*l*b)%3 for b in W[1:]):continue
            yield w,p,s,q
if __name__=='__main__':
    paths=list(live())
    print(len(paths))
    for i in range(9,20,2): print(i,len(set(w[:i] for w,*_ in paths)))
