import sys
from collections import Counter
sys.path.insert(0,'../contact45')
from labels import canonical,read,jets,reverse
def group(path,z):
    states={}
    for w,b,X,U,Y in read(path):
        if len(w)<z+6:continue
        if len(w)>z+6:break
        for j in (1,2):
            key=canonical(*jets(X,U,Y,b,j))
            states.setdefault(min(key,reverse(key)),{})[b]=(w,j)
    print(z,Counter((k,len(d)) for (k,*_),d in states.items()),flush=True)
    return states

if __name__=='__main__':
    S=group(sys.argv[1],11)
    for z in [12,13,14,15,319]:
        D=group(sys.argv[1],z)
        assert set(D)==set(S)
        S.update(D)
        print(len(S),flush=True)
        if len(S)==32:break
