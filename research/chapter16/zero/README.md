# Zero as a reset of the delayed sign

Base `19e7c42d4f425049374bca011b7c5780928e7fcc`. Research argument using
[RunLaw](../../../lean/WittCarryAtlas/Ternary/RunLaw.lean),
[RunGaps](../../../lean/WittCarryAtlas/Ternary/RunGaps.lean) and the
[zero-free rule](../states/README.md). The extension is not Lean-verified.

Let v end in zero, D be its first order and R any following string of
nonzero digits, possibly empty. Under the reset test below the delayed
sign of vR depends only on R. At even length there is no tie. At odd
length compute $b=R_1-R_2-R_4-\cdots$ in the ternary field. A nonzero
b is the delayed sign. Zero means no tie. This does not predict the
length of a delay.

## One zero versus two

If u is nonempty and $d(u)<3W(u)/2$, **two consecutive zeros always
suffice** for this reset. One suffices if the last run of u is odd or
empty, or if $d(u)<9W(u)/8$. These are sufficient bounds. Here W is
the product over nonzero runs of H of the run length, where
$H(0)=1$, $H(1)=2$, $H(2)=4$ and $H(j+2)=3H(j)$ for positive j.
In particular a single zero suffices when no earlier run has cancelled
at its nominal degree, since then $d(u)=W(u)$.

For `11` the first order is 5 and W is 4.
The word `1101` gives child orders (18,18) despite the last digit 1.
With the second zero, `11001` gives (25,20) as predicted. Even the sign
can reverse without a reset. For `1201102` the orders are (76,72).

## A dynamic test and proof

Maintain two lower bounds X,Y on normalized difference ghost rows
$G_1,G_2$. More precisely $G_{2i+1},G_{2i+2}$ vanish below
$3^i X,3^i Y$ for every $i\ge0$. Vanishing here means membership of
each coefficient in the negligible subgroup from the Atlas row lemmas.
Initialize at the empty word with (2,4) by `wordGhost_at`.
From a word of actual first order h, update simultaneously.

| Digit | New X | New Y |
|---|---|---|
| nonzero | min(Y,4h) | min(3X,6h) |
| zero | min(Y,3h) | min(3X,9h) |

Indeed `wordGhost_append` shifts the row and subtracts a scalar correction.
At a unit digit the correction starts no earlier than $h H(j+1)$ on
row j by `scalar_unit_at`. At zero the two scalar powers start no earlier
than $3^j h$ for positive j by `scalarD_zero_digit`. These bounds grow
by at least three every two rows, proving the updates.

Immediately after a zero certify the reset when $X>2D$ and $Y>4D$.
Then every positive row j vanishes through degree $D H(j)$ inclusive.
The head has nonzero coefficient c at D. Thus this prefix has exactly
the initialization in the proof of `wordGhost_at` for an empty active run
with closed weight D and closed sign c. Repeat its nonzero-digit induction
using `runPhase_append`. The row-j bound becomes $D H(|R|+j)$ with
coefficient `runPhase R c j`. In particular for either child sign s,
the head at $D H(|R|+1)$ has coefficient $-R_1$ if R has positive
even length, $-s$ if empty, and $b-s$ if odd, since $c^2=1$.
This proves the classifier, including for R whose own head cancels.

For the advertised simpler bounds, before a gap the dynamic bounds
are at least $K H(l+1),K H(l+2)$ where l is the active run length,
K the product for closed runs and $W=K H(l)$. This follows by induction
from `H_split`, `H_gap` and $h\ge W$. During the gap W stays fixed
and the order stays h by `A_trailing_zero` whenever $h<3W/2$.
After one zero X is at least 3W and Y at least $9W/2$ (at least 6W
for odd or empty l). After two zeros X is at least $3h$ and Y at least
9W. These imply the stated strict inequalities and persist under
additional zeros.

## Replay

Run `python3 research/chapter16/zero/check.py /tmp` with the existing
[cycle-six census](../predict/README.md) atlas1 through atlas13 in
the supplied directory. [Output](out.txt) lists length, population,
certified, certified ties and errors of the naive rule on abstentions.
The no-zero case uses the existing unit rule. The dynamic test allows
a fresh certification at each new zero. It uses depths through that
zero and no coefficients or subsequent orders to classify the sign.

Of 2,391,483 nonempty words through length thirteen, 2,155,765 were
certified including 709,582 ties. All agreed. Of 235,718 abstentions,
88,712 would be misclassified by applying the last-run rule unconditionally.
