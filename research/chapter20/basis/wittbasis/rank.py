"""Exact characteristic-zero rank for the Chapter 20 modular examples.

Evaluate only whether a frequency vanishes, using integer sums. No tolerance
or dense matrix is involved. See FINDINGS.md for the anti-triangular proof.
"""
from collections import Counter
from operator import index


def _zero(wave, power, alternating):
    # Primitive roots of order 2*3**k are negatives of those of order 3**k.
    period = 3**power
    coeff = [0]*period
    for j,v in enumerate(wave):
        coeff[j % period] += -v if alternating and j%2 else v
    if period == 1:
        return coeff[0] == 0
    t = period//3
    return coeff[:t] == coeff[t:2*t] == coeff[2*t:]


def partner_rank(bits, *, details=False):
    """Exact rank over R of bits[i*j % n] for n=3**m, bits[0]=0.

    With details=True also return extra nullity by frequency order.
    The zero address itself always accounts for one missing dimension.
    """
    n = len(bits)
    if not n or index(bits[0]) != 0:
        raise ValueError("requires a zero at address zero")
    waves = []
    q = 1
    while q < n:
        q *= 3
        if n % q:
            raise ValueError("expected side 3**m")
        x = 1
        wave = []
        for _ in range(2*q//3):
            wave.append(index(bits[n//q*x]))
            x = (x*2) % q
        waves.append(wave)
    loss = Counter()
    for power in range(len(waves)):
        multiplicity = 1 if power == 0 else 2*3**(power-1)
        for alternating in (False,True):
            order = (2 if alternating else 1)*3**power
            for wave in waves[power:]:
                if not _zero(wave, power, alternating):
                    break
                loss[order] += multiplicity
    rank = n-1-sum(loss.values())
    return (rank,dict(loss)) if details else rank
