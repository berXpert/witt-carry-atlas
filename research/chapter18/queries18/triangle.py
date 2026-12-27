from pathlib import Path
from runpy import run_path
import subprocess
from tempfile import TemporaryDirectory
root=Path(__file__).resolve().parents[1]
sub=run_path(str(root/"triangles16/check.py"))["substitutions"]
neg=run_path(str(root/"fibers13/check.py"))["negative"]


def data():
    for target in (1,0):
        v=bytes({1134:1,1188:1,1206:1,1218:2,1234:2,1238:2,1240:2,1241:target}.get(i,0) for i in range(1134,1245))
        pr=[(1,0),(1,1),(2,0)] if target else [(1,1),(2,1)]
        ys=[bytes({324:1,378:1,396:2,405:p,408:1,414:r}.get(i,0) for i in range(324,415)) for p,r in pr]
        for e,parents in sub(v,ys,1,7):
            for f in (lambda t:t,neg):
                for (p,r),y in zip(pr,parents):
                    yield f(e)[:108]+f(y)[81:],(p+r*2)*target


def show(exe):
    rows=sorted(set(data()))
    names=["E"+str(i) for i in range(1134,1242)]+["Y"+str(i) for i in range(405,415)]
    for recog in (False,True):
        rs=[(x,l) for x,l in rows if recog or l]
        # Explicit adaptive policy, switching one coordinate on r=1.
        policy={}
        for x,l in rs:
            r=(x[-1]+x[90])%3
            assert r in (0,1)
            key=(x[-1],x[90],x[99],x[105],x[107],x[87] if r else x[-10])
            assert policy.setdefault(key,l)==l
        cs={}
        for i,k in enumerate(names):
            t=tuple(x[i] for x,l in rs)
            if len(set(t))>1:
                relabel={v:t.index(v) for v in set(t)}
                cs.setdefault(tuple(relabel[v] for v in t),[]).append((k,i))
        print(len(rs),[','.join(k for k,i in p) for p in cs.values()],flush=True)
        assert len(cs)==11
        payload=(" ".join(p[0][0] for p in cs.values())+"\n"+"\n".join(str(l)+"".join(str(x[p[0][1]]) for p in cs.values()) for x,l in rs)+"\n")


        result=subprocess.run([exe],text=True,input=payload,capture_output=True,check=True)
        print(result.stdout.strip())
        assert result.stdout.startswith("adaptive 6 fixed "+str(6+int(recog)))


if __name__=="__main__":
    with TemporaryDirectory() as folder:
        exe=Path(folder)/"tree"
        subprocess.run(["c++","-std=c++17","-O3",str(Path(__file__).with_name("tree.cpp")),"-o",exe],check=True)
        show(exe)
