"""Build 34-digit rows first, then compare them with the profile forecast."""
from concurrent.futures import ThreadPoolExecutor
from csv import DictReader
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path
from subprocess import check_output
import argparse


def word(m,h):
    return '1'*(6*h-1)+'2'+'1'*(6*(m-h)+3)+'2'


def read(data,n):
    assert len(data)==n+2 and data[-1:]==b'\n' and not data[:-1].strip(b'012')
    return data[:-1]


def prefix(job):
    m,h,part = job
    start = 3*m-2
    r = 3**(start-1)
    n = (6 if part=='X' else 8)*r
    w = word(m,h)[:2*start-(part=='X')]
    path = work/f'{m}-{h}-{part}'
    if not (args.reuse and path.exists()):
        path.write_bytes(check_output([args.ghost,w,'0',str(n)]))
    data = read(path.read_bytes(),n)
    return path,sha256(data).hexdigest()


def advance(w, start, files, B, odd=False):
    out = check_output([args.rows,w,str(start),*files,str(B),*(['--odd'] if odd else [])])
    return read(out,3**(len(w)//2-1)+B)


def make_rows():
    refs = {}
    with (Path(__file__).resolve().parent/'../two-run-excess/results.tsv').open() as stream:
        for d in DictReader(stream,delimiter='\t'):
            if d['center']=='0':
                refs[d['word']] = d
    results = {}
    for m in range(2,6):
        q = 3**(3*m+1)
        B = q//27
        start = 3*m-2
        for h in range(1,m+1):
            w = word(m,h)
            files = [work/f'{m}-{h}-{key}' for key in 'XY']
            v = advance(w,start,files,B)
            assert v[:q]==b'0'*q
            if m<5:
                ref = refs[w]
                # The held-out row was generated with a larger cap at zero.
                if args.reference:
                    data = (Path(args.reference)/f"{ref['a']}-{ref['b']}-0").read_bytes()
                else:
                    data = check_output([args.ghost,w,'0',ref['inclusive_cap']])[:-1]
                assert sha256(data).hexdigest()==ref['sha256']
                assert data[:5*q+B+1]==b'0'*(4*q)+v
            results[m,h]=v[q:]
            first = len(v)-len(v.lstrip(b'0'))
            print('row',m,h,'cap',5*q+B,'first',4*q+first,chr(v[first]),
                  'SHA256 after 5q',sha256(v[q:]).hexdigest(),flush=True)
    return results


def normalized(w,offset,n):
    raw = read(check_output([args.ghost,w,'0',str(offset+n)]),offset+n)
    assert raw[:offset]==b'0'*offset
    return raw[offset:]


def forecast(h):
    r = 3**(3*h-1)
    odd = '1'*(6*h-1)
    if h<=4:
        p = normalized(odd,2*r,r)
        t = normalized(odd+'2',5*r,r//3)
    else:
        # This is a 30-digit prefix, not a pair of 40-digit final words.
        files = [work/f'5-5-{key}' for key in 'XY']
        p = advance(odd+'2',13,files,0,True)
        y = advance(odd+'2',13,files,r//3)
        assert y[:r]==b'0'*r
        t = y[r:]
    support = {i:x-48 for i,x in enumerate(p) if x!=48}
    assert support == {r-r//3**i:(-1)**(i+1)*comb(h,i)%3
                       for i in range(h+1) if comb(h,i)%3}
    # [z^i] P*T^3 through r, then apply the separate endpoint term.
    values = bytearray(r+1)
    parts = []
    for k,x in support.items():
        last = (r-k)//3
        for i in range(last+1):
            values[k+3*i] = (values[k+3*i]+x*(t[i]-48))%3
        parts.append(x*(t[last]-48)%3)
    correction = (1-(t[0]-48)**2)%3
    values[-1] = (values[-1]+correction)%3
    print('profile H',h,'endpoint pieces',parts,'correction',correction,'net',values[-1])
    return [(2*r+i,x) for i,x in enumerate(values) if x]


def compare(results):
    for (m,h),v in results.items():
        assert v[:2*3**m+1] == b'0'*(2*3**m)+b'2'
    pieces = {h:forecast(h) for h in range(1,6)}
    counts = [0]*6
    for m in range(2,6):
        for h,j in combinations(range(1,m+1),2):
            g = 3**(m-h+1)
            cap = 3**(m+2*h)
            early, late = results[m,h],results[m,j]
            assert len(early)==len(late) and len(early)>cap
            delta = [(i,(late[i]-early[i])%3) for i in range(cap+1) if early[i]!=late[i]]
            assert delta == [(i*(g//3),x) for i,x in pieces[h]], (m,h,j)
            L = 3**m
            B = 2*3**(m+2*h-1)
            assert delta[:2]==([(6*L,1),(8*L,1)] if h==1 else [(B+2*L,2),(B+3*L,2)])
            counts[m] += cap+1
            print('pair',m,h,j,'cap',cap,'hits',len(delta),'first two',delta[:2],
                  'endpoint',(late[cap]-early[cap])%3)
    print('shifts by M',counts[2:],'sum',sum(counts))


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('ghost')
    parser.add_argument('rows')
    parser.add_argument('work',type=Path)
    parser.add_argument('--reference',help='full trit files from Vela, checked against Astra digests')
    parser.add_argument('--reuse',action='store_true',help='reuse prefixes from this same run')
    parser.add_argument('--workers',type=int,default=2)
    args = parser.parse_args()
    work = args.work
    work.mkdir(exist_ok=True)
    jobs = [(m,h,k) for m in range(2,6) for h in range(1,m+1) for k in 'XY']
    with ThreadPoolExecutor(args.workers) as pool:
        for path,checksum in pool.map(prefix,jobs):
            print('prefix',path.name,checksum,flush=True)
    compare(make_rows())
