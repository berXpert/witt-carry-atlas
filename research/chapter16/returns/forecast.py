"""Use the two prior suffix templates in orientation normalized to fast digit 2."""
from itertools import product
from pathlib import Path

ROOTS=('1222022011222','1222022021102','1222022022111','1222022022211',
       '1221111121121','1221111212111','1221111221111','1222112112212')
SHORT=set('0122 0201 1001 1002 1111 1122 1211 1222 2201 2211'.split())
LONG=set('0201 1001 1002 1011 1012 1021 1022'.split())


def neg(w):
    return w.translate(str.maketrans('12','21'))


def forecast():
    for row in (Path(__file__).parents[1]/'predict/results.txt').read_text().splitlines():
        w,_,*data=row.split()
        if w not in ROOTS:continue
        d,D,p,q,P,Q,onset,fresh=map(int,data)
        assert d==D and onset and (p<q)!=(P<Q)
        short=max(p,q)<3*d
        tails=SHORT if short else LONG
        for digits in product('012',repeat=4):
            s=''.join(digits)
            test=neg(s) if p<q else s
            yield w+s,int(test in tails),int(test in ({'0201','2201','2211'} if short else {'0201'}))


if __name__=='__main__':
    for row in forecast():print(*row)
