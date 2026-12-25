# 16.39 · Arithmetic across states

Base `5729b70248c4d470b10b837ca3eef96d3420d136` · [Replay](../../../CHECKS.md#cycle-eleven)

The same calculation works across different states. The choice of
continuation matters. We have an all-length **research proof** for
ties on words without zeros, a sufficient test for symmetry, and a
precision rule for predicting failures. For tails containing zeros
we also tested the [specific six endings](#seven-families-at-length-23).
A single complete classifier on the whole ternary tree remains open.

## Which sign is delayed?

Write 1 and 2 as +1 and −1 in the ternary field. Number digits from
one. On a zero-free word of odd length $2k+1$ form

$$
\beta=w_1-w_2-w_4-\cdots-w_{2k}\pmod3.
$$

If this is zero the two children have the same order. Otherwise the
word is tied and the child with sign $\beta$ is delayed. Even lengths
have no ties. Negation flips the delayed sign, so the only possible
failure is a difference in how long that delay lasts.

For example, the [history collisions](../partition/README.md) include
`122211` and `122212`. All measured orders agree at every prefix from
`122` onward. Append 1 to both. The former now delays sign 2 and gives
141 against 145 on its mirror. The latter delays sign 1 and gives
126 on both sides. Below we explain how to tell when a delay of 126
is forced before comparing the two words.

Among words starting in 1 the number off tie is exactly
$2^k(2^k-(-1)^k)/3$ at length $2k+1$. The even-position choices
ending at zero satisfy $N_0=0$, $N_{k+1}=2^k-N_k$ because each
nonzero residue has one way to reach zero. The k remaining signs
are free. Thus the off-tie proportion tends to one third.

## Proof of the rule

Use [row windows](../transfer/README.md) and let $A=U(w)$,
$B=U(w0)-A$, $d=\operatorname{ord} A$. We prove that at odd lengths
$d=2\cdot3^k$, the leading coefficient is $\alpha=-w_1$,
$\operatorname{ord}B\ge2d$ and $[t^{2d}]B=\beta$.
Start with $A=-w_1t^2+O(t^3)$ and $B=w_1t^4+O(t^5)$
by the one-digit calculation. Write $O(m)$ for order at least m below.

The initial three windows are 9, 21, 27. At odd lengths maintain
$W_0\ge 9d/2$, $W_1\ge9d$, $W_2\ge27d/2$. For a pair of
signs p,q set $X=B-pA^2$, of order at least $2d$. The first
ghost comparison gives $C=A^3+O(9d/2)$ and the unit identity gives
$B(wp)=A^3+pA^4+O(9d/2)$ of order $3d$.
Thus both signed children of wp have order $3d$. At wp the first
window and ghost cutoff both reach $9d$. Applying the unit identity
again yields

$$
A'=A^3+L+O(9d/2),\quad L=pA^4-qX^2,\qquad B'=X^3+O(8d).
$$

Hence $d'=3d$, the leading sign persists and $\beta'=\beta-p$.
The new first window is at least $\min(W_2,21d,18d)$ and the
second at least $\min(W_3,27d,42d)\ge27d$. The third is at
least $\min(W_4,81d,54d)\ge81d/2$ by $W_{j+2}\ge3W_j$.
For the stronger bound at length three, $W_4$ at length one equals
189. Subsequently $W_2\ge18d$ persists, so $W_0\ge6d$ from
length five. Then the remainder in $A'$ improves to $O(5d)$ by the
[full pair formula](../unitstates/README.md).

## A sufficient test from the digits alone

Put $Z=B-\beta A^2$, $a=A/(\alpha t^d)$ and $z=Z/t^{2d}$.
At a tie Z is the delayed response itself. Below degree $d/2$ in
a and z the only possible exponents are

$$
d\mu_i,\qquad \mu_i=(1-3^{-i})/2,\quad i=0,\ldots,k.
$$

Use vectors of their coefficients, initially (1) and (0).
For p,q put $r=\beta-p$ and
$h_i=\alpha((p-qr^2)a_i+qr z_i)$. Add h shifted one index to
the a vector and r times that shift to z, padding with zeros.

Indeed $a-1,z$ start at relative degree at least $d/3$ by induction.
In $L/t^{4d}$, the fourth power of a agrees with a and
$(ra^2+z)^2$ agrees with $r^2a-rz$ below $2d/3$.
Also $Z'=Z^3+rA^3L+O(15d/2)$, since $-2=1$ in the field.
Cubing preserves the index after rescaling. The correction shifts it
since $(1+\mu_i)/3=\mu_{i+1}$. This proves the support and update.

The first nonzero $z_i$ gives the exact order
$(5d-d/3^i)/2$ of Z. On negation a is unchanged in this range
and z changes sign, directly by the update. Therefore a failure
requires **every** retained $z_i$ to vanish at a tie. For `1222121`
the vector is (0,2,2,0), forcing 126. For `1222111` it vanishes,
giving only the lower bound 135. [Digit calculation](mode.py)

## Looking past the boundary

At an odd seed of length at least five retain H coefficients in
both a and z starting at $d/2$, where $H\le d/6$. Keep H fixed.
For offsets $0\le j<H$ use the same h formula on these new
vectors. Now add $h_j,rh_j$ to the old coefficients at offset $j/3$
(use zero for nonintegral indices). The previous expansion for Z
has error $O(8d)$ under the stronger windows. The linear expression
for L remains valid because $d/2+H\le2d/3$. Cubing triples the
offset and the correction preserves it. This proves the fixed-width
rule for arbitrarily many sign pairs. A first nonzero z at offset j
after the sparse range vanishes gives order $5d/2+j$. Two empty
windows mean abstain. A single empty window opposite a known delay
certifies a failure.

[Wide first step](wide.py) takes a longer initial reading of a and
$B/t^{2d}$ below degree d. For the first pair it retains all products
in L. The formulas above determine $A',B'$ below $5d,8d$ respectively,
so they supply the next windows with $H=d/2=d'/6$. Each later pair
uses [only the fixed windows](beyond.py) alongside the digit test.

## Retrospective checks

[All zero-free words through 13](results.txt) passed the tie and
truncated order checks. At length 13 the digits alone exclude 1,344
off-tie and 2,375 symmetric pairs, leaving 377 including all 85
failures. [Adaptive replay](adaptive.txt) uses wider readings only
where both sides reach the cutoff.

| Seed length | Pairs examined | Off tie | Equal delays | Failures | Still open |
|---|---:|---:|---:|---:|---:|
| 7 | 4,096 | 1,344 | 2,637 | 59 | 56 |
| 9 | 56 | 0 | 30 | 24 | 2 |
| 11 | 2 | 0 | 0 | 2 | 0 |

The last two are `1222112112212` and `1222212112212`. The earlier
prefix exchange preserves their delays 3807 and 3889. An independent
[direct seed extraction](refined.txt) gives the same counts starting
two digits later, with the final length-13 seeds omitted for length 13.
On the 208 zero-free pairs in the selected length-17 panel the adaptive
test leaves eight unresolved. The [larger four-digit calculation](../unitstates/README.md)
covers all 208 and 24 other pairs across eight starting states.
These are endpoint labels. Selection and earlier failures matter.

## Seven families at length 23

We used the [prior predictions](../filter/gate.txt) and their
[early excesses](../filter/early.txt). A separate [ghost traversal](direct.cpp)
computed both orientations through the endpoints, without using
the shared polynomial or expected orders. It packs coefficients in
GMP slots bounded above by $M(nM)^{e-1}$ for length n, maximum
coefficient M and power e. Degrees below 592000 suffice, with an
assertion for every nonzero order. [406 rows](orders23.txt) include
every distinct required prefix at lengths 14–23.

| Families | Short gap | Long gap | First failures | Symmetric |
|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | 6 |
| 2 | −108 | −324 | 12 | 0 |
| 4 | 81 | 243 | 24 | 0 |

Each family has two short and four long endpoints. All 42 signed
gaps matched. [Scoring](check23.py) also checks both child orders
per side, the [earlier census](../predict/results.txt) through 13
and all remaining proper prefixes. No earlier failure occurred.
[Results by root](summary23.txt). These are seven selected families.
The [Lean result](../shared/README.md) proves the gap relation under
explicit endpoint hypotheses.
