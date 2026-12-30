"""Construct a tangent substitution by solving for its unit directly."""
from pathlib import Path
from subprocess import check_output
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'review'))
from audit import compose, divide, graph, val


def parent(word):
    b,a,_,p,_ = map(int,word[-5:])
    x,s = 3-b,(b-a-p)%3
    assert x and s
    request = f'{word} 971\n' + ''.join(f'{word}{3-s}{j} 2915\n' for j in (1,2))
    first,*children = check_output([sys.argv[1]], input=request, text=True).splitlines()
    H,E,A = graph(first,324,x,s)
    hits = []
    for row in children:
        J = graph(row,972,x,3-s)[0]
        i = val(J)
        hits.append((6804+i,J[i]))
    assert len(hits)==2
    projected = [bytes(c if i%3 else 0 for i,c in enumerate(X)) for X in (H,E,A)]
    k = val(projected[0])
    assert k<324 and all(val(X)==k for X in projected)
    arcs = [X[k:] for X in projected]
    print(word,'x,s',x,s,'k',k,'heads',*(X[0] for X in arcs),
          'H[2268]',H[0],'children',*hits)
    h,e,a = [bytes((k+i)*v%3 for i,v in enumerate(X)) for X in arcs]
    width = 73 if k==196 else 109
    j = val(bytes((u+s*v)%3 for u,v in zip(h[:width],a[:width])))
    print('J offset',j if j<width else 'clipped')
    return (x,s,k),arcs,hits,[divide(h,r,len(h)) for r in (e,a)],j


def fit(H,G,k,length):
    unit = bytearray([1])
    for i in range(1,length+1):
        if (k+i)%3:
            actual = compose(H[:i+1],2268+k,unit)[i]
            v = (G[i]-actual)*k*H[0]%3
        else:
            v = 0
        unit.append(v)
    return unit


def equal(u,v):
    return next((i for i,(x,y) in enumerate(zip(u,v)) if x!=y),len(u))


def witness(w,z,expected_k,length,negative=False):
    key,P,hits,R,j1 = parent(w)
    other,Q,answers,S,j2 = parent(z)
    assert key==other and [d for d,_ in hits]!=[d for d,_ in answers]
    k = key[2]
    assert k==expected_k and {j1,j2}=={length,length+1}
    if negative:
        path = Path(__file__).resolve().parents[3]/'contact40'/'joint.txt'
        unit = bytes(map(int,path.read_text().split('unit ')[1].splitlines()[0]))
        Q = [bytes(c*(-1)**(k+i)%3 for i,c in enumerate(X)) for X in Q]
        S = [bytes(c*(-1)**i%3 for i,c in enumerate(X)) for X in S]
    else:
        unit = fit(P[0],Q[0],k,length)
    assert unit[0]==1
    print('U',''.join(map(str,unit)),'target sign',-1 if negative else 1)
    lengths = []
    for d,X,Y in zip((2268,648,324),P,Q):
        Z = compose(X,d+k,unit)
        projected = bytes(c if (j+k)%3 else 0 for j,c in enumerate(Z))
        lengths.append(equal(projected,Y))
        print('origin',d,'equal length',lengths[-1],'boundary',projected[length],Y[length])
    assert min(lengths)==length
    if negative:
        assert lengths==[136,136,108]
    for d,X,Y in zip((1620,1944),R,S):
        Z = compose(X,d,unit)
        print('ratio',d,'original, change, transported',equal(X,Y),equal(Z,X),equal(Z,Y))
        assert equal(Z,Y)>=length
        if not negative:
            assert min(equal(X,Y),equal(Z,X))>=length
    print('common exclusive cut',k+length)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    for prefix,k in [('11111',191),('12112',190),('11112',188)]:
        witness(prefix+'012211',prefix+'012212',k,108)
        witness(prefix+'021121',prefix+'021122',k,108)
    witness('12211012112','12211012212',196,72)
    witness('12211021121','12211021221',196,72)
    witness('00022221012212','011212012211',188,108,negative=True)
