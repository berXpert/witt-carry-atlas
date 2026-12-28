"""Read the four stripped rows printed by ghost.cpp."""
import sys

rows = sys.stdin.read().splitlines()
assert len(rows)==4 and all(len(r)==3645 and set(r)<=set("012") for r in rows)
for i,word in enumerate(("211112122112212","211122122112212")):
    X,Y = rows[2*i:2*i+2]
    assert (int(X[2916]),int(Y[2916]))==(1-i,i)
    # The common multiplier of both rows starts at dilation 3^6.
    out = [0]*730
    for j,b in enumerate("10210220120100"):
        for t in range(729//3**j+1):
            out[t*3**j] += int(b)*(int(X[2187+t])+int(Y[2187+t]))
    assert [v%3 for v in out]==[0]*729+[1]
    print(word,X[2916],Y[2916],729*3**6,out[729]%3)
