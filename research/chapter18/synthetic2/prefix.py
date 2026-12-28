"""Mixed child precision. Entries are in absolute degree order."""
from runpy import run_path
from pathlib import Path

step = run_path('../lifts24/orbit.py')['step']
lines = Path('../lifts28/expected.txt').read_text().splitlines()


def mixed(s):
    idx = next(i for i,l in enumerate(lines) if l.startswith(str(s)+'110000 '))
    e = bytearray(162)
    for pair in lines[idx].split()[-1].split(','):
        i,v = map(int,pair.split('='))
        e[i-1134] = v
    y = bytearray(108)
    y[0],y[78] = s,3-s
    y[81:] = bytes(map(int,lines[idx+1].split()[2]))
    y[81] = 0
    return bytes(e),bytes(y)


def reduce_pair(E,e,y,b=0):
    """E is canonical. Read observed e only through 1269 and Y through 423."""
    e = bytes(e[:136])+bytes(26)
    y = bytes(y[:100])+bytes(8)
    for h in range(1,18):
        if h==2:
            c = b
        else:
            j = 1218+3*h-1134
            c = (2*(E[j]-e[j]))%3
        e,y = step(e,1134,h,c),step(y,324,h,c)
        j = 1218+3*h-1134
        assert e[:j+1]==E[:j+1]
    return y[:100]


def normalize(E,e,y,b=0):
    return reduce_pair(E,e,y,b)[99]**2%3


def check(s):
    E,Y = mixed(s)
    assert {i+1134:v for i,v in enumerate(E[:136]) if v}=={1134:1,1206:2,1218:2,1224:1}
    assert {i+324:v for i,v in enumerate(Y) if v}=={
        324:s,402:3-s,406:3-s,408:3-s,422:3-s,424:3-s,426:3-s}
    idx = next(i for i,l in enumerate(lines) if l.startswith(str(s)+'110000 '))
    for b in range(3):
        z = reduce_pair(E,E,Y,b)
        assert all((x-Y[i])%3 == (b*s if i==90 else 0)%3 for i,x in enumerate(z))
    for label in range(2):
        orbit = lines[idx+1+label].split()[2:]
        assert len(orbit)==6
        for tail in orbit:
            y = Y[:81]+bytes(map(int,tail))
            for b in range(3):
                assert normalize(E,E,y,b)==label
            # Also exercise reduction after simultaneous transport.
            for h in range(1,18):
                for c in (1,2):
                    assert normalize(E,step(E,1134,h,c),step(y,324,h,c))==label
    for q in range(3):
        e,y=E,Y
        target=bytearray(Y)
        target[99]=target[105]=q
        for h in range(17,26):
            i=406+h-324
            c=(target[i]-y[i])*Y[82]%3
            e,y=step(e,1134,h,c),step(y,324,h,c)
        assert y==target and e[:135]==E[:135]
        assert e[135]==2*q*Y[82]%3
    print('sign',s,'three residual choices and three translations passed')


if __name__=='__main__':
    check(1)
    check(2)
