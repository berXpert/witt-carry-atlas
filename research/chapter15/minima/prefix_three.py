"""Classify one-erasure costs for the 72 leading variable ternary coefficients."""
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "erasure"))
from coefficients import ghosts, power

L, START, PERIOD = 72, 40, 162
D = (0, 4, 20)  # offsets below D_1, not degrees


def normalize(rows):
    return tuple(bytes((x-y) % 3 for x, y in zip(row, rows[0])) for row in rows)


def states():
    # Four levels past the switch provide an independent overlap check.
    last = START+4
    rows = defaultdict(list)
    stable = set()
    for j, _, f in ghosts(3, last, 3, 2*last+1+L):
        assert f[1:6] == bytes([2, 2, 0, 2, 2])
        rows[j].append(f[2*j+1:2*j+1+L])
        if j >= START-3:
            stable.add(f[1:L+1])
    assert len(stable) == 1
    f = stable.pop()
    assert f[:5] == bytes([2, 2, 0, 2, 2])
    data = {j: normalize(v) for j, v in rows.items()}

    # Three convolutions, each coefficient bounded by 4*L.
    # Pack with radix 2^16 and take residues only after the sum.
    assert 3*4*L < 65536
    def pack(v):
        return int.from_bytes(b''.join(x.to_bytes(2, "little") for x in v), "little")

    kernels = []
    for h in (1, 2, 3):
        shift = 3**h-1-2*h
        v = power(f, 3**h-1, 3, L-shift)
        kernels.append(pack([0]*shift+[(-a) % 3 for a in v]))

    def step(parts):
        acc = sum(k*pack(v) for k, v in zip(kernels, parts))
        return bytes(((acc >> (16*d)) & 65535) % 3 for d in range(L))

    for n in range(START+1, START+PERIOD+1):
        nxt = tuple(step(parts) for parts in zip(data[n-1], data[n-2], data[n-3]))
        if n <= last:
            assert nxt == data[n]
        data[n] = nxt
    for j in range(START-2, START+1):
        assert data[j] == data[j+PERIOD]
    return data


def solve(rows):
    assert len(rows) == 27 and all(len(x) == L for x in rows)
    cols = list(zip(*rows))

    def injective(ds):
        return len(set(zip(*(cols[d] for d in ds)))) == 27

    # All pairs at pivot distance one need a second distinguishing degree.
    assert injective(D)
    edges = [(x, y) for x, y in combinations(rows, 2) if sum(x[d] != y[d] for d in D) == 1]
    assert len(edges) == 81
    masks = {d: sum((x[d] != y[d]) << k for k, (x, y) in enumerate(edges))
             for d in range(L) if d not in D}
    full = (1 << len(edges))-1
    assert full not in masks.values()
    backup = next((a, b) for b in masks for a in masks if a < b and masks[a] | masks[b] == full)
    assert backup[1] <= 25
    assert all(len(set(zip(*(cols[d] for d in s)))) == 27 for s in combinations(D+backup, 4))

    # Any 4-probe solution must have balanced columns and bijective triples.
    balanced = [i for i, col in enumerate(cols) if max(Counter(col).values()) == 9]
    triples = {s for s in combinations(balanced, 3) if injective(s)}
    best = next((s for s in combinations(balanced, 4)
                 if all(u in triples for u in combinations(s, 3))), ())
    return backup, best


def main():
    rows = states()
    winners = []
    print("n backup_offsets replacement_offsets_or_dash")
    for n in range(4, START+PERIOD+1):
        backup, best = solve(rows[n])
        print(n, *backup, *(best or ("-",)))
        if best:
            winners.append(n)
    # Cost pattern only. The full state may have a longer period.
    residues = {3, 6, 7, 15, 25, 42, 52, 57, 60, 61, 79}
    assert winners == [n for n in range(4, START+PERIOD+1)
                       if n != 7 and n % 81 in residues]
    print("early", [n for n in winners if n <= START])
    print("cycle", [n for n in winners if n > START])
    print("PASS direct through 44, return 40 to 202 including all three lags")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
