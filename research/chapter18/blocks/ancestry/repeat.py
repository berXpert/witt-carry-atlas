"""Selected examples only. Use the GMP driver. No further census is required."""
import sys
from audit import data,stretch,diff
from predict import project,quiet,slots
if __name__=='__main__':
    assert len(sys.argv)==2 and __debug__
    for j in [8,9]:
        for w,L in data(f'wide{j}.txt').items():
            n=3**(j-6)
            if min(L)!=51*n:continue
            for i in range(2):
                w=w[:-12]+('2211' if w[-1]=='2' else '1122')+w[-12:]
                assert quiet(*slots(w))
                Y=project(w)[2]
                old=stretch(L,9)
                k=diff(Y,old)
                assert k==483*n and (Y.get(k,0)-old.get(k,0))%3==2
                assert min(Y)==459*n and Y[min(Y)]==1
                print(w,len(w)//2,min(Y),k)
                L=Y
                n*=9
