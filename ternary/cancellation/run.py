"""Read a word using the five categories after the first unit of the last run."""
import sys
from classify import classify
from series import series

def trigger(w):
    if set(w)-set('012'):raise ValueError('Use only ternary digits')
    start=w.rfind('0')+1
    if start==len(w): return classify(w)[2]
    first=w[:start+1]
    d,e,b=classify(first)
    # Categories in ascending order, as in the paper.
    if e.startswith('>'): c=4
    elif 2*int(e)<3*d: c=0
    elif 2*int(e)==3*d: c=1
    elif int(e)<2*d: c=2
    else: c=3
    # sign is needed only for category 1 (leading coefficient)
    # and category 3 (cancelling digit).
    sign=series(first,d)[d] if c==1 else b
    for digit in w[start+1:]:
        t=int(digit)
        if c==0: c,sign=4,None
        elif c==1: c=3
        elif c==2: return None
        elif c==3:
            if sign==t:c,sign=0,None
            else:c,sign=1,3-sign
        else:c,sign=1,3-t
    return sign if c==3 else None

if __name__=='__main__':
    for w in sys.argv[1:] or ['1','11','111','1111','11111','1101','11001','1201102']:
        print(w,trigger(w) or '-')
