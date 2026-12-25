"""Exact ranks of the Chapter 15 numeric probes on all ternary inputs."""
from math import log2
from pathlib import Path
from subprocess import check_output
from concurrent.futures import ThreadPoolExecutor
import sys


def rank(table, cut):
    # Pack one coefficient per byte. Suffix comes before probe in column order.
    width = len(table)//3**cut
    length = width*len(table[0])
    reduce3 = bytes(k%3 for k in range(256))
    basis = {}
    for i in range(0,len(table),width):
        row = b''.join(table[i:i+width])
        while (tail:=row.lstrip(b'\x00')):
            j = length-len(tail)
            x = int.from_bytes(row,'little')
            if j not in basis:
                if tail[0]==2:
                    x = int.from_bytes((2*x).to_bytes(length,'little').translate(reduce3),'little')
                basis[j] = x
                break
            # Before reduction every byte is at most 2 + 2*2 = 6.
            row = (x+(3-tail[0])*basis[j]).to_bytes(length,'little').translate(reduce3)
    return len(basis)


def verify(table,n):
    assert len(table)==len(set(table))==3**n
    assert all(len(r)==n and max(r)<=2 for r in table)
    for i in range(n):
        size = 3**(n-i-1)
        slope = (-1)**(n-i)
        for j in range(0,len(table),3*size):
            for k in range(3*size):
                assert table[j+k][i]==(table[j][i]+slope*(k//size))%3
    ranks = [rank(table,j) for j in range(1,n+1)]
    bound = [min(3**j,j+1+(3**(n-j)-1)//2) for j in range(1,n)]+[n]
    print(n,len(table),*ranks,'|',f'{sum(map(log2,ranks)):.6f}',flush=True)
    assert ranks==bound,(ranks,bound)
    if n<=6:
        old = (Path(__file__).resolve().parents[1]/'cost/probes.txt').read_text().splitlines()
        assert list(map(int,old[n-1].split('|')[0].split()))==[n,len(table),*ranks]


def read(data):
    return [bytes(v-48 for v in row) for row in data.splitlines()]


if __name__=='__main__':
    for n in range(1,int(sys.argv[2])+1):
        jobs = [a+b for a in '012' for b in '012'] if n>=7 else ['']
        with ThreadPoolExecutor(max_workers=9) as pool:
            data = b''.join(pool.map(lambda p: check_output([sys.argv[1],str(n),p]),jobs))
        verify(read(data),n)
