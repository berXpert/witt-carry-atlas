from summarize import load,neg
from collections import Counter
import subprocess,sys
def measure(words,exe):
    answer={}
    cap=2048
    while words:
        proc=subprocess.run([exe,str(len(words[0])),str(cap)],input='\n'.join(words),text=True,capture_output=True)
        if proc.returncode==0:
            for l in proc.stdout.splitlines():
                w,*v=l.split()
                answer[w]=tuple(map(int,v))
            assert set(answer)==set(words)
            return answer
        cap*=2
        assert cap<=8192,proc.stderr
def check(folder,exe):
    for n in [7,9,11,12]:
        t=dict(load(folder,n))
        roots=[w for w in t if w<neg(w) and t[w][2]!=t[w][3] and t[w][2:]!=t[neg(w)][2:][::-1]]
        assert all(w.startswith('122') for w in roots)
        for k in (1,2,3):
            words=['0'*k+u for w in roots for u in (w,neg(w))]
            p=measure(words,exe)
            counts=Counter()
            for w in roots:
                a,b=t[w][2:],t[neg(w)][2:][::-1]
                x,y=p['0'*k+w][2:],p['0'*k+neg(w)][2:][::-1]
                assert x[0]!=x[1] and x==y
                counts['different' if x!=y else 'first' if x==a else 'second' if x==b else 'other']+=1
            print(n,k,len(roots),sorted(counts.items()),flush=True)
if __name__=='__main__':
    check(*sys.argv[1:])
