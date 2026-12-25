from pathlib import Path
table={n:S for n,*S in (map(int,l.split()) for l in Path(__file__).with_name('schedule.txt').read_text().splitlines())}
def probes(m):
    assert m>=6
    n=m+1
    def D(i):return (1<<n)-(1<<i)-(n-i)
    if n==11:
        k,S=7,[0,1,4,11,26,57,120,60,66,117,122]
    else:
        k,S=6,table[n if n<=253 else 126+(n-126)%128]
    answer=[D(1)-s for s in S]
    for i in range(k+1,m+1):
        answer.extend([D(i),D(i)-(1 if (n-i)%2==0 else 3)])
    assert len(answer)==len(set(answer))==2*m-3 and min(answer)>0
    return sorted(answer)
if __name__=='__main__':
    from generate import matrix
    for m in range(6,9):
        M=matrix(m)
        A=probes(m)
        for d in A:assert len({tuple(r[i] for i in A if i!=d) for r in M})==1<<m
        print(m,A)
    for m in range(6,512):probes(m)
