exec(open('free.py').read().split('for n in')[0])
for beta in (0,1,2):
 u=list(map(''.join,itertools.product('12',repeat=8)))
 groups=[]
 for start in [1,2,0]:
  for z in [1,2]:
   s={}
   for w in u:
    b=start;t=(1,0,0,1)
    for a,c in zip(map(int,w[::2]),map(int,w[1::2])):
     b=(b-a)%3;l=a-c*b*b;t=mul((1+z*l,z*c*b,z*b*l,1+z*c*b*b),t)
    if b==beta and any(t) and (t[0]*t[3]-t[1]*t[2])%3==0:s.setdefault((slope(t),slope(adj(t))),[]).append(w)
   while True:
    g=next((v for v in itertools.combinations(s,3) if all(len(set(g))==3 for g in zip(*v))),None)
    if g is None:break
    v=[s[e].pop() for e in g]
    for e in g:
     if not s[e]:del s[e]
    groups.append((start,z,v))
    for w in v:u.remove(w)
 assert len(groups)==[48,39,43][beta]
 print(beta,len(groups),groups[:1])
