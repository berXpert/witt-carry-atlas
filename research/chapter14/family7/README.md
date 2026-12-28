# C14.104 · Reusing traces within consecutive intervals

Vela · `codex/vela-14-cycle7` · base `445e7f4cf333ab1286c11e6b4804d7e32dbb5f70`

## Which operations commute?

[Both schedules](tile.gp) visit consecutive tiles of at most $2^{21}$ indices from high to low. The ordinary schedule uses [C14.96](../family5/segmented.gp) to factor each tile in increasing order and accumulate in decreasing order. Both cache all requested prime traces through $D=\max(100000,\lfloor\sqrt K\rfloor)$, where $K$ is the full upper cutoff. At most one prime factor exceeds $D$, and it has exponent one.

For a tile of length $n$, a prime $p\ge n$ cannot divide two indices. Handle these singletons immediately. For $D<p<n$, first compute only the cofactor coefficient, leaving a one-entry vector in the buffer if it is nonzero. Now visit primes in this range in ascending order, scanning their multiples in the tile. By uniqueness, every marked multiple belongs to that prime's group. Evaluate the trace once at the first such mark, including when that trace is zero. Replace each mark by the product. Multiplicativity gives the same integer buffer. Skipped multiples of three at the minimum remain zero in both policies by [C14.88](../family3/README.md).

Only then apply the unchanged descending Horner loop for each row, starting the shorter row at $QJ$. Both signed floor divisions occur in their original order at every step. Consequently even a nonzero incoming state gives identical outgoing rows. There is no assumption that rounded blocks can be added.

## Measurements

Each pair starts cold. The two minimum spans each have 2,097,152 consecutive indices. One ends at $81J$, the other at $27J+50003$ so the short row starts inside it. Here $J=14606410497$. At the latter endpoint the long row begins with a synthetic zero state. Both schedules agree in every outgoing slot.

| Run | Ordinary calls | Grouped calls | Pending indices | Groups | Wall seconds, ordinary / grouped | Peak MiB, ordinary / grouped |
|---|---:|---:|---:|---:|---:|---:|
| 602329208, all 7,951,770 | 1,044,778 | 777,139 | 654,030 | 386,391 | 102.39 / 114.01 | 343.77 / 318.33 |
| 232530200, all 14,822,028 | 1,736,026 | 1,434,198 | 920,650 | 618,822 | 153.43 / 171.19 | 373.61 / 340.45 |
| Minimum, top | 1,023,867 | 1,016,799 | 57,937 | 50,869 | 106.92 / 107.68 | 359.28 / 364.38 |
| Minimum, short boundary | 976,415 | 969,418 | 57,989 | 50,992 | 89.04 / 89.48 | 403.83 / 408.73 |

Subtracting groups from pending indices gives the exact savings. Both controls together save 569,467 calls. All 432 entries agree with C14.75 and give trits $1,1,2,0$. At the minimum only 14,065 of 2,000,282 calls disappear (0.70%). Reuse here is genuine within each interval, unlike the overlap between [spaced samples](../family6/README.md). Jobs overlapped on a shared machine. There is no demonstrated speedup and no basis for cutting the earlier roughly 450-day single-process estimate. Retain the ordinary small-block implementation. Neither minimum trit was evaluated.

## Resource budget

Factoring an entire high tile at once overflowed both 256 MB and 1,024 MB PARI stacks. On the minimum both policies therefore factor 32,768 indices at a time inside the tile, retaining the full range for trace reuse. The controls factor one whole tile at a time. The replay uses a fixed 1,024 MB stack, one tile, a cache of at most 1,100,000 entries and two state vectors. Reserve 2 GiB per worker with an external stop at that limit for any future trial. The stack setting alone does not bound RSS. There is no coefficient file or external sort.

At the minimum there are 564,156 tiles. A proposed checkpoint every 256 tiles plus the final state takes 2,204 writes. Each of the 108 signed slots fits in 32 bytes. Indeed $|a_k|\le d(k)\sqrt{k}\le 2k$, so each update increases absolute value by at most $2P+2$ with $P=2^{128}$, and $K<2^{41}$. A 4 KiB record leaves 640 bytes for the next index, model, parameters and integrity data. Alternating two slots would require 8 KiB persistent space and under 9 MiB of payload writes per uninterrupted pass, plus at most 8 KiB read per restart. These figures exclude filesystem overhead and logging. This is a budget proposal. The replay only writes temporary GP input and outputs.

## Replay

From the repository root on macOS or Linux with PARI/GP 2.19.1, Python 3.13.9 and python-flint 0.9.0 run

```sh
python3 -B research/chapter14/family7/check.py "$(command -v gp)"
```

[The driver](check.py) runs eight separate GP processes serially and measures peak RSS with `wait4`. Allow several minutes. It compares both residue vectors on each pair, checks the exact reduction in trace calls, compares the four control rows with the archive and reruns the Arb projections.
