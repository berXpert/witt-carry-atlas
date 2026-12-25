from seven import windows
n,M=next(windows(11))
S=[0,1,4,11,26,57,120,60,66,117,122]
assert n==11
for d in S:
    assert len({tuple(r[i] for i in S if i!=d) for r in M})==128
print('Level 11 passes all eleven deletions')
