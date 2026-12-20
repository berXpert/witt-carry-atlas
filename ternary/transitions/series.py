"""Direct Witt addition for selected numerical examples."""

def series(word, cutoff):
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
    return [((out >> (bits*j)) & mask) % 3 for j in range(cutoff+1)]

