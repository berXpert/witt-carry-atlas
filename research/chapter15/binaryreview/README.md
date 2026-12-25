# Independent review of C15.13

Vela · `codex/vela-15-binary` · integrated base
`2a4b921f223a69072a1f84f612357358cb5a1844`.
The reviewed construction comes from `codex/vela-15-bounds`, research
`66df48613c856f4f4a29e68fef43e145a5cdb19a`, reviewed at
`9eb1910d327a161383e363240e7f820730b67d48`. The original review read the candidate
table from that Git object. The [integrated table](../boundsreview/windows.txt)
is identical.

**Verdict.** C15.13 passes mathematical and computational review. For one
known erasure of distinct binary coefficient readings, retaining all
[15.1 pivots](../README.md#151-reconstruction-at-infinity),
$$
 q_*(2,m)\le q_D(2,m)\le 2m-2\quad(m\ge4).
$$
At the marked levels $n=m+1\ge7$ below the bound improves to $2m-3$.
Only the six-bit problem with the stated window and pivots has its exact
minimum determined by this argument. The later [unrestricted census](../sixbit/README.md) closes the six-bit interval at nine and gives $2m-3$ for all binary lengths from six without requiring the pivots. This is a research review with an independent implementation,
without a separate external referee or Lean proof.

| Object | Verified period | Consequence |
|---|---:|---|
| Normalized 120-coefficient windows | 128 from level 120 | Six-lag state at 125 recurs at 253 |
| Archived backup offsets | 128 on the returning block | Use key $126+((n-126)\bmod128)$ after 253 |
| Minimum number of additions | 64 from level 52 | Three additions on 19 classes and four on the others |
| [Alternative offsets](audit.txt) from this review | 64 from level 52 | Use the new table only with its own key |

## Checking the six lags

For $n\ge7$, $D_i=2^n-2^i-(n-i)$ gives $D_1-D_7=120$.
Offsets $s=0,\ldots,119$ read degree $D_1-s$. Even when $n=7$ the
last degree is positive. Later digits cannot change this window by
15.1. Its six pivots have offsets $0,1,4,11,26,57$.

Use the [integral first-difference argument](../review/reconstruction.md).
Put $F_j=z^{2^j-1}X_j(1/z)$ for the positive sum coordinate, let $B_j$
be its value at the all-zero word and set $E_j=z^{-j}(F_j-B_j)$.
This division is integral. Normalize each column against the zero
prefix, keeping all 64 input labels fixed throughout.

**Why the series stabilizes.** The direct calculation checks a common
$F_j=F\bmod(2,z^{120})$ at $120\le j\le126$. Compare adjacent reversed
ghost equations starting at 127. In the unshifted window only ages
$h\le6$ enter, because their shifts are $2^h-1$. Both predecessor
levels are at least 120. Agreement modulo two lifts under $h$ squarings
to agreement modulo $2^{h+1}$, sufficient to divide the difference
by $2^h$. The input constants lie outside the window. The direct term
is stable by the scaled calculation below. This proves persistence.

**Why the transition is linear.** At level $j\ge126$ subtract the zero
ghost before reducing. The input lies at relative degree $2^j-1-j$.
A term of power $k\ge1$ in $E_{j-h}$ has shift
$$
 2^h-1-h+(k-1)(j-h).
$$
The linear shifts are $0,1,4,11,26,57$ and then 120, the first excluded
index. For retained ages the smallest nonlinear shift is at least 125.
Thus no nonlinear term enters even before division. The linear binomial
factor cancels the denominator. In $\mathbb F_2[z]/(z^{120})$ this gives
$$
 E_j=\sum_{h=1}^6 z^{2^h-1-h}F^{2^h-1} E_{j-h}.
$$
All six predecessor levels are stable at the first use. The verifier
forms each multiplier as a product of $F(z^{2^a})$ for $0\le a<h$.
It compares the formula with direct ghosts at **every** level 126–381.

**Return.** For all inputs and offsets the ordered tuples at 120–125
and 248–253 coincide. This is equality of the full states. Determinism
propagates the equality for all subsequent levels. The direct comparison
also covers 120–253 against 248–381. Levels 119 and 247 differ, and
126 and 190 differ. Thus the 128-step return cannot begin one level
earlier or be halved. The least eventual period divides 128, so it is 128.

## Auditing the costs and offsets

[check.py](check.py) first recovers every minimum without reading the
proposed table. Relabel the rows by pivot transcript. The 192 unordered
cube edges are exactly the pairs still requiring a distinction. For each
edge list all separating free offsets. For each of the $\binom{114}{2}$
pairs of free offsets, at least one edge remains uncovered. Intersect
the separating lists of the uncovered edges to obtain **all** possible
third offsets. The search also constructs feasible sets without the
archive and tests injectivity after deleting each reading.

Across levels 7–253 there are 72 levels admitting three additions. On
126–253 there are 38, with four required on the other 90. The smallest
cyclic shift preserving the 128 costs is 64. Mark the levels with
$$
 n\bmod64\in\{5,8,13,15,19,24,31,34,39,40,41,47,49,53,54,55,56,62,63\}
$$
and invert membership at $8,14,19,21,24,32,34,39,48,49,51$.
The 128-step window return proves this rule beyond the enumeration.
Level 51 differs from 115, so 52 is the first level of perpetual
64-step repetition.

**Archived witnesses.** All 247 sets pass, as do all 128 applications
of the return rule at 254–381. Blindly shifting the archived sets at
126–253 by 64 fails in 63 cases. For instance the offsets $5,60,93$
from 141 give these transcripts at 205, with pivots first and prefixes
in increasing Witt index order.

| Prefix | Pivots | Backups from 141 |
|---|---|---|
| `010010` | `110010` | `110` |
| `010000` | `110000` | `110` |

Erasing offset 26 merges the rows. The actual archived row at 205 uses
$5,29,60$ and passes. This is a counterexample to shortening the lookup
rule for that table, with no defect in the submitted claim.

**Additional construction.** The numeric lines in [audit.txt](audit.txt)
give a separate optimal prefix schedule. Use key $n$ for $7\le n<52$
and $52+((n-52)\bmod64)$ thereafter. The numbers after the key are
offsets below $D_1$. For instance key 77 gives $28,55,59$ at both
141 and 205. The search pools the edge constraints of all levels 7–253
having the same key. It finds a common cover at the minimum cost and
checks every deletion through 381. Beyond 253, subtracting 128 preserves
both the normalized window and this key. This proves that a *different*
choice of witnesses can realize the shorter cost period. The supplemental
schedule is separate from the submitted result.

## From the window to all lengths

For $i\ge7$ consider a pair first differing at $i$. Shift by
$2^i-1+(j-i)$ at level $j\ge i$. The initial difference is 1 modulo
two. Nonlinear terms and later input terms start at least 127 places
out. In width four only ages one and two enter. The common low series
is $U=1+z^2+z^3$, checked from level 7 to stability. Arbitrary later
digits cannot affect these four terms by the first-difference formula.

Over $r=n-i$ steps each path with $b$ double steps has multiplier
$z^b U^{r+b}$, with $\binom{r-b}{b}$ choices of positions. For even
$r$, the coefficient at 1 is $r-1=1\bmod2$. For odd $r$ the coefficient
at 3 from $b=0$ is $r=1\bmod2$. The $b=1$ term has even multiplicity,
$b=2$ requires a linear term of a power of $U$, and $b=3$ has even
multiplicity since $r-3$ is even. Omit paths with $2b>r$.
Thus offsets 1 and 3 respectively provide a second distinction.
Their degrees lie strictly above $D_{i+1}$ since the gap is $2^i-1$.

A prefix disagreement already differs twice. Otherwise the first later
disagreement supplies two differences in its own interval. With $a$
prefix additions the total is $6+a+2(m-6)$, giving both bounds.
For $m=4,5$ the short sets add ordinary degrees $6,17$ and $27,28,45$.
A separate ascending-degree integer calculation checks every deletion
on all 496 words of lengths 4–8, including both short sets. It also
compares the complete prefix windows at lengths 6–8. At length seven
the prescribed construction costs 12 and the earlier whole-word search
achieves 11.

## Independent computation and replay

[direct.cpp](direct.cpp) uses ordinary convolution through exponent
501 inclusive for $H_j=z^{2^j}X_j(1/z)$. Thus the window starts at
$j+1$, with last index $381+120$. No shifted linear recurrence or
candidate data is used to generate the rows. Scale the homogeneous
ghost by $256/2^j$ and work modulo 512. For the direct contribution use
$$
 A_j=256((1+z)^{2^j}-1)/2^j,\qquad
 A_{j+1}=A_j+2^j A_j^2/512.
$$
For $j<8$ every coefficient is divisible by $2^{8-j}$. For $j\ge8$
the retained coefficients are integral by the binomial formula
$\binom{2^j}{d}/2^j=\binom{2^j-1}{d-1}/d$ and $d\le501$.
Changing a lift by $512K$ changes the quadratic update by
$2^{j+1}A_j K+2^{j+9}K^2$, zero modulo 512. The update vanishes from
$j=18$ onward. Unsigned 32-bit convolution retains more than the 18
low bits needed for the division and residue.

For positive ages $h$, $H_{j-h}^{2^h}$ starts at $2^h$, so only
$h\le8$ can enter. Its weight is $256/2^h$. Starting from parity,
each squaring gains one bit of precision, sufficient for that weight.
The binary input constant includes exactly the digits through $j$.
The program checks divisibility by 256 at every coefficient. Negating
the quotient gives the same parity. The independent Python whole-word
check uses unscaled integer ghosts with no reversal.

From the repository root, use C++17 and Python 3.10+ with assertions
enabled. The [combined replay](../../../CHECKS.md#chapter-15-cycle-three)
also checks the original construction.

~~~sh
set -eu
D=research/chapter15/binaryreview
T=$(mktemp -d)
reference=research/chapter15/boundsreview/windows.txt
c++ -std=c++17 -O3 -Wall -Wextra -Werror "$D/direct.cpp" -o "$T/direct"
"$T/direct" > "$T/direct.txt"
python3 -B "$D/check.py" "$T/direct.txt" "$reference" > "$T/audit.txt"
cmp "$D/audit.txt" "$T/audit.txt"
~~~

The candidate's own three cycle-three checks were also replayed at the
reviewed head. They pass independently of this implementation.
