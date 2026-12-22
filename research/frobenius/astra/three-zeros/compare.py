"""Check the position reduction separately against both sources of evidence."""
from csv import DictReader
from pathlib import Path
from functools import lru_cache
import sys
from classify import Classifier, F, Tail, leading, word
from position import classify

root = Path(__file__).resolve().parent
driver = Classifier(sys.argv[1])


@lru_cache(None)
def formula(i, j, h):
    return classify(i, j, h, driver)


def verify():
    cases = set()
    with (root/'direct.txt').open() as data:
        for line in data:
            w, cap, a, b, actual = line.split()
            k = len(w)//2
            i,j,h = [l for l,c in enumerate(w[:-1],1) if c != '1']
            assert w == word(k,i,j,h) and int(cap) == 6*3**k
            assert w not in cases
            cases.add(w)
            start, t = formula(i,j,h)
            d, s = start if k == (h+1)//2 else t.at(k)
            assert str(d)+('+' if s == 1 else '-') == actual, (w,d,s,actual)
    assert len(cases) == 1348
    print('Position reduction vs direct',len(cases))

    count = 0
    with (root/'tails.csv').open() as data:
        for row in DictReader(data):
            i,j,h,k0 = [int(row[key]) for key in ('i','j','h','k0')]
            _, t = formula(i,j,h)
            z = row['first_R']
            first = int(z[:-1]), 1 if z[-1] == '+' else -1
            u = Tail(k0,F(row['M']),F(row['r']),int(row['sign']),int(row['c']),first)
            for k in range(k0, 41):
                assert t.at(k) == u.at(k), (i,j,h,k,t,u)
                count += 1
    print('Position reduction vs certificate to k=40',count)

    # h=22 is too long for a full k=14 word. Compare the old pair itself.
    w = '1211110'+'1'*13
    N = 48*27**2
    x = driver.rows(w,5*N)[0]
    y = driver.rows(w+'1',5*N)[0]
    assert leading(x) == (2*N,-1) and leading(y) == (9*N//2,-1)
    def second(row, d):
        e, s = leading(row[d//2+1:])
        return d+2+e, s
    assert second(x,2*N) == (2*N+N//8,1)
    assert second(y,9*N//2) == (9*N//2+N//3,1)
    # The ninth power in the denominator has relative gap at least 9/8.
    print('Digit rule b=2, cap',5*N,'old pair second terms',
          second(x,2*N),second(y,9*N//2))


if __name__ == '__main__':
    verify()
