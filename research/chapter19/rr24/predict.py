"""RR24. Measure the graph correction by symbolic reduction on the old charts."""
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError('enable assertions')

root = Path(__file__).resolve().parent
old = run_path(str(root/'../rr21/predict.py'))
add,mul,insert = (old[k] for k in ('add','mul','insert'))


def off_opposite(space):
    # Put the opposite chart first, retaining linear combinations that
    # vanish on it. Return their values on all four old charts.
    basis = {}
    for p in space.values():
        insert(basis,{((-1 if r==2 else r),i):v for (r,i),v in p.items()})
    return [p for k,p in basis.items() if k[0]!=-1]


def graph_corrections():
    coords,linear,quad = old['data'](27)
    # a=-U45 on the fixed equal-sign chart. All other fixed a are zero.
    shift = {k:t for k,t in add((1,coords['U27']),(-1,coords['V27'])).items()
             if k[0]==1}
    powers = [shift,mul(shift,shift)]
    C,K = {},{}
    insert(C,coords['Z'])
    history = []
    gains = []
    for d in range(8):
        if d:
            for space in (C,K):
                prev = list(space.values())
                for v in prev:
                    for col in coords.values():
                        insert(space,mul(v,col))
            if d==1:
                for v in linear:
                    insert(K,v)
            if d==2:
                insert(K,quad)
        history.append([off_opposite(C),off_opposite(K)])
        extra = []
        for j,space in enumerate((C,K)):
            span = space.copy()
            for k,a in enumerate(powers,1):
                if k<=d:
                    for p in history[d-k][j]:
                        insert(span,mul(a,p))
            extra.append(len(span)-len(space))
        gains.append(extra)
    assert len(C)==len(K)==132
    return gains


def box(signs,trits):
    p = [1]
    for size in [2]*signs+[3]*trits:
        q = [0]*(len(p)+size-1)
        for i,c in enumerate(p):
            for j in range(size):
                q[i+j] += c
        p = q
    return p


def at(p,d):
    return p[d] if 0<=d<len(p) else 0


def through(p,d):
    return sum(p[:max(d+1,0)])


def shifted(p,d):
    return at(p,d-1)+at(p,d-2)


def main():
    gains = graph_corrections()
    print('graph gains (residual, grid-vanishing)',gains)
    rr23 = (root/'../rr23/forecast.txt').read_text().split('cut 36 trials')[1]
    rows = [list(map(int,s.split())) for s in rr23.splitlines()[1:] if s[0].isdigit()]
    assert len(rows)==25
    cost = [p[4] for p in rows]
    sector, shared = box(2,3), box(1,3)
    for cut in (39,42,45):
        m = cut//3-1
        grid = box(2,m)
        scale = 3**(m-11)
        split = 3 if cut==45 else 1
        hist = [(4,sum(grid)),(13122*scale//split,216*split),
                (118098*scale,24),(236196*scale,24),(472392*scale,12)]
        sites = sum(n for k,n in hist)
        trials = 112*3**m
        assert sum(k*n for k,n in hist)==trials
        print('cut',cut,'trials',trials,'sites',sites,'fiber loss',trials-sites)
        print('fiber size and frequency',hist)
        print('d grid residual joint defect correction')
        for d in range(len(grid)):
            g = through(grid,d)
            r = rows[min(d,24)][2]
            delta = at(cost,d)
            if cut==45:
                c,k = gains[min(d,7)]
                r += 2*(through(sector,d-1)+through(sector,d-2))+c
                delta += shifted(shared,d)+c-k
            h = g+r-delta
            print(d,g,r,h,delta,at(cost,d)+shifted(cost,d)-delta)
        assert h==sites


if __name__=='__main__':
    main()
