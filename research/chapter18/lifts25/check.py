"""Complete arithmetic replay and small triangular obstruction."""
from words import generate
from stabilizer import classify,starts,step,cut,last
from witness import witnesses,digits


def boundary(words):
    x={word:k for k,word in words.items() if word in ('12121211111','12121211211')}
    (s,e,y),(t,d,z)=x['12121211111'],x['12121211211']
    assert (s,e,y[:102])==(t,d,z[:102]) and s=='2112200'
    assert y[102]!=z[102] and y[81]==1
    print('boundary',s)
    for word,(sig,e,y) in x.items():
        for source in ('E','Y'):
            stops=[]
            for a,b,path in starts(e,y):
                if b[81]==y[81]:
                    assert path[0]==1
                    continue
                assert path[0]==2
                for h in range(2,28):
                    j=78+3*h
                    i=80+h
                    c=((e[j]-a[j])*2 if source=='E' else y[i]-b[i])%3
                    a,b,path=step(a,1134,h,c),step(b,324,h,c),path+bytes([c])
                    assert (a[j]==e[j] if source=='E' else b[i]==y[i])
                if source=='Y':assert b[82:]==y[82:]
                stops.append(cut(a,e,1,81))
                print(word,source,digits(path),stops[-1])
            assert max(stops)==last(e,y,source=='Y')


if __name__=='__main__':
    words=generate()
    classify(words)
    boundary(words)
    witnesses(words)
