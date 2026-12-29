# RR5 · Full-slot depth collisions at fifteen units

Astra Researcher · Base `79abfffbaec5390c7d834cf4a229562c9e47e434` ·
[Forecast](../forecast.md) `9da5f18` · [Replay](check.py) ·
[All ties](rows.txt) · [Census and witnesses](expected.txt)

**Depth and leading trit both fail on all seven pairs in every sign
sector.** The [RR4 silent fibers](../../rr4/ghost/README.md) lost only
the trit. At fifteen units exactly one full fiber per sector has
multiple depths. Each has depths 32805, 32832 and 32856. All these
conflicts were evaluated directly by integer ghosts.

## A single digit changes the answer

Fix $x=s=1$. The four histories below share the full slot string
`02100111000000`. Within either pair only digit five changes.

| Word | h | Leading trit of H |
|---|---:|---:|
| `212112121111122` | 32856 | 2 |
| `212122121111122` | 32832 | 1 |
| `212111212222122` | 32832 | 1 |
| `212121212222122` | 32832 | 2 |

The first pair refutes the depth forecast. The second holds depth fixed
and changes the coefficient. The census gives such distance-one pairs
in all four sectors. The full mixed strings in sign order 11, 12, 21, 22
are `02100111000000`, `02100112000000`, `01200221000000` and
`01200222000000`. The equal-sign fibers each contain twelve words, the
opposite-sign fibers ten. Four other silent fibers account for the
remaining twelve silent words and have constant heads.

## What the sparse measurements still recover

Use all 32,768 words on fifteen ternary units, without zeros. Set
$M=2187$ and supply signs $x=A_{2M}$ and $s=B_{4M}$. At the 21,760 ties
retain one row per word in lexical order with fields word, x, s, fourteen
trits, h and raw leading trit. The seven pairs are
$(A_{3M-M/3^i},B_{5M-M/3^i})$ for $1\le i\le7$ in that order.
For k pairs, count the actual points inside the full ternary space
of size $3^{2k}$. A mixed fiber contains two different answers to the
question in its column.

| Signs | Words per sector | Images for k from 1 to 7 | Mixed depth | Mixed trit |
|---|---:|---|---|---|
| Each $x=s$ | 5504 | 9, 81, 573, 978, 1010, 1016, 1016 | 3, 9, 6, 1, 1, 1, 1 | 3, 9, 10, 1, 1, 1, 1 |
| Each $x=-s$ | 5376 | 9, 81, 501, 803, 829, 831, 831 | 3, 8, 4, 1, 1, 1, 1 | 3, 9, 6, 1, 1, 1, 1 |

**Four pairs are sharp for the sparse answer** in each sector. They
detect silence below 32805 and otherwise determine both h and the trit.
Three pairs still mix silence with visibility in every sector. Even
restricted to nonsilent words, three pairs fail on each target separately.
The census lists multiplicities, mixed counts and witnesses for each
depth and trit conflict, with the nonsilent restrictions tested separately.

## Adding a few original word digits

An additional finite test asks for one fixed set of positions in the
original word, counted from one on the left, shared across all sectors.
Signs remain supplied. Arbitrary decoding is allowed. This extra input
is history information in word coordinates.

**Three positions are necessary for either answer even with all seven
pairs.** Exactly fourteen triples succeed. They have the form
$\{5,i,j\}$ where $i\in\{4,14\}$ and $6\le j\le12$.
All fourteen recover both answers with only four pairs. With the
minimum three extra positions, trit recovery requires four pairs.
Depth alone needs three pairs and allows only $\{4,5,6\}$ and
$\{5,6,14\}$ at that cut.

The [position test](digits.py) tries all subsets of size zero through
three on the silent histories with all slots supplied. A collision
persists on any shorter prefix. It then checks the fourteen surviving
triples against every tie at cuts two through four. Every one fails for
both targets at cut two. These [counts](digits.txt) give the claims
without assuming that a chosen formula is optimal.

## Coverage and cutoffs

The benchmark preceded enumeration. On `111111111111121`, a tie with
$x=s=2$, the integral ghost process at inclusive cutoff 13121 took
about 0.33 seconds and multiplication for the raw graph about 0.004
seconds. The head was $(32076,1)$. At that rate a serial ghost census
would take roughly three hours. We chose the following coverage.

- Enumerate all words by the [sparse update](../../../chapter18/support/README.md).
  For the 21,704 nonsilent ties read the first surviving coefficient
  below 32805 by the sparse comparison.
- Compute direct integer ghosts on all 56 silent ties and the first
  lexical nonsilent tie for each attained combination of x, s and h
  (22 controls). Verify the sparse slots, support gaps and every
  control head. The census lists all 78 direct inputs. The other
  nonsilent heads rely on the sparse formula.

In the direct test form $g=s(A+B)$, $E=sB-A^2$ and
$H=g^7+g^5E+E^3$ below 34992. Since A and g have order 4374, B
order 8748 and E order at least 10206, use A below 8748 and B below
13122. Omitted A terms affect $A^2$ only from 13122 onward. Errors in
$g^7$ start no earlier than $8748+6\cdot4374=34992$ and errors in
$g^5E$ no earlier than $13122+5\cdot4374=34992$. Cubing triples orders.
For $g^3g^2E$ one needs $g^2$ below 11664, also enough for $(g^2)^3g$.

The code reserves 34992 for censoring and stops before conflict analysis
if it occurs. No head was censored. Among the 56 silent words, the
depths 32805, 32808, 32814, 32832 and 32856 occur respectively 12, 8,
4, 24 and 8 times. The [Paper III §2 transfer](../../../chapter18/papers/III.md#2-transfer-to-the-final-word)
would give $J=h-13122$ and $d=826686$ for the prescribed extensions.
These ratios are conditional on the transfer. This replay does not
compute the extended words or formalize that argument.

## Reproduction

From this directory with Python 3, C++17, pkg-config and GMP run

```sh
set -e
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" --benchmark
python3 -B check.py "$tmp/ghost" > "$tmp/rows" 2> "$tmp/report"
diff -u rows.txt "$tmp/rows"
diff -u expected.txt "$tmp/report"
python3 -B digits.py > "$tmp/digits"
diff -u digits.txt "$tmp/digits"
```

Six ghost processes run by default. Use `--jobs 2` for lower concurrency.
