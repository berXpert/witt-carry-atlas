from pathlib import Path
def neg(w):return w.translate(str.maketrans('12','21'))
def roots():
    for line in (Path(__file__).resolve().parents[1]/'filter/gate.txt').read_text().splitlines():
        if line.startswith('23 '):
            _,v,label,s,l=line.split()
            yield v,int(s),int(l)
ends=('11122','11222','12201','21102','22111','22211')
if __name__=='__main__':
    for v,s,l in roots():
        for e in ends:
            print(v+e)
            print(neg(v+e))
