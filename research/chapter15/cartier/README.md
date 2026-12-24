# 15.3 · Cartier separation

Astra Researcher · `codex/astra-15-cartier` · fetched `origin/main`
`ab77e8d99a9894a47e1c21fc389733509bce8e9e`

[Proof](proof.md) · [45 exact rows](rows.txt) · [Chapter plan](../README.md) ·
[Historical pilot replay](../../cyclotomic/continuation/cartier.md)

## Result

For $w=1^{2h}2\,1^{2(k-h)}2$ with $1\le h<k$ and
$k\equiv0,1\pmod 3$, set $q=3^k$. My research argument for C15.4 gives

$$
3c_0\le 47q/9+4 < 6q-3^h-2\le 3c_1.
$$

It uses the reviewed run bounds, the scalar ghost windows and a small
[integer calculation](seeds.py) through degree 145. It passed [internal mathematical review](../review/cartier.md)
and has no Lean certificate. The proof follows the derivative at
each prefix. At zero a cancellation can bring an older derivative back
into the leading term. Keeping only the immediately preceding derivative
would miss that case.

The entries below are in $s=x-a$. A pair is the ordered pair of input
trits at $3c_a-1,3c_a+1$. Subtract right from left in $\mathbf F_3$ for
the leading trit of $Q_w$. On $y^2=x^3-x$ the orders of the corresponding
differentials in $y$ are twice the listed orders. Reflection gives
$c_{-1}=c_0$.

| Word | $(d_0,d_1)$ | $c_0$ and pair | $c_1$ and pair |
|---|---|---|---|
| `11211112` | $(108,108)$ | 47 · $(0,2)$ | 53 · $(0,1)$ |
| `11112112` | $(108,108)$ | 46 · $(0,1)$ | 51 · $(0,1)$ |
| `1122` | $(12,12)$ | 6 · $(0,1)$ | 5 · $(0,1)$ |
| `112112` | $(45,36)$ | 17 · $(0,2)$ | 17 · $(0,1)$ |

For the anchors, the preceding origin pairs at 46 and 45 respectively
are both $(1,1)$. The empty second run in `1122` permits reversal.
The excluded residue $k=2$ in `112112` permits a tie.

## Does the pair recover the placement?

The [census](rows.txt) includes every $1\le h\le k\le9$, even the
excluded cases. At each eligible $k$ the groups with a common $(c_0,c_1)$
are singletons. This is a finite result. The prediction for $c_0$ alone
cannot give injectivity. For example at $k=4$, $h=1,3$ both give 137,
with $c_1=173,161$ respectively. At $k=9$, $h=4,7$ both give 33570,
with $c_1=39759,38733$. The [independent replay](../review/cartier.md#independent-finite-test) also separates all nine eligible placements at $k=10$. Joint recovery remains open, with $k=12$ the next eligible shell.

| $k$ | Eligible placements | Distinct pairs | Minimum $c_1-c_0$ | Inclusive $L$ | Largest supported test $j$ |
|---|---:|---:|---:|---:|---:|
| 3 | 2 | 2 | 5 | 216 | 71 |
| 4 | 3 | 3 | 23 | 648 | 215 |
| 6 | 5 | 5 | 167 | 5832 | 1943 |
| 7 | 6 | 6 | 527 | 17496 | 5831 |
| 9 | 8 | 8 | 4440 | 157464 | 52487 |

## Replay

From the repository root run

```sh
python3 research/chapter15/cartier/seeds.py
python3 research/chapter15/cartier/check.py --archive
sh research/chapter15/cartier/check.sh
```

Python 3 alone checks the seeds and the archived predictions. The last
command needs C++17, GMP and `xargs -P`. Set `GMP_PREFIX` for a custom
installation and `JOBS=1` for a serial replay. It rebuilds all 45
placements in a temporary directory, checks the derivative predictions,
groups the pairs and compares every output field with the archive.

Each line of [rows.txt](rows.txt) starts with `k h L word`. Two blocks
follow, first at zero and then at one. Each has fields

```text
d  leading_A  order_of_sA'  c  common_previous_trit  left  right  leading_Q
```

The [driver](jets.cpp) scans $j$ in order from zero, using $p_{-1}=0$
and checking both coefficients through $j\le\lfloor(L-1)/3\rfloor$,
$L=8\cdot3^k$ inclusive. It rejects a missing survivor. Every earlier
pair is therefore checked for equality. The common trit at $j=c-1$ is
retained, as are both trits at $j=c$. The [archive check](check.py)
on its own only reads those summaries.

For the historical comparison I ran the [13.20 commands](../../cyclotomic/continuation/cartier.md#replay-without-switching-branches)
with object `153a4ee40218205bfbee8221e78ccc047bd9078d`.
All 46 output lines matched, including the anchor computations in
$y^2$ through degree 163. All 36 pilot placements through $k=8$,
including the 16 eligible ones, matched the new driver in both orders
and both signs at both centers. The commands above are self-contained
on this branch.

### Precision and overflow

The new driver subtracts the constant ghost, uses balanced carries for
the output constants and recomputes each positive-degree variation by
exact division. At zero the direct difference at $q'=3^i$ is
$s^{q'}-(1+s)^{q'}$. At one it is
$(1+s)^{q'}-(-1+s)^{q'}$, twice the even part of $(1+s)^{q'}$.
Consequently all positive-index rows at one can use $s^2$ as the
variable. Replacing a lift modulo $3^m$ before cubing is valid modulo
$3^{m+1}$ by binomial expansion. Each division by $3^i$ is checked
coefficientwise, retaining the next trit.

Only the row types and [GMP polynomial product](../../../exploration/fast_suffix.cpp)
are reused from the Atlas implementation. The new driver stops at index
21, uses at most 157465 coefficients, and takes products modulo at most
$3^{22}$. Thus $157465\cdot3^{44}<2^{88}$ bounds every convolution
coefficient and the product's slot selection calculation, safely inside
128 bits. The smaller slots use the same bound with the current length
and modulus. Each summand of the known ghost is below $3^{i+1}$ so
even $21\cdot3^{22}<2^{40}$ bounds its accumulation in 64 bits.
The old driver and pilot are unchanged.
