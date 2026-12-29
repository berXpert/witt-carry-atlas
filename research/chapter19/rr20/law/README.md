# RR20 · Incidence from symmetry and the omission law

Base `f8bfc1a581b2e909797c7835fd0973cfd2b60c07`, [forecast](../forecast.md)
`fe9ce21`. Choose a distinct optimal 37-site support uniformly from
the [RR19 count](../../rr19/README.md) of $N=2,008,846,980$. This
weights a residual support by its number of extensions. Input histories
realizing the same observation count only once.

Write $x=U_{-2187}$, $s=V_{-2187}$, $w=V_0$, $u=U_{27}$ and
$L=u+V_{27}$ in the [RR8 order](../../rr8/image/README.md).
After removing the grid and depth 32814, call the other sites ordinary.

| Site condition | Sites | Probability | Supports through each |
|---|---:|---:|---:|
| Grid | 26,244 | $7/13122$ | 1,071,630 |
| Depth 32814 | 36 | 0 | 0 |
| Ordinary, $s=x$ | 42 | $4/21$ | 382,637,520 |
| Ordinary, $s=-x$, $w\ne0$ | 36 | $5/18$ | 558,013,050 |
| Ordinary, $s=-x$, $w=0$, $L=0$ | 6 | $5/6$ | 1,674,039,150 |
| Ordinary, $s=-x$, $w=0$, $L\ne0$ | 12 | 0 | 0 |

No site is mandatory. The [check](check.py) uses one pass over the
observation table to evaluate this formula, plus a negation check.
The class sizes and depth breakdown are [recorded here](expected.txt).

## Why the grid is uniform

At fixed $D=U_0-V_6$ the grid is parametrized linearly by the sign
x and eight free coordinates z in the V slots from 6 through 27 in
steps of three. By [RR19](../../rr19/count.py), changing x to $jx$
and z to $z+xc$, for a sign j and any vector c of eight trits,
adds x times a constant vector to the observation. In that increment
replace x by $-U_{-729}$ to obtain a global linear map. It fixes the
residual set pointwise and permutes the grid transitively at fixed D.
Global negation exchanges the two D values. It preserves the image
and the grid, as checked on every observation.

These maps preserve cubic annihilation by substitution. The first
maps preserve A,B,C since they fix the residual sites. Negation sends
$(A,B,C)$ to $(-A,B,C)$ by their degrees, preserving independence.
Thus they biject optimal supports and all grid sites have the same
incidence. Each support contains 14 of the 26,244 grid sites.

## How to weight the residual choices

Use the [RR16 group description](../../rr16/groups/README.md),
[RR17 line labels](../../rr17/README.md) and [RR18 omission rule](../../rr18/README.md).
For fixed residual data the 13,122 grid line choices have three
completions each, doubled when the triple sign word is constant.
Consequently the eight sign words have relative weights two on each
constant word and one on each other word. Simultaneous reversal
preserves these weights, so each individual sign is fair. The signs
need not be independent.

The three values of $\kappa$ have relative weights $27:81:81=1:3:3$
from the omission counts, independently of the sign word. Every
line parameter is uniform because the counts do not depend on it.
Conditional on these data, each free omission trit is uniform.

## Residual probabilities

At opposite signs, each occupied line is a triple or pair with equal
probability. A specific point on that line is used with probability
$(1+2/3)/2=5/6$. When $w\ne0$ the given line is chosen with probability
$1/3$. When $w=0$ the only line chosen has $L=0$. In particular,
**every support contains exactly five of the six sites** on the two
opposite-sign lines with $w=L=0$.

At equal signs, write $h=w/x$. For $h=0$ the group occurs when
$\kappa\ne0$, of probability $6/7$. Its line is uniform and each
site on the chosen line is used with probability $2/3$. For $h\ne0$
the group occurs when $\kappa\ne-h$, of probability $4/7$. Its line
is again uniform, but now the two available sites are both used.
Hence both probabilities equal $4/21$ by different mechanisms.
The two exceptional depth-32814 groups never occur.

The residual check is $42(4/21)+36(5/18)+6(5/6)=8+10+5=23$.
The three summands are also the fixed numbers of occupied sites
in these three classes on every support, by the RR16 group counts.
These proofs and the calculation are external to Lean. Replay from
this directory with `python3 -B check.py | diff -u expected.txt -`.
