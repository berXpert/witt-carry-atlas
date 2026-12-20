from witt import *
from math import gcd
def grid(n):
    count=0
    longest=(0,None)
    for b in range(1,n+1):
        for a in range(b,5*b+1):
            if gcd(a,b)!=1:continue
            r=Q(a,b)
            s=construct(r)
            longest=max(longest,(len(word(s)),r))
            count+=1
    print('grid',n,count,longest)
def examples():
    with open('examples.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['target','d','e','length','blocks','word'])
        for b in [3,5,7]:
            for a in range(b,5*b+1):
                if gcd(a,b)>1:continue
                r=Q(a,b)
                steps=construct(r)
                z=steps[-1]
                w=word(steps)
                out.writerow([r,z.d,z.e,len(w),' '.join(v.name for v in steps),w])
                if a<2*b:print(r,len(w),' '.join(v.name for v in steps))
if __name__=='__main__':
    examples()
    grid(100)
