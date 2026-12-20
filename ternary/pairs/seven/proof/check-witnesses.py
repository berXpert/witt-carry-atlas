"""Recheck shortest examples by direct integer ghost recursion, without state merging."""
import csv
from pathlib import Path

def response(word, cutoff):
    digits = [1] + [int(a) for a in word] + [0]
    modulus = 3 ** len(digits)
    bits = ((cutoff+1)*modulus**2).bit_length()
    mask = (1 << bits)-1
    low = (1 << (bits*(cutoff+1)))-1
    def mul(x,y):
        z = x*y & low
        return sum((((z >> (bits*j)) & mask) % modulus) << (bits*j)
                   for j in range(cutoff+1))
    powers = [1 + (1 << bits)]
    for n in range(1,len(digits)):
        powers = [mul(mul(z,z),z) for z in powers]
        q = 3**n
        out = digits[n]
        first = None
        for j in range(1,cutoff+1):
            r = int(j == q) - sum(3**i*((z >> (bits*j)) & mask)
                                   for i,z in enumerate(powers))
            if r % q: raise ArithmeticError('Ghost division failed')
            c = r//q % 3
            out += c << (bits*j)
            if c and first is None:first = j
        powers.append(out)
    return first

if __name__=='__main__':
    count = 0
    with Path(__file__).with_name('orders.csv').open() as src:
        for row in csv.DictReader(src):
            if row['status']=='present':
                k = int(row['order'])
                if response(row['interior'],k)!=k:raise ValueError(row)
                count += 1
    print(count,'examples confirmed by direct ghost addition')
