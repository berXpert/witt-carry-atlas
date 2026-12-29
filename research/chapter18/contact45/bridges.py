"""Explicit first-return bridges through the constant ratios."""
from returns import edges,silent
from itertools import product
from collections import Counter

def reverse_steps(w):
    return ''.join(w[i:i+2] for i in range(len(w)-2,-1,-2))


def path(R,w):
    for p,q in zip(w[::2],w[1::2]):
        R=list(edges(R,False))[2*(int(p)-1)+int(q)-1]
        yield R


def check(R,w,target):
    states=list(path(R,w))
    assert states[-1]==target
    assert not set(states[:-1])&{silent(1),silent(2)}
    print(w)


constants=[((i,),(1,)) for i in range(3)]
for c in constants:
    out=Counter(edges(c,False))
    print(*(out[d] for d in constants))
zero=constants[0]
for entry in ('222111122121','11121222122121'):
    check(silent(1),entry,zero)
exit_word=reverse_steps('11212121122112')
check(zero,exit_word,silent(1))
check(zero,''.join(str(3-int(c)) for c in exit_word),silent(2))
