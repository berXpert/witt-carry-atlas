# High-stem converse through length fifteen

Cycle 29 · Vela · Base `3ab0fc8c66effa88267fb48eab5a14f7fac682cc`

[Results](results.txt) · [Ordinary proof](ordinary.md) · [Zero-ending proof](zero.md)

**Every high stem through length fifteen comes from a tie two
places back.** This extends the [length-thirteen census](../census13/README.md).
Together these give 1,460,068 high stems among 6,555,322 ties.
This is a finite conclusion by written reductions and targeted exact
calculations. The calculations use atlas levels through thirteen.
They do not construct the full next two levels or measure every
endpoint. The all-length converse C16.115 remains open.

Use ternary words with leading zeros retained. A tie $s$ ends
in a unit with $d(s)=m,e(s)=2m$. Its delayed sign $\beta$ is
the one with $d(s\beta)>2m$. A high stem has at least one
of the orders $f=d(s0(-\beta)(-\beta))$, $g=d(s0\beta\beta0)$
strictly above $7m$. Generated stems have form $u0b$ with
$u$ a tie and $b$ a unit.

| Ties by disjoint source | Length 14 | Length 15 |
|---|---:|---:|
| Generated | 314,060 | 983,124 |
| Other unit-ending $u$, strictly above $3e(u)=4d(u)$ | 286,788 | 833,964 |
| Unit-ending $u$ at equality | 7,236 | 28,828 |
| Zero-ending $u$ | 354,294 | 1,062,882 |
| Two final units, ordinary with unit-ending prefix | 241,080 | 788,456 |
| Two final units, ordinary with zero-ending prefix | 10,520 | 37,160 |
| Short window | 215,860 | 661,036 |
| **All ties** | **1,429,838** | **4,395,450** |
| **High on each side** | **157,030** | **491,562** |
| **Parents with unequal high orders on a last-sign flip** | **34,252** | **110,388** |

The [signed exchange](../exchange7/README.md) supplies one stem on each
side per parent tie. The [depth law](../balance/proof.md) adds the same
$8d(u)$ to the respective parent orders, which the earlier census checks
are both below $8d(u)$. The parent orders differ exactly at high parents
since $G-F$ begins at $7d(u)$. This gives the last row by counting
high stems two places back. It also makes the
[length-fifteen flags](../fifteen/README.md) complete for high stems.
Their 410 raw and 326 normalized pairs used the same propagation and
direct measurements at selected endpoints.

All paper reductions apply before a first
[exceptional zero](../../../exploration/growth.md). The replay checks all
13,442 equal-pair zero edges in the atlas, with maximum rise $253/192$.
Past the atlas no further equal-pair zero is needed to form the stems.
A zero appended to a tie has unequal input orders. The short-window
prefixes through thirteen needing the subsequent zero have $3e\ge4d$.
The tests for high use the endpoint expansions at the tie, without
assuming the zero-rise conjecture further down the tree.

## Zero before the last unit

