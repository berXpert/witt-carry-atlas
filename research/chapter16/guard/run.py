from pairs import load,near
import subprocess,sys
rows,labels=load(sys.argv[1])
P=[(i,j,d,bytes(48+(a!=b) for a,b in zip(rows[i][756:],rows[j][756:]))) for i,j,d in near(rows)]
for t,name in enumerate(['tie','gap','sign','pair','word']):
    for mode in ['tail','all']:
        req=sorted([(2-d,x) for i,j,d,x in P if labels[i][t]!=labels[j][t] and (not d or mode=='all')],key=lambda v:v[1].count(49))
        data=b''.join(str(d).encode()+b' '+x+b'\n' for d,x in req)
        ans=sorted(758+int(k) for k in subprocess.check_output([sys.argv[2]],input=data).split())
        assert len(set(ans))==len(ans) and all(sum(x[k-758]==49 for k in ans)>=d for d,x in req)
        print(name,mode,len(req),ans,flush=True)
