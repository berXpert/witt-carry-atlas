"""Minimum horizon-limited DFA and two unconstrained continuations."""
from check import first,language,residuals,combinations,Path


def fit(F,h,last=False):
    R=residuals({w for w in F if len(w)<=h})
    reps={}
    for p in sorted(R,key=lambda s:(len(s),s)):
        reps.setdefault(R[p],p)
    reps[frozenset()]='1220'

    def distinguish(x,y):
        return any(len(z)+max(len(reps[x]),len(reps[y]))<=h for z in x^y)

    states=[]
    assignment={}
    for x in sorted(reps,key=lambda z:(len(reps[z]),reps[z])):
        matches=[i for i,y in enumerate(states) if not distinguish(x,y)]
        if not matches:
            matches=[len(states)]
            states.append(x)
        assignment[x]=matches[-1 if last else 0]
    assert all(distinguish(x,y) for x,y in combinations(states,2))
    def move(x,a):
        return assignment[frozenset(z[1:] for z in x if z.startswith(a))]
    table=[(int('' in x),*[move(x,a) for a in '012']) for x in states]
    # Follow only nondead paths, verifying a rejecting absorbing sink.
    dead=assignment[frozenset()]
    if table[dead]!=(0,dead,dead,dead):dead=-1
    todo=[(0,'122')]
    hits=set()
    for n in range(3,h+3):
        found={w for i,w in todo if table[i][0]}
        if n<=h:
            assert found=={w for w in F if len(w)==n}
        else:
            hits.update(found)
        todo=[(table[i][k],w+a) for i,w in todo for k,a in enumerate('012',1)
              if table[i][k]!=dead]
    text='state accept on0 on1 on2 witness\n'+''.join(
        ' '.join(map(str,(i,*row,reps[x])))+'\n' for i,(x,row) in enumerate(zip(states,table)))
    return len(states),hits,text


if __name__=='__main__':
    F=first(language())
    for h in (7,9,11,13):
        for last in (False,True):
            size,hits,text=fit(F,h,last)
            actual={w for w in F if h<len(w)<=h+2}
            print(h,last,size,len(hits),'overlap',len(hits&actual) if h<13 else 'unscored')
            if h==13:
                print('15 controls',{w:w in hits for w in ('122222222211212','122222222221212')})
                if not last:assert Path(__file__).with_name("cover.dfa.txt").read_text()==text
            if not last:
                baseline=hits
            else:
                print('common',len(hits & baseline),'disagree',sorted(hits ^ baseline))
                if h==11:print('misses',sorted(actual-hits))
