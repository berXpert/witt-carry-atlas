"""Targeted length-15 forecasts from eight prefixes and their negatives."""
import subprocess,sys
from itertools import product
from candidates import neg,bound
words=['1'+'2'*9+''.join(v) for v in product('12',repeat=3)]
words+=list(map(neg,words))
t={}
for i in range(1,14):
    vs=sorted({w[:i] for w in words})
    for line in subprocess.check_output([sys.argv[1],str(i),'6500'],input='\n'.join(vs)+'\n',text=True).splitlines():
        a,d,e,p,q=line.split()
        t[a]=(int(d),int(e))
jobs=''
for z in words:
    d,e=t[z]
    L=min(8*d,bound(t,z,0)+3*d,bound(t,z,1))
    if e>=2*d and L>6*d:jobs+=f'{z} {d} {L}\n'
print(subprocess.check_output([sys.argv[2]],input=jobs,text=True),end='')
