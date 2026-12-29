"""Scale inheritance and restart costs, independent of sparse acceptance."""
from pathlib import Path
exec(Path('../cost43/scale.py').read_text().split('# A common F')[0])
T=3**19
for i in range(3):
    t=T//3**(i+1)
    tie=972*T//3**i
    assert tie==2916*t and 2808*t<tie<2916*t+1
    assert 936*t*3==2808*t
    print('prior units',57-2*i,'tie',tie,'upper exception',tie+1)

# Delayed terminal, l=2. Read pairs backwards, with raw p=1.
def profile(r,bad):
    x,y=[2],[1,2,0,1,0,1]
    z=0
    out=[]
    for i in reversed(range(r+1)):
        u=min(next(k for k,c in enumerate(a) if c) if any(a) else 100 for a in (x,y))
        out.append(5+i+u)
        if not i:break
        w=(2 if bad and i==r-1 else 1) if z else 0
        z=(z+1)%3
        x=x+[0]*(len(y)+1-len(x))
        y=y+[0]
        x,y=([(a+2*(1+w)*b+2*c)%3 for a,b,c in zip([0]+x,x,[0]+y)],
             [(w*b+c)%3 for b,c in zip(x,[0]+y)])
    return out[::-1]

for d in range(16):
    r=15-d
    assert profile(r,False)==list(range(5,6+r))
    if r>=3:assert profile(r,True)[0]>5
    for h in range(5,6+r):
        i=h-5
        assert profile(r,False)[i]==h
    print('depth',d,'cap',3**(21-d),'K upper',729*3**max(0,r-2),'last row',15+2*r)
print('two profiles',profile(15,False),profile(15,True))