For $s=u0b$, put $x=d(u)$, $h=e(u)$. The
[zero-boundary proof](../roots/README.md#zero-before-the-last-unit)
gives two ties for zero-ending $u$ and, for unit-ending $u$,
zero, one or two according as $3h$ is below, equal to or above $4x$.
Apart from generated stems there are only two ways to be high.

1. For $u=v0$, a unit-ending $v$ must have $3d(v)=4e(v)$.
   No such predecessor occurs in the tested levels.
2. At $3h=4x$, $u$ unit-ending, the delayed child at $s$ needs
   order $6x$. Write $T=A(u),U=B(u),\ell=\operatorname{lc}U$,
   $X=T+U$, $V=B(u0)$. By growth $o(V)=3x$.
   For $z=u0p$, the unit formula gives
   $B(z)=U^3+pX^4+O(t^{5x})$ and $A(z)=V-pX^2$.
   If $p=\ell$, $z$ is the one tie, with delayed sign $-p$.
   Its delayed response agrees with $U^3-\ell T^4$ below
   $13x/3$. For $p=-\ell$, $B(z)$ itself agrees with that
   comparison below the same cutoff. These strict cutoffs use
   $X-T=U$ and $C(u0)=U^3+O(t^{6x})$.
   All 40,596 boundary prefixes through thirteen have
   $o(U^3-\ell T^4)-4x\le2x/9$, settling both signs.

## Two terminal units

Write $s=zab$ with $a,b$ units, now putting $m=d(z)$.
The [three-unit test](../converse/README.md#three-units) gives
$d(s)=3m$. These cases exhaust the possibilities.

* For zero-ending $z=v0$ we need $e(v)=m\le d(v)$ with $v$
  unit-ending. All four signs work to produce ties. In the cited
  test $j=m+d(v)$ at a strict descent, and
  $j=m+o(A(v)-B(v))$ at equality with $d(v0)=m$, provided
  the latter orders are below $2m$. The audit checks $3d(v)<4m$
  in the first case and the [nonrising comparison](zero.md)
  gives $o(A(v)-B(v))<4m/3$ in the second. Thus $3j<7m$
  and the delayed order is $3j$, short of $9m$.
* For $z$ ending in at least two units we need $e(z)\ge2m$
  and $d(za)=2m$, giving two ties at equality and four above.
  The [ordinary proof](ordinary.md) disposes of all but two
  resonances by order alone on these levels. For the remaining
  47,322 and 163,558 prefixes, the truncated calculation finds a
  delayed order below $9m$ on all 126,108 and 434,444 respective
  branches. This excludes high by the
  [two-unit criterion](../highroot/README.md).
* For $z=v0p$ with $p$ a unit we are in the short window below.

## Short window through seventeen

Put $x=d(v), h=e(v)$. The growth rules force $d(v0)=x$ and
$3h\ge4x$ since $P(v0)=4d(v0)$ is necessary. Conversely,
at equality one $p$ gives a tie at $z$ and the other gives
$e(z)>4x$, yielding six choices of $(p,a,b)$. Above the boundary
each $p$ gives a tie at $z$, yielding four choices.
The [zero-ending analysis](zero.md) excludes all zero-ending $v$
through thirteen using the atlas only up to $v$.

For unit-ending $v$ at equality the boundary test above gives
$j<13x/3$ at $z$ for either $p$, using $j$ from the ordinary proof
with $m=2x$. The cube then leads below $14x$.
For $3h>4x$, put $T=A(v), U=B(v), X=T+U, V=B(v0)$.
By growth $W_1(v)\ge6x,W_2(v)\ge12x$ and $o(V)=3x$.
The [short expansion](../fifteen/short.md) gives
$$
 J=U^3+X^2(X^3-V)+O(t^{6x}).
$$
Since $o(X^3-V)>3x$, the required $j=o(J)$ of $5x$
or $14x/3$ forces $h/x=5/3$ or $14/9$ respectively.
The [entry theorem and finite checks](../precursor28/short.md)
exclude both for every entry through thirteen, including every
possible $v$ here. This settles the entire short window through
length seventeen, including 1,953,700 ties at sixteen and
5,932,908 at seventeen. Ordinary and zero-before-last roots at
those two lengths have not been counted here.

## Replay

Run in Bash from the repository root with Python 3.10+, C++17, GMP,
assertions enabled and [atlas1 through atlas13](../census13/README.md#replay)
in `$T`. Set `CPATH=/opt/homebrew/include` and `LIBRARY_PATH=/opt/homebrew/lib`
in the compiler environment for Homebrew GMP on Apple Silicon.

    set -eo pipefail
    D=research/chapter16/converse29
    scratch=$(mktemp -d)
    bash "$D/replay.sh" "$T" "$scratch" | diff -u "$D/results.txt" -

[The driver](replay.sh) replays the precursor checks, including both
signs at $5/3$, and the ordinary series computation. Its scratch
files retain the selected prefix rows and record holders, not full
atlas levels. The [audit](audit.py) also cross-checks the tie-count
formulas against the complete levels five through thirteen.

[The prefix engine](jets.cpp) groups by cutoff and shares common
prefixes using the [ancestry ghosts](../ancestry/scan.cpp).
At $n\le13$ it needs moduli at most $3^{16}$. Even the
largest packed cubic bound is below $16384^2(3^{16})^3<2^{128}$.
In the delayed-order calculation the ordinary products use reduced
digits, so each sum is at most four times the retained length.
Python products use the existing packed integer routine with
capacity strictly above four times the output length per slot.
The [record checks](direct.py) use the separate full-word integer
engine. The proofs and measurements here are research results,
without a new Lean theorem.
