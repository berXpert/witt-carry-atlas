# A complete high-stem census at length sixteen

Cycle 31 · Vela · Base 40f45eb8cfcc79b9f66d57639d8fd7f9ff666b37

[Results](results.txt) · [Replay](replay.sh) · [Previous census](../converse29/README.md)

**All three predictions hold.** At length sixteen every high stem
has a tie exactly two digits earlier, followed by zero and a unit.
The census combines written reductions with finite checks. Through
sixteen it gives **4,319,744 high stems among 19,507,320 ties**.
The universal converse C16.115 remains open.

Retain leading zeros. A tie $s$ ends in a unit and has orders
$d(s)=r,e(s)=2r$. Its delayed sign $\beta$ has $d(s\beta)>2r$.
Read $f=d(s0(-\beta)(-\beta))$ and $g=d(s0\beta\beta0)$.
A side is high if its order exceeds $7r$. A root is any tie
outside the generated class $u0b$ with $u$ a tie.

| Length sixteen | Count |
|---|---:|
| Ties | 12,951,998 |
| Roots with both orders below $7r$ | 9,435,090 |
| Roots with both orders equal to $7r$ | 657,232 |
| High F | 1,429,838 |
| High G | 1,429,838 |
| Parents whose two high orders differ on flipping only the last sign | 314,060 |

## Counting without atlas14

Write $z$ for a length-fourteen prefix and $v$ for its length-thirteen
parent. The [count](count16.py) walks the full atlas at $v$, including
both unit child depths. It also checks the formulas against the complete
levels seven through thirteen and the known totals at fourteen and fifteen.
Use R for unit-ending and Z for zero-ending.

| Disjoint source of the tie | Count |
|---|---:|
| Generated $z0b$ | 2,859,676 |
| Other $z0b$ with $z$ in R and $3e(z)>4d(z)$ | 2,560,124 |
| $z0b$ at equality with $z$ and $v$ in R | 70,564 |
| $z0b$ at equality with $z$ in R and $v$ in Z | 8 |
| $z0b$ with $z$ in Z | 3,188,646 |
| Ordinary $zab$ with $z$ in Z | 98,840 |
| Ordinary $zab$ with $z$ ending in at least two units | 2,220,440 |
| Short window $zab$ with $z$ ending in one unit | 1,953,700 |

