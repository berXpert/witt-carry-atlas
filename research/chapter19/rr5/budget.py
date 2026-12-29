"""RR5 preflight. Count lines and parallel pairs without generating planes."""
from collections import defaultdict
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parents[1]
lib = run_path(str(base/'rr4/planes/budget.py'))
bounds,lines,third = (lib[k] for k in ('bounds','lines','third'))


def images():
    histories = run_path(str(base.parent/'chapter18/support/check.py'))['histories']
    out = defaultdict(set)
    for _,a,b in histories(7):
        if b[0]:
            out[a[0],b[0]].add(tuple(t for pair in zip(a[1:],b[1:]) for t in pair))
    for s in (1,2):
        assert out[2,3-s]=={tuple(-v%3 for v in p) for p in out[1,s]}
        for k in range(1,8):
            yield s,k,sorted({p[:2*k] for p in out[1,s]})


if __name__=='__main__':
    print('normalized_s k N point_pairs directions lines max_parallel parallel_pairs shared_bound elimination_bound')
    for s,k,Y in images():
        print(s,k,*bounds(lines(Y),len(Y),k),flush=True)
