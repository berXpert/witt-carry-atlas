"""RR39. Forecast from the RR25 polynomial parameter boxes and two graph functions."""
from itertools import accumulate
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit('enable assertions')
root = Path(__file__).resolve().parents[1]
old = run_path(str(root/'rr25/predict.py'))
mul,add,insert = (old[k] for k in ('mul','add','insert'))
cols,forms,quad = old['data'](54)
x,v = cols['U-2187'],cols['U27']
# RR25 a45 is -U45, a51 is -U51, b51 is U51+V51.
a = mul(mul(cols['a51'],cols['a51']),add((-1,cols['a45']),(-1,v)))
b = mul(mul(x,cols['b51']),v)
assert not mul(a,b) and mul(a,mul(a,a))==a and mul(b,mul(b,b))==b


def layers():
    linear,C,K = {},{},{}
    for y in cols.values():
        insert(linear,y)
    frontier = [[],[]]
    for d in range(13):
        for j,W in enumerate((C,K)):
            new = []
            for p in frontier[j]:
                for y in linear.values():
                    w = mul(p,y)
                    if insert(W,w):
                        new.append(w)
            initial = [cols['Z']] if not j and not d else (
                forms if j and d==1 else [quad] if j and d==2 else [])
            for w in initial:
                if insert(W,w):
                    new.append(w)
            frontier[j] = new
        yield C.copy(),K.copy()
    assert len(C)==len(K)==2520


def extend(W,h,d,spaces,j):
    for k in (1,2):
        if k<=d:
            for p in spaces[d-k][j].values():
                insert(W,mul(h,p))
        h = mul(h,h)


def predict():
    spaces = []
    result = []
    for d,(C,K) in enumerate(layers()):
        spaces.append((C,K))
        # Child grid-vanishing space, then old image, then free direction.
        W = K.copy()
        extend(W,a,d,spaces,1)
        extend(W,b,d,spaces,0)
        k = len(W)
        for p in C.values():
            insert(W,p)
        image = len(W)-k
        extend(W,a,d,spaces,0)
        gain = len(W)-k-image
        loss = len(C)-len(K)-image
        assert min(gain,loss)>=0
        result.append((len(W),len(C)-len(K),loss,gain,len(W)-k))
    assert result[-1]==(2520,0,0,0,0)
    return result


def main():
    m = 18
    coeff = [1,2,1]
    for _ in range(m):
        padded = [0,0]+coeff+[0,0]
        coeff = [sum(padded[i:i+3]) for i in range(len(coeff)+2)]
    hist = [(4,sum(coeff)),(2*3**(m-5),1944),(2*3**(m-3),216),
            (4*3**(m-3),324),(4*3**(m-2),36)]
    trials = 112*3**m
    sites = sum(n for _,n in hist)
    assert sum(k*n for k,n in hist)==trials
    print('cut 57 trials',trials,'sites',sites,'fiber loss',trials-sites)
    print('fiber size and frequency',hist)
    print('d grid residual joint defect parent loss gain correction')
    profile = predict()
    for d,g in enumerate(accumulate(coeff)):
        r,parent,loss,gain,cost = profile[min(d,len(profile)-1)]
        assert cost==parent-loss+gain
        benchmark = sum(row[1] for row in profile[max(0,d-2):d+1])
        print(d,g,r,g+r-cost,cost,parent,loss,gain,benchmark-cost)
    assert g+r==sites


if __name__=='__main__':
    main()
