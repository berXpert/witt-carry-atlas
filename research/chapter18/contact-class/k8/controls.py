"""D8 strict future comparison and independent integer-ghost controls."""
import sys
sys.path[:0]=['k5','k7']
from data import words,slots
from sparse import rows,depth
from pathlib import Path
from fractions import Fraction
import subprocess
import contact,decoder
import json
from verify import run

if not __debug__:
    raise RuntimeError('enable assertions')


def ghosts(exe,strings,cut):
    data=''.join(f'{w} {cut} 2\n' for w in strings)
    out=subprocess.check_output([exe],input=data.encode()).splitlines()
    assert len(out)==len(strings)
    return {w:tuple(line.split()) for w,line in zip(strings,out)}


def check(ghost,hit,path):
    answers=json.loads(Path(path).read_text())
    parents=['1211111121222','1211112121222','2122221212111','2122222212111']
    seeds=['111111122122221212111','111112111122221212111',
           '112221111122221212111','122111111122221212111']
    extra=[w for w,v in answers.items() if any(r==2268 for r,c in v)]
    targets=seeds+extra
    base=ghosts(ghost,sorted({z+w[:9] for w in parents+targets for z in ('','0')}),647)
    def read(z,w):
        A,B=base[z+w[:9]]
        return bytes(map(int,A.decode())),bytes(map(int,B.decode()))
    G=ghosts(ghost,sorted({z+w[:13] for w in targets for z in ('','0')}),4401)
    for w in targets:
        for z in ('','0'):
            A,B=G[z+w[:13]]
            raw=A[1458:2944]+B[2916:4402]
            v=run(hit,[raw,raw],[w],13)[w][0]
            assert v==answers[w][len(z)] and v[1]
            a,b=read(z,w)
            saved=contact.save(a,b)
            assert contact.decode(saved,w[9:])[:2]==(Fraction(v[0],59049),v[1])
            assert contact.save(a,b,False)==decoder.save(a,b)
    print('integer ghost answers',2*len(targets))
    for w in seeds:
        A,B=read('',w)
        print(w,decoder.save(A,B),decoder.observe(A,B),answers[w][0])
    vectors=set()
    for w in parents:
        silent=[]
        v=[]
        saved=[contact.save(*read(z,w)) for z in ('','0')]
        for t in words(8):
            A,B=slots(w+t)
            result='nontie'
            if B[0]:
                c=rows(A,B)[0]
                j=depth(c)
                if j is None:
                    silent.append(t)
                    assert answers[w+t][0]==answers[w+t][1]
                    r,s=answers[w+t][0]
                    result=(Fraction(r,59049),s)
                else:
                    result=(Fraction(-1,3**j),c[j])
            for key in saved:
                value=contact.decode(key,w[9:]+t)
                assert result==(value if isinstance(value,str) else value[:2])
            v.append(result)
        assert len(silent)==1
        vectors.add(tuple(v))
        print(w,silent[0],answers[w+silent[0]][0])
    assert len(vectors)==4


if __name__=='__main__':
    check(*sys.argv[1:])
