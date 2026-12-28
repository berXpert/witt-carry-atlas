# K5 · Signed contact from a nine-unit cut

Paper III research note · [Forecasts](prediction.md) · [Optimal simultaneous probes](probes.md) · [K4](../k4/README.md) · [Roadmap](../ROADMAP.md)

At nine units **two additional ternary digits are necessary and
sufficient as unrestricted memory above the signed ratio** on the
domain below. A single trit sufficed at the five-unit cut in K4.
Here nine distinct future functions occur over one ratio. Direct
measurement is a separate cost. At the sharp common precision,
seven fixed coefficient readings suffice and no six do. We give
a five-linear-reading decoder.

The [second result](probes.md) is independent of the word sample.
At width m at least three, simultaneous identification of the K4
negative state takes exactly $3^m$ unsigned probes or
$\lceil3^m/2\rceil$ signed probes, even when x is unknown.

## 1. Domain and use

Take 0 through 4 initial zeros and nine arbitrary units. Read at
that cut, then receive only the subsequent unit pairs. No earlier
digit or zero count is supplied to the decoder. Use the prescribed
[K1 entrance](../README.md) for each recognized tie.

* At 2, 3 and 4 further pairs (13, 15 and 17 total units) include
  **every tie**, with a separate nontie answer. The positive
  comparison ends below $15M+460$ in H at final scale M.
* At 6 or more further pairs use [K2 eligibility](../k2/README.md)
  with its recognition symbol and cutoff $15M+54M/729$.
  The number of further pairs is unbounded here.
* Other stops, including nineteen units, are outside this domain.

Return the normalized offset $r/M$, the centered C trit and
$J/d=(9+r/M)/378$. The normalized difference trit is minus
the C trit. The ratio uses K4's intrinsic sparse slots. Additional
linear readings are in the original word parameter.

The [decoder](lookup.py) uses standard Python and the saved
[lookup](lookup.json) and [K2 table](../k2/signed.json).
From the contact-class directory:

~~~python
from k5.lookup import measure, store, decode
# A and B indexed by absolute degree at the nine-unit cut
saved = store(measure(A, B))  # six ratio/sign trits and two local trits
answer = decode(saved, suffix)
~~~

For an already measured input run
`python3 -B k5/lookup.py 21111100210 211221212111`.
The result is $(1/27,1,122/5103)$. The table assumes a genuine
sample input. It does not check whether arbitrary jets come from
words.

## 2. What the ratio leaves undecided

Start with K4's common suffix `1112211221212111`. Moving its
first four units to the measurement side leaves `211221212111`.
The decoder sees the same first six trits on all three inputs.

| Five-unit seed | Nine-unit observation | $r/M$ | C trit |
|---|---|---:|---:|
| `11122` | `21111112202` | 2/81 | 2 |
| `12211` | `21111100210` | 1/27 | 1 |
| `012211` | `21111102002` | 2/81 | 1 |

For each nine-unit history store, for the proof only, its K2 state
after consuming the next two pairs from the five-unit start and
its early silent suffix dictionary. This dictionary gives suffix,
offset and C trit whenever the negative test clears at an early
stop. On a fixed signed ratio fiber, nontie membership, the silent
suffix set and every earlier negative result are determined by
[K4](../k4/README.md). Thus the two stored objects suffice for all
future outputs. Two differing dictionary entries witness a conflict
on an actual common tie. For distinct K2 states the replay explores
the finite product of their transition graphs. It finds a conflicting
pair of eligible answers in every required case, even if disagreement
on membership is ignored. Hence the same lower bounds hold under
the promise that the supplied suffix qualifies.

For the 2,560 histories there are 118 signed ratio keys. Equality
through ratio degree eight decides rational equality by cross
multiplication of degree-four polynomials. Already degree four
gives the same partition on these inputs.

| Target | Ratio keys with one answer function | Largest number of functions over a key | Conflicting unordered pairs within keys |
|---|---:|---:|---:|
| K2 stops | 112 | 9 | 21,124 |
| Early stops | 94 | 4 | 2,238 |
| Combined | 88 | 9 | 23,362 |

The early conflicts all have equal K2 states. Reusing that state
alone misses them. For example `00211211111` and `0211211112`
with suffix `11212121` produce $(r,C_r)=(153,1),(81,2)$.
This also gives unequal depths. Number the distinct combined
functions separately in each fiber from 0 through at most 8.
The maximum proves the two-trit memory claim, allowing arbitrary
encoding and the ratio as side information. It does not say two
linear readings suffice. Among the 55 reachable late K2 states,
the ratio reduces the largest conditional choice to nine.