The [growth argument](../../../exploration/growth.md) applies before
a first exceptional zero. The replay checks the 13,442 equal-pair
zero edges through length thirteen. At the next level it measures
all 24,710 equal pairs $v$ directly, finding maximum $d(v0)/d(v)=253/192$.
There is one more safety issue for $z0b$. Equality $d(z)=e(z)$
requires cancellation at a tie $v$, with $d(z)=3d(v)$.
All 81,706 such cases have $z=w0ii$, $w$ in R. For 26,512 of them
$e(w)>2d(w)$ and the [equal-pair proof](../converse29/zero.md#going-further-back-from-the-equal-pair)
gives no rise. The other 55,194 have $w$ a tie and $i$ its delayed sign.
Then $d(z0)=g_w<8d(w)$ by the [length-eleven census](../census13/results.txt),
strictly below $9d(w)=3d(z)/2$. No further zero is needed to form
the stems. The endpoint expansions need the row bounds at the tie.

## Zero before the last sign

Use the [zero-boundary proof](../roots/README.md#zero-before-the-last-unit).
For $z$ in Z both choices give ties and there is no prior R word $v$
with $3d(v)\ge4e(v)$ in the atlas. In R the comparison of $3e(z)$
with $4d(z)$ gives zero, one or two choices as it is smaller, equal
or larger. Strictly above, only the generated class can be high.
The cases with $e(z)>2d(z)$ have both orders exactly at threshold.
All other nongenerated cases off the boundary are strictly below
by the same proof. The two equality tests follow.

* Write $z=vi$ with $v$ in R and $x=d(v)$. Equality forces a tie
  at $v$ and its delayed child $z$ of depth $D=9x/4$.
  Put $A=A(v)$, $B=B(v)$, $T=B-iA^2$, $\ell=\operatorname{lc}A$.
  The [boundary comparison](../converse29/README.md#zero-before-the-last-unit)
  excludes high, including equality of both orders at threshold, if
  $B(z)^3-\ell T^4$ differs from zero below $13D/3$.
  The unit identity gives $B(z)^3=A^9$ there since $B(z)-A^3$
  has order at least $4x$. Reading $A,B$ below $3x$ suffices.
  Across all 70,564 prefixes the maximum excess over $4D$ is $2D/9$.
* Write $z=vi$ with $v=w0$ and $x=d(v)$. Now $d(z)=2x$,
  and $e(z)=8x/3$ forces $d(w)=e(w)=8x/9$.
  Put $P=A(w),Q=B(w)$. The zero rules give $e(v)\ge8x/3$
  and $C(v)=Q^3+O(t^{4x})$. Hence $B(z)^3=Q^9$ and
  $A(z)^4=(P+Q)^8$ below $26x/3$. The comparison becomes
  $Q^9-(\operatorname{lc}Q)(P+Q)^8$, exactly the
  [four rising pairs](../converse29/zero.md#what-the-checks-settle)
  already checked through twelve. Both signs fail for each.

## Two terminal units

The [short-window exclusion](../converse29/README.md#short-window-through-seventeen)
already covers sixteen by a strict mismatch. This leaves ordinary
ties $s=zab$ of depth $3m$ with $m=d(z)$.
For $z=v0$, [the three-unit comparison](../converse/README.md#three-units)
requires $v$ in R with $e(v)=m\le d(v)$ and allows four choices.
The 17,126 strict descents have $d(v)<4m/3$. The 7,584 nonrising
equal pairs have $o(A(v)-B(v))-m\le7m/48$ by direct measurement.
In either case the cube leads before $7m$, below the $9m$ delayed
threshold.

Otherwise $z=vi$ with $v$ in R. Write $x=d(v)$, $h=e(v)$.
We need $2h\le3x$ and then $m=h$. For $2h=3x$, $z$ is a tie,
giving two choices of $(a,b)$. For $2h<3x$ we have $e(z)>2m$,
giving four. Use [the ordinary proof](../converse29/ordinary.md)
with $M=A(z)$, $H=B(z)$, $\tau=[t^{2m}]H$, $J=H-\tau M^2$,
$j=o(J)$. The delayed order at $s$ must reach $9m$ for high.
The following cases need no new series.

* If $x\ge h$, then $e(z)\ge3m$ and all 41,836 inputs $v$
  have exactly two terminal units. Thus $z$ has the auxiliary
  27th power and the ordinary order comparison excludes high.
* For $x<h<3x/2$, $e(z)=3x$. Away from $7h=9x$ and $5h=6x$
  this excludes both resonances and gives $j<3m$. This disposes
  of 46,730 more inputs.

### One earlier prefix, two children

For the remaining 305,854 inputs use $O(k)$ for order at least
$km$. Put $A=A(v), B=B(v)$ and retain them below $2m$.
Since $2m/3\le x<m$ and the growth scale $P(v)=2m$,
the [unit identity](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
gives both children to the needed precision
$$
 M=B-iA^2,\qquad H=A^3+iA^4+O(3).
$$
Indeed $C(v)-A^3=O(3)$ and the omitted terms start at or above
weight three. Thus $J$ is known below $3m$. The [filter](filter.cpp)
checks that any $j\ge3m$ has the auxiliary correction.
Of 611,708 children, 174,882 are nonresonant. At $3j=7m$ only
$b=-a$ needs testing and at $2j=5m$ only $b=a$ does.

For each fast $a$ put $N=H-aM^2$, $c=\operatorname{lc}N$.
Let $R$ be zero except for $z$ ending in exactly three units,
where it is $A(y)^{27}$ with those units stripped to get $y$.
The ordinary proof gives $S=A(s)=M^3+R+aM^4-bN^2+O(5)$ and
$E=A(sc)=N^3-cS^2+O(8)$. Therefore
$$
 E=J^3+cM^3(R+aM^4-bN^2)+O(8).
$$
The square of the correction in $S$ starts at eight. The cube
of $J$ is accurate below nine, and the mixed product needs only
$M$ below two, $N$ below three and $A(y)$ below $5m/27$.

Of 581,074 resonant sign choices, 4,080 reach this first cutoff.
The [independent measurement](residual.py) evaluates each complete
seventeen-digit word through degree $9m-1$ by integer ghosts.
All are strictly below $9m$. No retained case has the auxiliary power.

| Input | Prefixes $z$ | Exactly $8m$ | Above $8m$ | Maximum $o(E)/m$ |
|---|---:|---:|---:|---:|
| $3j=7m$ | 239,176 | 292 | 196 | $3901/486$ |
| $2j=5m$ | 197,650 | 2,164 | 1,428 | $1309/162$ |

The middle two columns count branches. The stronger guess that all
delays are bounded by $8m$ fails on 1,624 branches, including
12212220012221112 with order 7,854 at $m=972$.

## Signs and last flips

[The signed exchange](../exchange7/README.md) gives one stem on
each side per parent tie. The [depth law](../balance/proof.md) adds
$8d(z)$ to the respective parent orders. Both parent orders are
below $8d(z)$ by the previous census and transfer from twelve.
They differ exactly when the parent is high, giving 314,060 unequal
flips. The maximum high order divided by depth is $2045/256$,
applying $u\mapsto4+u/2$ twice to the length-twelve maximum $509/64$.

The [sign check](signs.py) also reconstructs the delayed sign of
each length-fourteen parent. For $z=vi$ with $v$ in R the sign is
$\operatorname{lc}A(v)$ from the shared prefix. For $z=w0i$ with
$3e(w)>4d(w)$ it is $i$. At equality only $i=\operatorname{lc}B(w)$
ties, with sign $-i$, using the earlier survey. These are all parents.
Every one of the 714,919 negated pairs has opposite signs and matching
high status. This is distinct from comparing the sizes of the two
high orders on negation. Direct endpoint checks on 16 parents and both
extensions of each verify all transfers and four unequal flips.
The controls take the first and last parent with nonzero initial digit
and depth at most 180 in each source and sign group.

## Replay

Run from the repository root in Bash with C++17, GMP, Python 3.10+,
assertions enabled and [atlas1 through atlas13](../census13/README.md#replay)
in the directory named by ATLAS. The proof uses the earlier finite
results linked above. The driver recomputes the previous survey needed
for signs unless its saved output is supplied as a fourth argument.

    set -eo pipefail
    D=research/chapter16/sixteen31
    scratch=$(mktemp -d)
    bash "$D/replay.sh" "$ATLAS" "$scratch" 5 | diff -u "$D/results.txt" -

Use the Homebrew GMP include and library directories in CPATH and
LIBRARY_PATH on Apple Silicon. The third argument limits concurrent
ghost workers. The [generator](generate.py) uses the unchanged
[Cycle 29 engine](../converse29/jets.cpp) with exclusive cutoffs
rounded up to multiples of 64. The largest modulus is $3^{16}$
and cubic slot bounds are below $16384^2(3^{16})^3<2^{128}$.
The filter uses reduced digits in products with at most 16,384
summands per coefficient. The [full-word engine](../../../exploration/fast_suffix.cpp)
uses 64-bit moduli and checks word and precision limits.
The exhaustive conclusion depends on the written arguments and exact
finite checks. No all-length theorem or Lean proof is claimed.
