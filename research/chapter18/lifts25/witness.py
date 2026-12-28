"""Produce explicit simultaneous substitutions to the preceding canonical keys."""
from stabilizer import starts,envelope,first,step,root
from collections import defaultdict


def targets():
    table=(root/'lifts24/expected.txt').read_text().split('reduce_pair ')[1]
    for line in table.splitlines()[82:]:
        flags,sig,w,sparse=line.split()
        if w!='81' or sig[1]!='1' or 'P' not in flags:continue
        e=bytearray(162)
        for p in sparse.split(','):
            i,x=map(int,p.split('='))
            e[i-1134]=x
        yield sig,bytes(e),sparse,'B' in flags


def transport(e,y,m):
    de=envelope(e,1134)
    dy=envelope(y,324)
    def dfs(a,b,path):
        h=len(path)
        j=min(first(de,h,162),162)
        if a[:j]!=m[:j]:return
        if j==162 and first(dy,h,108)>=108:
            yield b,path.rstrip(bytes(1))
            return
        rows=[(step(a,1134,h,c),step(b,324,h,c),path+bytes([c])) for c in range(3)]
        if j==162:
            stop=first(dy,h+1,108)
            best=min(v[82:stop] for _,v,_ in rows)
            rows=[r for r in rows if r[1][82:stop]==best]
        for r in rows:yield from dfs(*r)
    for a,b,p in starts(e,y):yield from dfs(a,b,p)


def digits(x):
    return ''.join(map(str,x))


def witnesses(words):
    n=single=0
    for sig,m,sparse,self_ok in targets():
        n+=1
        chosen={}
        for (k,e,y),word in words.items():
            if sig!=k:continue
            by_tail=defaultdict(dict)
            for b,path in transport(e,y,m):
                by_tail[b[:81]+b[82:]].setdefault(b[81],(word,path,b))
            for tail,vals in by_tail.items():
                if self_ok and len(vals)<2:continue
                if not self_ok:assert len(vals)==1
                sol=chosen.setdefault(tail,{})
                sol.update(vals)
                if len(sol)>1:break
            else:continue
            break
        else:raise AssertionError(sig)
        pair=list(sol.values())[:2]
        assert (pair[0][0]==pair[1][0])==self_ok
        single+=self_ok
        print(sig,'single' if self_ok else 'distinct',sparse)
        for word,path,b in pair:print(word,digits(path),digits(b[81:]))
    assert (n,single)==(24,19)
