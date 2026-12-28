"""Check the inputs and all coefficient identities used in the lost-path proof."""
from pathlib import Path
from initial import initial, extend, projection


def delta(x,y):
    return [(a-b)%3 for a,b in zip(x,y)]


def main():
    s = list(initial())
    five = [t[12] for t in s]  # 12211 in lexicographic order
    A,B = five[0]
    assert A[0]==2 and B[0]==1 and not any(A[1:11]) and not any(B[1:9])
    sets = [set(line.split()[-1] for line in Path('../contact26/expected.txt').read_text().splitlines()
                if line.startswith('set '+str(i))) for i in '01']
    lost = sets[0]-sets[1]
    assert len(lost)==10
    for word in sorted(lost):
        b,c,d = map(int,word[6:9])
        assert word.startswith('122111') and c+d==3
        row = projection(word)
        def coeff(start,i):
            return dict(row[3**i][1]).get(start+1,0)
        assert coeff(0,1)==coeff(18,0) and (coeff(0,2)-coeff(18,1))%3==1
        X,Y = extend(A,B,9,1,b)
        P,Q = extend(X,Y,27,c,d)
        for a,e in five[1:]:
            assert delta(a,A)[:15]==[0]*11+[2,0,2,0]
            assert not any(delta(e,B)[:15])
            x,y = extend(a,e,9,1,b)
            u,v = extend(x,y,27,c,d)
            dx,dy = delta(x,X),delta(y,Y)
            dp,dq = delta(u,P)[81:],delta(v,Q)[81:]
            assert not any(dx[:29]) and not any(dy[:33])
            assert [dx[27+i] for i in range(6)]==[0,0,1,0,1,0]
            assert dp[:6]==[0,0,c,0,c,0]
            for i in range(52):
                assert (dq[i]+(dp[i//3] if i%3==0 else 0))%3==0
        print(word,c)


if __name__=='__main__':
    main()
