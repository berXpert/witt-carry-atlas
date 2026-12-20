"""Query the exact pair graph or the separate first-order table from this directory."""
from atlas import get
import csv,sys
a,P,U,Z,w=get(243)
def label(x):
    return str(x) if x<=243 else '>243'
def lookup(d,e):
    assert d>0 and e>0
    if max(d,e)>243:raise ValueError('Pair outside the computed square.')
    word=P.get((d,e))
    return 'Impossible' if word is None else 'Attained by '+(word or 'the empty word')
def first(d):
    rows=list(csv.DictReader(open('first-orders.csv')))
    if d==729:return 'Impossible by the combined weight exclusions.'
    if not 1<=d<=287:raise ValueError('Outside the first-order table.')
    row=rows[d-1]
    return 'Impossible' if row['attainable']=='no' else 'Attained by '+(row['interior'] or 'the empty word')
def read(word):
    i=0
    for c in word:
        if c not in '012':raise ValueError('Expected ternary digits.')
        i=a[i][2+int(c)]
    return tuple(map(label,a[i][:2]))
if __name__=='__main__':
    for arg in sys.argv[1:] or ('7,8','63,72','d=257','w=1011','w=1022'):
        if arg.startswith('w='):out=read(arg[2:])
        elif arg.startswith('d='):out=first(int(arg[2:]))
        else:out=lookup(*map(int,arg.split(',')))
        print(arg,out)
