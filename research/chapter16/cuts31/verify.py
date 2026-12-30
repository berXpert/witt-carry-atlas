"""Build the common rectangular certificate and verify both ternary minors."""
from hashlib import sha256
from math import log2
from pathlib import Path
import sys
from blocks import cached, missing


def certificate(rows, require_full=True):
    # Encode +1 and -1 in disjoint masks with column zero at the low bit.
    basis = {}
    order = []
    det = 1
    for row in rows:
        p = sum(1 << j for j, x in enumerate(row) if x == 1)
        m = sum(1 << j for j, x in enumerate(row) if x == 2)
        while p | m:
            lead = (p | m) & -(p | m)
            j = lead.bit_length()-1
            if j not in basis:
                if m & lead:
                    det = -det
                    p,m = m,p
                if sum(k>j for k in order)%2:
                    det = -det
                basis[j] = p,m
                order.append(j)
                break
            a,b = basis[j]
            if p & lead:
                a,b = b,a
            z,w = ~(p | m), ~(a | b)
            p,m = (p&w)|(a&z)|(m&b), (m&w)|(b&z)|(p&a)
        else:
            if require_full:
                raise ValueError('Dependent row')
    return det%3, sorted(order)


def compressed(records):
    row = [1]+records[0][:6]
    for i in range(7,13):
        row.extend(r[i-1] for r in records[::3**(12-i)])
    row.extend(x for r in records for x in r[-3:])
    assert len(row)==736
    return row


def report(rows):
    assert len(rows)==729 and all(len(r)==736 and 0 <= min(r) and max(r)<=2 for r in rows)
    for j, data in [(5,rows[::3]),(6,rows)]:
        d, ci = certificate(data)
        assert len(ci)==3**j
        print('cut', j, 'rank', len(ci), 'det', d)
        if j==5:
            print('last column',max(ci),'earlier omissions',
                  *sorted(set(range(max(ci)))-set(ci)))
        else:
            print('column omissions',*sorted(set(range(736))-set(ci)))
    def rank(data):
        return len(certificate(data,False)[1])

    intercepts=rank([row[250:] for row in rows])
    scalar=rank([[1]+row[250:] for row in rows])
    earlier=rank([row[:250] for row in rows])
    print('cut 6 last alone', intercepts, 'with constant', scalar)
    print('cut 6 restricted earlier span', earlier, 'last gain', len(rows)-earlier)
    print('cut 5 last alone', rank([row[250:] for row in rows[::3]]))
    ranks = [min(3**j,j+1+(3**(13-j)-1)//2) for j in range(1,13)]+[13]
    cost = sum(map(log2,ranks))
    print('all ranks',*ranks)
    print('cost',round(cost,6),'fraction',round(cost/(91*log2(3)),6))


def digest(file):
    print(file.name,sha256(file.read_bytes()).hexdigest())


def legacy(path):
    sections = [('table13','offset13', [*range(36),*range(81,99),
                                       *range(243,270),*range(513,540)]),
                ('extra13','more13',[27*i for i in range(27) if i not in (0,1,3,9,19)])]
    groups={}
    for raw, off, xs in sections:
        digest(path/raw)
        digest(path/off)
        rows = [list(map(int,v)) for v in (path/raw).read_text().splitlines()]
        shifts = [tuple(map(int,v.split())) for v in (path/off).read_text().splitlines()]
        assert len(rows)==243*len(xs) and 3*len(shifts)==len(rows)
        for t,x in enumerate(xs):
            block=rows[243*t:243*t+162]
            for y,r in enumerate(block):
                k,a,b=shifts[81*t+y//3]
                assert k==81*x+y//3
                r[11]=(r[11]+a)%3
                r[12:] = [(v+b)%3 for v in r[12:]]
            groups[x]=block
    assert sorted(groups)==cached()
    return groups


def compare(path, groups):
    early=[list(map(int,line)) for line in (path/'early13').read_text().splitlines()]
    assert len(early)==6561
    for x,group in groups.items():
        assert len(group)==162
        for y,r in enumerate(group):
            assert len(r)==15 and min(r)>=0 and max(r)<=2
            row=early[9*x+y//27]
            assert row[:8]==r[:8] and (row[8]-y//9%3)%3==r[8]
            for i in (10,11):
                place=3**(11-i)
                digit=y//place%3
                assert (group[y-y%(3*place)][i-1]+(-1)**(14-i)*digit)%3==r[i-1]
    print('checked triples',162*len(groups))


def assemble(previous, folder):
    data=legacy(previous)
    digest(previous/'early13')
    digest(folder/'added13')
    records=[list(map(int,s)) for s in (folder/'added13').read_text().splitlines()]
    assert len(records)==162*len(missing())
    for i,x in enumerate(missing()):
        data[x]=records[162*i:162*(i+1)]
    compare(previous,data)
    rows = [compressed(data[x]) for x in range(729)]
    target=folder/'rect.txt'
    target.write_text(''.join(''.join(map(str,r))+'\n' for r in rows))
    return target


if __name__=='__main__':
    if not __debug__ or len(sys.argv) not in (1,3):
        raise SystemExit('Enable assertions. Optional arguments are CYCLE29 and WORK.')
    target=(assemble(*map(Path,sys.argv[1:])) if len(sys.argv)>1
            else Path(__file__).with_name('rect.txt'))
    digest(target)
    report([list(map(int,line)) for line in target.read_text().splitlines()])
