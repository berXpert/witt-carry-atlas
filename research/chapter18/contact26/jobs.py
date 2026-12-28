"""Recover the linear row and correction separately using two basis inputs."""
import sys
sys.path[:0]=['../contact25','../blocks']
import predict
from tails import paths, words, slots, quiet


def write(f):
    by_sign={x:list(paths(x)) for x in (1,2)}
    for j in range(3):
        count=0
        for w in words(9):
            A,B=slots(w)
            for z,t in by_sign[A[0]][j]:
                if B[0]!=z or not quiet(*slots(w+t)):
                    continue
                word=w+t
                p=word[:-12]
                data=[j,int(p.translate(str.maketrans('12','01')),2),word]
                for test in (([0,1],[]),([],[0,1])):
                    predict.short=lambda p:test
                    I,D,_=predict.project(word)
                    predict.short=lambda p:(test[0][1:],test[1][1:])
                    constant=predict.project(word)[0].get(0,0)
                    missing=(constant-sum(I.values()))%3
                    if missing:
                        I[54*3**(4+j)]=missing
                    data.append(len(I))
                    for degree,c in sorted(I.items()):
                        assert degree%81==0
                        data.extend((degree//81,c))
                data.append(len(D))
                for degree,c in sorted(D.items()):
                    data.extend((degree,c))
                print(*data,file=f)
                count+=1
        assert count==(224 if j==0 else 640)
