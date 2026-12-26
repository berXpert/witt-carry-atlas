# Why the vulnerable gap is 162

Every one of the 78 pairs at distance at most three with different gaps
shares a four-digit seed. The 80 distinct words all start with `120` or
`210`, followed by nine nonzero digits. This localization comes from
the finite census. The size of the gap inside this family follows from
a recurrence for arbitrarily long unit tails.

## A gap that survives an ordinary step

Write a word as either prefix above followed by a unit $b$ and then
$k$ pairs of units $p_i,q_i$. Units 1 and 2 represent $+1$ and $-1$.
Put

$$
d=8\cdot3^k,\qquad \beta=b-\sum_{i=1}^k p_i\pmod3.
$$

Then $A$ has order $d$. Both signed children have order $2d$ except
that the child whose digit equals $\beta$ has order $9d/4$. If
$\beta=0$ neither digit matches. Thus the gap is zero or $2\cdot3^k$.
In particular after four pairs the only positive gap is 162.

The quantity that survives is $Z=B-\beta A^2$. Even when there is no
delayed child, $Z=B$ retains the order $9d/4$. A later pair can restore
a delay of the predicted size.

## Research proof

Use the [row bounds](../../chapter16/transfer/README.md) and the
[two-unit calculation](../../chapter16/states/README.md), with $O(m)$
meaning order at least $m$. The [seed replay](results.txt) gives
$d=8$, $\operatorname{ord} B=16$, delayed sign $b$ and delayed order
18 for each of the four seeds. The first three window bounds are
36, 84, 108. Thus initially

$$
W_0\ge9d/2,\quad W_1\ge9d,\quad W_2\ge27d/2,
\quad \operatorname{ord} Z=9d/4.
$$

Assume these inequalities and orders. Then $B$ has order at least $2d$.
Append $p,q$ and set $X=B-pA^2$. The second ghost comparison gives
$C=A^3+O(9d/2)$. The unit correction to $C$ has order at least $4d$,
so the new $B$ after $p$ is $A^3+O(4d)$. At that intermediate word
the first window reaches $9d$, since both $W_1$ and the unit cutoff
reach it. The intermediate orders are at least $2d$ and exactly $3d$,
so its second ghost gives $X^3+O(9d)$. The second unit correction has
order at least $8d$. Hence after both digits

$$
A'=A^3+O(4d),\qquad B'=X^3+O(8d).
$$

In particular $d'=3d$. The new windows are bounded below by
$\min(W_2,21d,18d)$ and $\min(W_3,27d,42d)$ for the first two,
with $W_3\ge3W_1$ and $W'_2\ge3W'_0$. This preserves all three bounds.

Now set $\beta'=\beta-p$. Since $X=Z+\beta'A^2$ and cubing is additive,

$$
Z'=B'-\beta'(A')^2=Z^3+O(7d).
$$

The leading degree $27d/4$ is strictly below $7d$. Thus
$\operatorname{ord} Z'=9d'/4$. The signed child formula
$A(ws)=Z+(\beta-s)A^2$ proves the claim. This argument uses a finite
seed calculation and the Chapter 16 series identities. It has no Lean
formalization here.

## What the pairs remember

Within this family the eleventh order already tells which endpoint will
cancel. At length ten the depth is 216. Digit eleven matches the delayed
sign exactly when the updated residue is zero. Its order is then 486
and the twelfth word has no delayed child. An eleventh order of 432
means the residue is nonzero and the twelfth word has gap 162.
Digit twelve cannot change this decision.

Only seven of the 78 pairs had opposite flags at length ten. A
difference at the final level need not be a difference in flags at the
preceding even level. The census leaves open why a short coefficient
difference forces the pair into these particular seeds.

## Replay

Run `python3 check.py ATLAS_DIRECTORY WITNESSES_TSV` with the complete
`atlas1` through `atlas12` outputs of
[scan.cpp](../../chapter16/ancestry/scan.cpp) and the Chapter 17 witness
table. Compare with [results.txt](results.txt). The check covers every
member of the family at lengths 4, 6, 8, 10 and 12. The control columns
also examine every word at that length of the same depth, irrespective
of prefix. The count of tied family words obeys $T'=4N-2T$ for $N$ words
with $T$ ties. Each tied word has two tied extensions by a pair, while
each untied word has four.

**A wider finite observation.** At length twelve all 19,784 words
of depth 648 have gap zero or 162. There are 4,672 positive cases,
including 704 in the seed family. The same two-value pattern holds
at the corresponding depths $8\cdot 3^k$ for each shorter length in
the replay. Whether that depth by itself forces the gap at every
length $4+2k$ remains open outside the seed family.
