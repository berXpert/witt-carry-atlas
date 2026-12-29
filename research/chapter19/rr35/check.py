"""Verify RR35 on RR33 presentations alone, without site data."""
import csv
from collections import Counter
from functools import lru_cache
from math import comb
from pathlib import Path
import re

if not __debug__:
    raise SystemExit('enable assertions')
root = Path(__file__).resolve().parents[1]/'rr33'
offsets = [-2187,-729,-243,-81,-27,*range(0,46,3)]
names = ['Z']+[f'{u}[{i}]' for u in 'UV' for i in offsets]+list('efghij')
index = {s:i for i,s in enumerate(names)}


def add(row,key,c):
    v = (row.get(key,0)+c)%3
    if v:
        row[key] = v
    else:
        row.pop(key,None)


def insert(basis,row):
    while row:
        k = max(row)
        a = row[k]
        if k not in basis:
            basis[k] = {j:c*a%3 for j,c in row.items()}
            return True
        for j,c in basis[k].items():
            add(row,j,-a*c)
    return False


@lru_cache(None)
def parse(line):
    d,word = line.split()
    parts = re.findall(r'([+-])((?:(?:Z|[UV]\[-?\d+\])\*)+[efghij])',word)
    assert ''.join(a+b for a,b in parts)==word
    terms = [(1 if a=='+' else 2,tuple(index[i] for i in b.split('*'))) for a,b in parts]
    assert all(len(t)==int(d) for _,t in terms)
    return int(d),terms


def presentations():
    out = {}
    for line in (root/'presentations.txt').read_text().splitlines():
        op,text = line.split(' ',1)
        if op=='45':
            table = int(text)
            current = out[table] = set() if table==1 else out[1].copy()
        elif out:
            if op=='drop':
                current.remove(text)
            else:
                assert op=='add' and text not in current
                current.add(text)
    assert len(out)==486
    return {k:list(map(parse,sorted(v))) for k,v in out.items()}


def span(rels):
    # Keys are sorted variable indices followed by a generator (43 to 48).
    bases = {1:{}}
    counts,hilbert = [],[]
    for d in (2,3,4):
        b = bases[d] = {}
        for row in bases[d-1].values():
            for i in range(43):
                insert(b,{tuple(sorted(k+(i,))):c for k,c in row.items()})
        old = len(b)
        for degree,terms in rels:
            if degree==d:
                row = {}
                for a,t in terms:
                    add(row,tuple(sorted(t)),a)
                assert insert(b,row)
        counts.append(len(b)-old)
        hilbert.append(6*comb(43+d-2,d-1)-len(b))
    return bases,counts,hilbert


def sub(sig,J,K,B,i,l,dest):
    # Pull back destination variables and generators to the input.
    # Zero-based jet indices exclude Z, the actual basis begins with Z.
    r = [{k:1} for k in range(49)]
    def change(j,*pairs):
        for k,c in pairs:
            add(r[j+1],k+1,c)
    for j in (0,2,4,21,24,25,22):
        c = (1-l)*(-1 if j==22 else 1)
        change(j,(0,c),(21,c))
    for j in (5,26):
        change(j,(j,sig-1))
    for j,c in [(11,J),(17,K)]:
        change(j,(8,c))
        change(j+21,(8,-c))
    change(14,(14,l-1),(8,l*B),(0,-l*i),(21,-l*i))
    change(35,(35,l-1),(8,1-l-l*B),(0,2*l*i),(21,2*l*i))
    change(20,(20,l-1))
    change(41,(20,1-l))
    for a,b,c,scale in [(43,45,46,l),(44,47,48,1)]:
        r[a] = {a:scale}
        add(r[a],c,scale*(1-l))
        r[b] = {b:sig*scale%3}
        add(r[b],c,dest*scale*(l-1))
        r[c] = {c:scale*l%3}
    return r


def inverse_check(r,s):
    assert r[0]==s[0]=={0:1}
    for i,row in enumerate(r):
        out = {}
        for j,a in row.items():
            for k,b in s[j].items():
                add(out,k,a*b)
        assert out=={i:1}


def transport(terms,substitution):
    row = {}
    for a,t in terms:
        part = {():a}
        for i in t:
            nxt = {}
            for k,b in part.items():
                for j,c in substitution[i].items():
                    add(nxt,tuple(sorted(k+(j,))),b*c)
            part = nxt
        for k,b in part.items():
            add(row,k,b)
    return row


tables = presentations()
with (root/'catalog.csv').open() as f:
    data = [r for r in csv.DictReader(f) if r['case']=='45']
covered = set()
for size,rep in [(64,22),(66,19),(70,1)]:
    bases,counts,hilbert = span(tables[rep])
    freq = Counter()
    checks = 0
    for row in data:
        if int(row['size'])!=size:
            continue
        sig,J,K,A,B,C,i,n = (int(row[k]) for k in ('sign','J','K','A','B','C','small','table'))
        l = A or C
        assert (l*A%3,l*C%3)=={64:(1,2),66:(1,0),70:(0,1)}[size]
        forward = sub(sig,J,K,B,i,l,1)
        back = sub(sig,-J,-K,-l*B,-i,l,sig)
        inverse_check(forward,back)
        for d,terms in tables[n]:
            assert not insert(bases[d],transport(terms,back)), (size,n,d,terms)
            checks += 1
        freq[n] += 1
    assert sum(freq.values())==324 and rep in freq and covered.isdisjoint(freq)
    covered.update(freq)
    print(size,'representative',rep,'tables',len(freq),'minima',sum(freq.values()),
          'relations tested',checks,'new',counts,'dimensions',hilbert)
assert covered==set(tables)
