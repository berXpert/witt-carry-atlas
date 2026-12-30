"""Read each Cycle 38 row in order, retaining all multiplicities."""
import sys
from collections import Counter, defaultdict
sys.path.insert(0, '../../contact38')
from abstract import product, law

def suffixes():
    for b,a,c,p,q in product((1,2),repeat=5):
        s=(b-a-p)%3
        if s:
            yield ''.join(map(str,(b,a,c,p,q))),3-b,s,tuple(
                law(b,a,c,p,q,3-s,j) for j in (1,2))

def records(file):
    tail=list(suffixes())
    for z in range(320):
        for start in product('12',repeat=5):
            prefix='0'*z+''.join(start)+'0'
            for suffix,x,s,ans in tail:
                xx,ss,t,k,h,l,e,m,a,i,v,length=map(int,next(file).split())
                assert (xx,ss)==(x,s)
                assert max(k,l,m)<324 and i<length and v
                H,E,A=2267+k,647+l,323+m
                N=min(H+5*A,6*E)+i
                Q=N+5*H-6*E-5*A
                u=(v*(H+1)*h*(A+1)*a)%3
                heads=(k,h,l,e,m,a)
                yield prefix+suffix,x,s,t,heads,Q,u,N,v,ans
    assert not file.read()

def invariant(order, coeff):
    return order, coeff if order%2==0 else '-'


controls={
    '0'*20+'12221012112', '0'*19+'12221012212',
    '11111012112', '11111012211', '11111012212', '11122012212',
    '00022221012212', '011212012211', '21121012212', '012212012211',
    '11111021121', '11111021122', '11111021221', '11111011121'
}


def census(data, audit=None):
    strata=Counter()
    tests=Counter()
    answers=defaultdict(lambda:defaultdict(set))
    examples={}
    for w,x,s,t,heads,Q,u,N,v,ans in records(data):
        k,h,l,e,m,a=heads
        if audit and len(w)==11:
            print(w,x,s,k,h,t,Q,N,*ans[0],*ans[1],file=audit)
        aligned=k==l==m
        family='aligned' if aligned else 'shifted'
        iq,iv=invariant(Q,u),invariant(N,v)
        strata[family,x,s,k,l,m,iq,iv]+=1
        if w in controls:
            examples[w]=(x,s,t,heads,iq,iv,ans)
        if x==2 and s==1 and aligned and h==e and h!=a:
            for label in ['quotient', 'late' if k>=188 else 'early']+(['narrow'] if (k,h)==(190,1) else []):
                tests[label,t,Q==9792 and u==2]+=1

        full=tuple(invariant(d,c) for d,c in [(k,h),(l,e),(m,a)])
        for label,key in [
            ('Q',Q),
            ('unoriented H + Q',(full[0],Q)),
            ('tangent H + Q',(k,h,Q)),
            ('unoriented H,E,A + Q,N with even signs',(full,iq,iv)),
            ('tangent H,E,A + Q,N with even signs',(heads,iq,iv)),
        ]:
            answers[label][x,s,key].add(ans)
    assert len(examples)==len(controls) and sum(strata.values())==245760
    print('controls: word x s H[2268] stripped heads Q N answers')
    for word,row in sorted(examples.items()):
        print(word,*row)
    print('test: scope H[2268] positive count')
    for key,count in sorted(tests.items()):
        print(*key,count)
    print('(signed futures, keys) and conflicting keys by signs')
    for label,d in answers.items():
        c=Counter(map(len,d.values()))
        bad=Counter((x,s) for (x,s,key),values in d.items() if len(values)>1)
        print(label,sorted(c.items()),sorted(bad.items()))
    print('family x s k l m (Q,even trit) (N,even trit) count')
    for key,count in sorted(strata.items()):
        print(*key,count)


if __name__=='__main__':
    with open(sys.argv[1]) as data:
        if len(sys.argv)>2:
            with open(sys.argv[2],'x') as audit:
                census(data,audit)
        else:
            census(data)
