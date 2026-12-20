"""Independent integral ghost recurrence by cubing, using disjoint integer lanes."""
from fractions import Fraction as F
from functools import lru_cache
import csv
def orders(w,K):
    n=len(w)+2
    M=3**(n+1)
    size=(((K+1)*M**2).bit_length()+7)//8
    sz=size*(K+1)
    mask=(1<<(sz*8))-1
    def pack(a):
        return int.from_bytes(b''.join(v.to_bytes(size,'little') for v in a),'little')
    def mul(x,y):
        z=(x*y&mask).to_bytes(sz,'little')
        return [int.from_bytes(z[i:i+size],'little')%M for i in range(0,sz,size)]
    def cube(z):
        a=pack(z)
        return mul(pack(mul(a,a)),a)
    powers=[[1,1]]
    for i,t in enumerate(w+'00',1):
        powers=[cube(x) for x in powers]
        q=3**i
        v=[int(t)]
        raw=[0]*(K+1)
        if q<=K:raw[q]=1
        for h,p in enumerate(powers):
            r=3**h
            for j in range(1,K+1):raw[j]-=r*p[j]
        for z in raw[1:]:
            assert z%q==0
            v.append(z//q%3)
        if i==n-1:a=v
        powers.append(v)
    b=powers[-1]
    return next(j for j,v in enumerate(a) if v),next(j for j,v in enumerate(b) if v!=a[j])
def main():
    families=[]
    for line in open('census.txt'):
        if '->' in line or line.startswith('total'):continue
        r,l,h,b,c,w=line.split()
        x=F(r)
        d,e=orders(w,1800)
        assert min(F(e,d),F(3*d,e))==x
        families.append([str(x),str(3/x),int(l)+int(h),l,h,b,c,w,d,e])
        print(w,d,e,r,flush=True)
    families.sort(key=lambda row:(-row[2],F(row[0])))
    assert len(families)==31 and sum(r[2] for r in families)==31644
    with open('families.csv','w') as f:
        out=csv.writer(f)
        out.writerow('low high words low_count high_count after_gap_count previous_cutoff_count example d e'.split())
        out.writerows(families)
    for w,pair in [('11010121201',(280,540)),('121201001101',(280,504))]:
        assert orders(w,max(pair))==pair
    for seed,B,ks in [('',1,[2,3,4,5,6]),('110100',10,[2]),('1101100',18,[2])]:
        for k in ks:
            w=seed+'10'*k+'110101'
            expected=(B*(32*2**k-12),B*54*2**k)
            print(w,expected,flush=True)
            assert orders(w,max(expected))==expected
    print('All checks passed')
if __name__=='__main__':main()