## 3. What must be measured

For common inclusive surplus d allow A through $243+d$ and B
through $405+d$, keeping the signed ratio available. Among
target-conflicting pairs within each ratio fiber, compute the
first difference of either response on this scale. The largest
such d is 10 for early stops and 11 for K2 and combined stops.
At d=10 the combined lower witness `0211112212`, `211122212`
still agrees. Appending `12211221212111` gives K2 answers
$(18,2)$ and $(27,1)$ in units $M/729$. The [replay](read.txt)
includes the conflict counts and the early lower witness above.

At d=11 the unique smallest fixed coefficient set is
$$
 (a,b,c,d',e,f,g)=(A_{216},A_{251},A_{252},A_{253},A_{254},B_{408},B_{414}).
$$
The decoder uses the five trits
$$
 a,\quad c-b,\quad e-d'+b,\quad f-d'-b,\quad g-d'
$$
after $x,R_0,\ldots,R_4$. Its 1,009 observed keys lead to
109 distinct stored pairs of late state and early dictionary.
The full ratio through degree nine is recovered by table on
these inputs for the early negative test. The replay checks
that the measured key agrees with the digit-derived key on every
row. All dictionary entries and late states are compared. For
each ratio it also checks every early suffix against the sparse
negative test.

**Finite lower bounds.** Keep the support of every conflicting
response difference. A successful coordinate set must hit each
support. Discard supersets and branch on each possible member
of the first unhit support, retaining all smallest solutions.
This exhausts the possibilities. Five singleton supports already
force five of the seven readings.

On the selected seven coordinates, the five linear readings
are optimal. In projective direction space 106 directions avoid
all projected conflicts. Any map to four trits would have a
kernel containing a three-dimensional subspace of safe directions.
The replay exhausts candidate bases with unit first nonzero
coefficient and decreasing pivot index, checking the whole span
at each extension. Gaussian elimination supplies such a basis
for any candidate subspace. None reaches dimension three.

On **all** allowed coordinates, the current linear bounds are
three through five. A three-dimensional space of conflicting
directions forces injectivity there. The replay gives its third
generator in active-column order, alongside the two coordinate
vectors for $A_{254}$ and $A_{252}$, and checks all 26 nonzero
combinations up to sign. No claim of global linear optimality
is made.

## 4. Arithmetic and verification

The [generator](data.py) uses independent integer-ghost inputs
for the nine-unit measurements (through degree 864) and early
positive answers. The full measurement search initially allowed
surplus 460. For the answers it enumerates every unit string,
retaining exactly 4, 56 and 268 negative-silent ones. All five
zero counts are checked separately. This gives 1,640 positive
tests. The [recorded offsets](data.txt) agree with the support
and boundary examples of [D5](../../duality/orbit5/README.md).
In particular the last fifteen-unit pair hits at 27 and 51,
and the last seventeen-unit pair at 459 and 243. D5 supplied
test cases. No orbit computation or extension is assumed here.

For the positive check begin at eleven units, scale 243. Keep
stripped responses through relative length $m+460$ at scale m.
The [two-unit update](../../realize/README.md#two-unit-steps)
returns length $n=3m+460\le6m$ and requires at most
$\max(\lceil n/3\rceil,n-2m)=m+460$ terms. This is why the
answer calculation uses fresh eleven-unit ghosts through 1674.
At scale 81 the same propagation budget would exceed the proved
window. Iterate to M, then use
$$
 t^{-14M}H=a^5 b+t^{-2M}(sb-a^2)^3\pmod{t^{M+460}}
$$
for stripped a,b. The E tail starts at $2M/3$ and the shifted
cube needs no later input. All products pack reduced ternary
digits into 16-bit slots. The largest convolution coefficient
is at most $4(6561+460)<65536$. No positive hit is censored.
This finite calculation does not cover arbitrary initial zeros
or all positive paths outside the stated domain.

### Replay

From `research/chapter18/contact-class`, with Python 3.9+, NumPy,
C++17, GMP and assertions enabled. Allow several minutes.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B k5/data.py "$tmp/ghost" "$tmp/rows.json" | diff -u k5/data.txt -
python3 -B k5/read.py "$tmp/rows.json" "$tmp/lookup.json" | diff -u k5/read.txt -
cmp "$tmp/lookup.json" k5/lookup.json
python3 -B k5/probes.py | diff -u k5/probes.txt -
echo verified
~~~

[Conditional costs](read.txt) · [Probe distances](probes.txt) ·
[Independent roadmap](../ROADMAP.md)
