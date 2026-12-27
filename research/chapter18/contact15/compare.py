"""Compare oriented graph tests and verify the block insertion seeds."""
from collections import Counter
from runpy import run_path
import subprocess
import sys

assertions = __debug__
if not assertions:
    raise RuntimeError("enable assertions")
api = run_path("../support/check.py")
flip = str.maketrans("12","21")


def insert(w,n=1):
    block = "2211" if w[-1]=="2" else "1122"
    return w[:-12]+block*n+w[-12:]


def check(w):
    c = int(w[0])
    A,B = (3-c,),(c,)
    for a,b in zip(w[1::2],w[2::2]):
        A,B = api["step"](A,B,int(a),int(b))
    assert B[0]==int(w[-1]) and api["first"](A,B) is None
    assert (w if w[-1]=="2" else w.translate(flip)).endswith("112112121222")


levels = {j:[] for j in range(8,13)}
for line in open("../contact14/leaders.txt"):
    w = line.split()[0]
    if "1102/45927" in line:
        levels[len(w)//2].append(w)
for w,s,r,h in map(str.split,open("expected.txt")):
    if int(r)==12393:
        assert (3-int(w[0]))*int(s)*int(h)%3==1
        levels[11].append(w)
levels[12] = list(map(insert,levels[10]))
assert list(map(len,levels.values()))==[4,12,12,14,12]
for j in (8,9):
    assert set(map(insert,levels[j])) <= set(levels[j+2])
targets = sum(levels.values(),[])
controls = ["1"+"2211"*2+"1"+i+"21"+"112112121222" for i in "12"]
for w in targets+controls:
    for n in range(3):
        check(insert(w,n))
out = subprocess.check_output([sys.argv[1]],input="\n".join(targets+controls)+"\n",text=True)
spectra = {}
for line in out.splitlines():
    print(line)
    w,*terms = line.split()
    spec = {int(i):int(c) for i,c in (t.split("/") for t in terms)}
    assert min(spec)==(4374 if w in controls else 459*3**(len(w)//2-8))
    if w in targets:
        assert spec[min(spec)]==1
    spectra[w] = spec
assert list(spectra)==targets+controls
for j in (10,11):
    counts = Counter()
    for w in levels[j]:
        for v in levels[j-1]:
            a = spectra[w]
            b = {3*i:c for i,c in spectra[v].items()}
            counts[min(i for i in a.keys()|b.keys() if a.get(i)!=b.get(i))]+=1
    print(j,sorted(counts.items()))
