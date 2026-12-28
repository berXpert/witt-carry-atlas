"""Extend the two reduced controls with the next nine-unit coefficient."""
from pathlib import Path
from runpy import run_path
import sys

machine = run_path('../../../exploration/coverage08.py')['Machine']
def choose(n,k):
    a = cache.setdefault(n,[1])
    while len(a)<=k:
        a.append(a[-1]*(n-len(a)+1)//len(a))
    return a[k]
cache = {}
machine.__init__.__globals__['comb'] = choose
m = machine(815)
extra = []
for word in ('211112122','211122122'):
    state = m.root
    for digit in word:
        state = m.step(state)[int(digit)]
    b = (m.lift(m.step(state)[0][0])[815]-m.lift(state[0])[815])%3
    extra.append(b)
    print(word,'B9[491]',b)

def change(src,old,new):
    assert src.count(old)==1, old
    return src.replace(old,new)

# Reuse the prior control, including its C++ input construction.
program = Path('../cost34/controls.py').read_text().split('expected=')[0]
exec(program[:program.index('with TemporaryDirectory')])
src = change(src,'Row A2=mul(A,A,490)',f'B[491]=index==267?{extra[0]}:{extra[1]}; Row A2=mul(A,A,491)')
src = change(src,'add(U,A2,0,-i,490)','add(U,A2,0,-i,491)')
src = change(src,'U2=mul(U,U,490)','U2=mul(U,U,491)')
src = change(src,'for(int shift:{0,1,2}){','{')
src = change(src,'for(int t=653','for(int t=654')
src = change(src,'P[653]=shift;', 'std::cerr<<prefix<<" R[653] "<<P[653]<<"\\n";')
src = change(src,'2916,2,3416','2916,2,3417')
exec(program[program.index('with TemporaryDirectory'):].replace('.stdout.splitlines()', ''))
print(results.stderr,end='')
expected = Path(sys.argv[2]).read_text().splitlines()
actual = results.stdout.splitlines()
assert len(actual)==len(expected)==4
for i,(a,b) in enumerate(zip(actual,expected)):
    n = 3418 if i%2 else 3132
    assert a[:n]==b[:n],next(j for j in range(n) if a[j]!=b[j])
    print((1068,1132)[i//2],'XY'[i%2],'through',n-1,'last',a[n-1])
