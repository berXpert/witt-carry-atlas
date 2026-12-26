from audit import *
def rank(M,p=3):
    return reduce(M,np.empty((0,M.shape[1]),dtype=np.int16),p)[0]

def report(W,m,a,b):
    X=W[:,a:b+1]
    K=(m+1)//2
    r=[rank(slices(X,3,m,[(j+i)%m for i in range(K)]).reshape(-1,3**K)) for j in range(m)]
    print(a,b,rank(X),len(np.unique(X,axis=0)),r,flush=True)
for m,windows in [(4,[(2,82),(2,81),(2,17),(2,10),(11,17),(12,12),(2,9),(2,2)]),(5,[(2,245),(2,244),(2,31),(2,30),(2,20),(2,19),(19,21),(24,32),(19,20),(2,2)])]:
    W=table(3,m)
    print('digits',m)
    for a,b in windows:report(W,m,a,b)
for m in (4,5):
    W=table(3,m)
    latest=words(W)
    width=min(i-a+1 for i,a in enumerate(latest) if a>=0)
    print('all shortest injective windows',m)
    for i,a in enumerate(latest):
        if a>=0 and i-a+1==width:report(W,m,a,i)
m=6
W=table(3,m)
print('six, fixed and narrow')
for a,b in [(2,730),(2,729),(2,49),(2,48),(2,21),(2,20),(32,32),(40,50)]:
    if b>=729:
        print(a,b,len(np.unique(W[:,a:b+1],axis=0)))
    else:report(W,m,a,b)
for a in [172,332,468,600,877,1004,1132,1297,1301]:report(W,m,a,a+9)
