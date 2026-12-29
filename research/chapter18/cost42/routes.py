from pathlib import Path
from runpy import run_path
from collections import Counter
lib=run_path('../cost33/forms.py')
cached,row=lib['cached'],lib['row']
def paths():
    for line in Path('../cost41/pending.txt').read_text().splitlines():
        w,s,k,*_=line.split()
        u=tuple(int(s)*int(x)%3 for x in w)
        yield w,int(s),int(k),u

def routes(u):
    stages=tuple((*u[i:i+2],row(u[:i+2])[1][0]) for i in range(15,len(u),2))
    for i in range(len(stages)+1):
        for side,f in enumerate(cached(stages[i:],0,3-u[0],2,0,())):
            for j,m in enumerate(f.x):
                if m:yield i,side,j,m
if __name__=='__main__':
    hist=Counter()
    for w,s,k,u in paths():
        hist[k,tuple((i,x,j,3*k//3**j,729*3**(i-1+x)) for i,x,j,m in routes(u)
                     if i>=2 and (i==2 and 3*k//3**j>=1 or 729*3**(i-1+x+j)<=3*k))]+=1
    print(hist)
