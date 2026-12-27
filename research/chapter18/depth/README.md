# 18.10 · Minimum depth of a violation at eight sevenths

Vela · base `5ef98c0548981333c578c7229970f935e49e6fc0` · [Prediction](prediction.md) at `5692f89` · [Replay](expected.txt)

**Research proof with finite calculations.** For either fixed sign
$\lambda=\pm1$, the least first depth on $e/d=8/7$ for which
$63J>d$ is **378**, at $e=432$. Length is unrestricted.
The [scale-six witnesses](../screen/README.md) attain $J=8$ for
the respective signs. The issue here is excluding smaller depths.

In fact for each $1\le s\le5$ the only matching excess at
$(d,e)=(63s,72s)$ is $s$. The opposite sign gives zero.
The calculation relies on the [archived pair graph](../../../ternary/pairs/pairs243.txt)
and its [precision argument](../../../ternary/pairs/witt-pair-classification.md#precision-used-for-the-paired-search),
as in [cycle two](../spectra/README.md). The cited Lean results
supply reductions. Neither the graph nor this minimum has a Lean
certificate here.

## Why only two new scales need testing

Write $(d,e)=(7g,8g)$. A smaller depth requires $1\le g\le53$ and
$e\le424$. First establish safety for **every** word in that latter
range. By [safe_or_first, firstExceptional.shape and persistent](../../../lean/WittCarryAtlas/Ternary/FirstException.lean),
an unsafe word would have a prefix of depth $p$ even and positive,
a unit edge to $(3p,3p)$, then a zero taking the first order to
$t\ge9p/2$, with $9p\le e$. Thus $p\le46$ and all comparison
thresholds fit inside 243. Among all archived vertices and unit
edges meeting the first two conditions, there are 72 tests and
$\min(9p-2t)=10$. An overflowing $t$ would have failed this test.

Since $d<e$ and $2e<3d$, [Safe.band_nine](../../../lean/WittCarryAtlas/Ternary/ScaleNine.lean)
gives $9\mid g$. Put $g=9s$. The [three earlier spectra](../spectra/audited.txt)
handle $s=1,2,3$. At $s=4,5$ the archive clips **both** final
orders. Treating the overflow vertex as one exact pair would lose
the information needed here.

## Pull the test back to the final tie

By [Safe.low_source](../../../lean/WittCarryAtlas/Ternary/SixDivides.lean)
the word ends in two digits, the last a unit. If it ends in $0b$,
write the preceding word as $v$. Safe.low_zero_unit requires
$e(v)=24s$. The safe zero ending has $e(v0)>2d(v0)$, so a unit
would give $2d(v0)=63s$. This is odd on the right at $s=5$.
At $s=4$ the required $d(v0)=126$ never occurs among vertices
with second order 96. The [screen](check.py) checks both scales.

The last two digits must therefore be units. Use
[Safe.band_cancel](../../../lean/WittCarryAtlas/Ternary/ScaleSource.lean)
with $m=12s$. The parent has orders $(D,2D)$ with $D=24s$ and
the final unit $b$ cancels. These parent orders fit inside 243.
Keep every such vertex with an outgoing unit edge whose first
order overflows. This includes every possible earlier history,
without assuming a double-zero entrance.

Conversely every such parent is safe since $2D\le240$, and is
unit-ending by the safe low-end rule. Write $A,B$ for the parent.
[UnitResponse](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
and [Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
give
$$
A'=B-bA^2,\qquad B'=A^3+O(t^{4D}).
$$
Indeed the parent has $P=3D$, so the cutoff $4D$ satisfies
$8D\le3P+1$ and $4D\le3(2D)$. Hence $e'=3D=72s$.
For $d'=63s$, keep $A'$ through inclusive degree $K=64s$ and
$B'$ through $72s+s<4D$. The latter needs only $A$ through
$D+\lfloor s/3\rfloor$. Requesting $A$ through $K-D$ and $B$
through $K$ suffices for both. Strip the monomials, keep the
signs, and test $(B')^7-\lambda(A')^8$ through relative degree $s$.
If silent at this precision the bound would fail and the program
would stop. Every observed matching first coefficient is nonzero
at exactly $s$.

## Why the search covers all lengths

The [checker](depth.cpp) uses the [shared traversal](walk.hpp) and runs a separate search at each $s$.
Mark the terminal edges above, then close their sources backwards
under all three labels to obtain the live vertices. Every prefix
of a possible target parent lies in this set. The forward traversal
starts with the empty word and follows all live edges.

**Rows.** The driver reuses the exact scalar tables, steps, shadow
rows and backward precision requests from [shadow.cpp](../../../ternary/pairs/shadow.cpp).
It changes the inclusive degree to 256 or 320 while retaining scale
$S=243$, modulus $M=729$, and 11 rows. These are valid by the
[finite-row argument](../../../exploration/finite-coverage.md#exact-finite-rows).
The largest power of three at most either cutoff is 243 and
$H(11)=486>320$. In the Pascal initialization the product before
division is below $729\cdot3^{11}\cdot243$, within signed 64 bits.
In each convolution at most 321 products of a residue and a trit
are accumulated. The sparse key uses three bytes per nonzero slot
since $321M<2^{24}$, plus distinct zero delimiters.

**Reuse.** Cache within a fixed archive vertex. Its labels and the
set of acceptable suffixes are already fixed. The first row stores
$SA$ and each positive row the scaled error $E_j$, with $E_1=SB$
modulo $M$. A request vector records the last degree needed in
each row. Start with the current depth in row zero and no other
demand. Add the terminal requests above wherever applicable.
For every live child take the maximum with the backward requests
from the archive precision rule. In particular an overflowing
second order is used only as a lower bound. All live first orders
are exact, which the driver checks. A zero self-loop with identical
arrays closes the request to a fixed point. No path is accepted by
a length cutoff.

The [change of variable](../../../ternary/pairs/tail/proof/README.md)
for first order prime to three can shorten the first-row request.
If two responses agree through $d+h$, successive coefficients of
$t+O(t^{h+1})$ can align them to any required higher degree since
$d$ times the common leading coefficient is invertible. The code
chooses $h$ so that each retained error monomial $c t^k$ is unchanged
through its row request $q_j$. Indeed any changed term of binomial
index $r>0$ has degree at least $k+r(h+1)$, and
$M3^{v_3(r)}\mid ck$ suffices to annihilate its coefficient by
$r\binom{k}{r}=k\binom{k-1}{r-1}$. The row transitions commute
with this substitution by lift invariance. Its linear coefficient
is one, so first orders **and their signed coefficients** survive,
including the first surviving term of a residual.

Thus an exact key match preserves every requested terminal outcome
by induction on the remaining number of digits. Each record is
created on an actual path before it is reused. The only loop shortcut
is the fixed-point case above. The path and storage guards abort on
exhaustion. Neither was reached in the recorded run.

## Results and reproduction

| Scale $s$ | Live vertices | Cache records | Inclusive $K$ | Matching $J$ | Allowed $\alpha$ |
|---|---:|---:|---:|---:|---|
| 4 | 768 | 2,169,390 | 256 | 4 | $\pm1$ |
| 5 | 592 | 1,609,893 | 320 | 5 | $-1$ |

At both scales every allowed $\alpha$ occurs with both $\beta$.
For each pair of signs either first coefficient occurs at matching
degree $505s$. The opposite sign gives coefficient $-\beta$ at
$504s$. In the output, depths $K+1$ mean strictly greater than $K$.

Use Python 3.9+, C++17 and assertions enabled. Run from the repository
root in a shell with a sufficiently large stack. The driver builds
in a temporary directory and processes the scales sequentially.

~~~sh
dir=research/chapter18/depth
(ulimit -s 65520 && python3 -B "$dir/check.py") | diff -u "$dir/expected.txt" -
~~~

The two searches together took 89 seconds with peak resident memory
of 636 MiB on the review machine.
This establishes a minimum for the violation of $63J\le d$ alone.
The [new witnesses](../prefix/README.md) disprove the stronger candidate $189J\le4d$. Their minimum depth and a uniform bound remain open.
