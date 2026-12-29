"""First returns to either silent sign from the positive silent state."""
from collections import Counter

counts=Counter()
short={}
def search(N,D,w,limit):
    if len(w)==2*limit:return
    for p in (1,2):
        A=[(x+p*y)%3 for x,y in zip(N,D)]
        s=-A[0]%3
        for q in (1,2):
            B=[(y+p*u+q*s*v)%3 for y,u,v in zip(D,[0]+D,[0]+A)]
            t=w+str(p)+str(q)
            if s and all((A[i]+s*B[i]+s*A[i-1]-B[i-1])%3==0 for i in range(1,len(A))):
                counts[len(t)//2,s]+=1
                short.setdefault((len(t)//2,s),t)
            else:search(A,B,t,limit)


m=8
search([2,1]+[0]*(m+1),[1,1]+[0]*(m+1),'',m)
for i in range(1,m+1):
    print(i,*(str(counts[i,s])+' '+short.get((i,s),'-') for s in (1,2)))
