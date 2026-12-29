# RR7 · What A alone can recover

[Chapter 19](../README.md) · [Forecast and budget](forecast.md) ·
[Orbit calculation](orbits/README.md) · [Independent review](review/README.md) ·
[Linear costs](linear.md) · [Lean](formal/README.md) · [Replay](replay.sh)

Base `e02749d102b709394038424bce61d38ccfeb5df5`. Forecast `5b6d291`
preceded the extension of the RR6 collision.

**A alone recovers depth on all 56 silent fifteen-unit histories.
Even the entire A series in an unknown parameter can lose the leading
coefficient.** One sign from B repairs the loss. These conclusions
concern only the silent histories in the [RR5 census](../rr5/ghost/rows.txt).

## Exact precision

Write $U=A(f)$ and $V=B(f)$ for the same invertible ternary
substitution $f=e t+O(t^2)$. Include both endpoints and count offsets
from 6561 for A and 10935 for B. Neither sign is supplied in this table.
The head consists of depth h and the leading coefficient in the
observed parameter. Only the 12 histories at 32805 change trit on
reversal, as in [RR6](../rr6/README.md).

| Target | A alone | A with just $s=V_{8748}$ | Both at equal offsets | B alone |
|---|---:|---:|---:|---:|
| Depth | +225 | +225 | +27 | +57 |
| Head | Impossible | +503 | +27 | +57 |

More generally a pair of prefix jets suffices exactly when it contains
one of the following choices for the requested target.

* B through 10992, or A through 6588 and B through 10962, for either target.
* A through 6786 for depth.
* A through 7064 and B through 8748 for the head.

To see necessity, suppose neither of the first two choices is present.
If B reaches offset 27, then A stops by 26 and B by 56, where
[RR6 exhibits equal jets with opposite heads and different depths](../rr6/review/README.md).
Otherwise B stops by 26. The [RR7 witnesses](orbits/README.md)
still match there with A through 224 for depth or 502 for the trit,
even with signs fixed. Finally B below degree 8748 vanishes identically,
and the all-order ambiguity below applies. This exhausts all cuts,
including those beyond the forecast window.

## How to read A

Put $x=U_{4374}$. The following first tests use the earlier sparse
support and apply in order.

| Test | Histories | h | Observed trit |
|---|---:|---:|---:|
| $U_{5832}\ne0$ | 8 | 32808 | 1 |
| $U_{6480}\ne0$ | 4 | 32814 | 1 |
| $U_{6561}\ne0$ | 12 | 32805 | $sU_{6561}$ |

In the third row A itself supplies s. It equals x if $U_{6570}=0$
and $-x$ otherwise. This leaves 32 histories.

Start with $R=U$. For $m=2,3,\ldots,8$ in sequence take the
**current** coefficient $r=[t^{6534+27m}]R$ and replace
$$
R(t)\longleftarrow R\big(t(1+xr t^m)\big).
$$
Put $Y=[t^{6786}]R$ and, when needed, $Z=U_{7064}$. The
[independent derivation](review/README.md) gives
$$
h=\begin{cases}32856&Y=x,\\32832&Y\ne x,\end{cases}
\qquad L_{\rm obs}=-s\big(Y+(1-Y^2)Z\big).
$$
The orbit calculation also clears degree 6777 at step 9. This extra
step leaves Y unchanged, since its next possible contribution after
6777 is above 6786. Thus depth needs only Y and x. The later coefficient Z enters only
when Y vanishes. Under [Paper III's transfer](../../chapter18/papers/III.md#2-transfer-to-the-final-word)
A alone therefore recovers the normalized contact $(h-13122)/826686$.

## Why the two series behave differently

On these 32 histories a parameter change translates the offset-27
readings by $xT$ and $sT$, with $T=2\beta+\alpha^2$ for
$f=et(1+\alpha t+\beta t^2+\cdots)$. Together the two readings
cancel this change. B already carries s and has a second response at
offset 57 moving by $qT$, where $q=V_{10986}$ is fixed.
Consequently $V_{10992}-s q V_{10962}$ cancels the change within B.

In A the early coefficients can instead be removed successively by
parameter changes. The term at 6534 moves in steps of 27. The term at
6714 moves in steps of nine and participates in the first separating
reading at 6786. At 7064 the first exponent prime to three gives
a fixed trit Z. These readings encode depth and the product of the
leading trit with s. The sign itself can remain invisible.

For example `212112121111122` and `212112121111211` both have depth
32856, with trits 2 and 1. Their word-coordinate A jets coincide through
offset 546. For every $m\ge44$ changing the relative unit coefficient
of order m first alters offset $503+m$ with nonzero multiplier $2Z$.
Successive edits therefore match any remaining tail, preserving
everything earlier. The infinite composition exists coefficientwise.
Even a tangent substitution suffices, so orientation cannot repair
this loss. The [review](review/README.md) checks the supporting
exponents and gives eight pairs with this kind of initial equality.
The [orbit enumeration](orbits/README.md) proves these are all the
ambiguities on the 32 deep histories. There are 16 singletons and
eight pairs. Each pair shares a twelve-digit prefix and ends in
`122` versus `211`.
The formal conclusion is equality up to substitution. It makes no
claim that their original infinite series are equal.

## Cost and verification

At the RR6 joint cut the observed head without supplied signs requires
[three adaptive or five fixed linear measurements](linear.md).
This refutes the forecast of four fixed measurements. Fixed linear
combinations give no saving over the five raw queries in this setting.

[Lean](formal/README.md) verifies the finite motion identities, the
normalized trit formula, pivot comparisons and a general infinite
lifting theorem given its triangular law. The ghost data, series
support, identification of that law with substitution and the
arithmetic classification are external research results.
