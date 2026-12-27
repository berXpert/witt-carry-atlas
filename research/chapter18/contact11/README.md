# Contact after the sparse window

Base `6263f188bccfc48646ea890db2fa3ec03599095c` · [Prediction](prediction.md) `086d095` · [Independent measurements](measured.txt) · [Comparison](expected.txt)

**Research result.** For a tie $T$ consisting of any initial zeros followed by $2j+1$ units, $j\ge2$,
put $D=3^{j-1}$ and $s=\operatorname{lc} B(T)$. Orient by $s$ and set
$$
g=s(A(T)+B(T)),\qquad E=sB(T)-A(T)^2,\qquad H=g^7+E^3+g^5E.
$$
Suppose $E$ has order at least $14D$. Append `0211022` if $s=1$
and `0122011` otherwise, giving $v$, then append `00cc` for either
unit $c$. The final orders are $(1134D,1296D)$. Whenever
$\operatorname{ord} H<48D$ the matching excess is
$$
J=\operatorname{ord}H-18D.
$$
Otherwise $J\ge30D$. The [previous calculation](../next/README.md)
stopped below $27D$. The improvement uses the unit history of the tie.

## Where the extra precision comes from

Use weights in units of $D$, with $O(r)$ meaning order at least $rD$.
At T the [row agreement](../../chapter16/transfer/README.md#notation-and-precision)
gives $R_T=C(T)-A(T)^3=O(36)$. Here are the cutoff details.
Read digits from the right starting at index zero. At indices $2i,2i+1$
the preceding depths are at least $4D/3^i,2D/3^i$ respectively,
by [pair support](../support/README.md), except for the first unit,
preceded by a [depth-one prefix](../support/README.md#initial-zeros-and-coverage).
Multiplying by the scalar limits $9,21,27,81,189,243$ gives successive
lower bounds in weights of $36,42,36,54,84,54$. Six steps farther
left multiply those bounds by three. The exceptional first unit
costs $T_{2j}$ and the initial row costs at least $\min(T_{2j+1},3^{2j+2})$,
where $T_{k+3}=9T_k$.
Any preceding zero costs at least $3^{2j+2}$ since its preceding depth is one.
For $j=2,3,4$ the first unit costs $63,81,81$ in weights and
the initial row costs at least 81. Increasing j by three multiplies
the first cost in weights by three and the second by at least three.
Both reduction cutoffs $9d(T),3e(T)$ are at least $36D$. This proves
the assertion. The first unit estimate would give only 27 at $j=1$.

Use the oriented coordinates throughout the [seven-digit transfer](../collision/family.md#transfer-through-seven-digits).
By [the repeated formula](../entrance/README.md#2-a-tie-construction)
the first delayed response is now
$$
N=A(T022)=g^4 E+O(42).
$$
Indeed the omitted cube has weight at least 42, the auxiliary
correction at least $12+36$, and replacing the oriented first
response by g costs at least six additional weights. Here and below
suffixes in formulas are in oriented signs.

To track the other errors let $l=A(T02)=g^2+O(18)$,
$P=l^2+N$, $Q=l^3+l^4+O(66)$ at T021. At T0211 the first
response is $a=Q-P^2=g^6+O(54)$. The [two ghost corrections](../entrance/README.md#3-precision-of-the-two-ghost-corrections)
for Q and for $C-a^3=g^{27}+O(174)$ use only the successive
depths $6,12,24,36$ and the initial safe tie. In particular
$N=O(38)$ suffices. The new discrepancy is
$$
F=P^3-Q^2-P^2Q+O(108)=l^8+Nl^5+O(102)
 =g^{16}+g^{10}N+O(102).
$$
The Q error first meets weight 36, and $N^2l^3,N^3$ start at
112 and 114 or later. The repeated formula at this tie gives
$$
Y=A(v)=a^4 F-a^2g^{27}+O(246)
=-g^{39}+g^{40}+g^{38}E+O(246).
$$
The two errors limiting this step are $144+102$ and $72+174$.
At the preceding word $u$, $A(u)=g^{12}+O(90)$, so the
[double-zero entrance](../entrance/README.md#1-reviewing-the-entrance-and-predicting-the-collision)
with scale $18D$ gives $X=A(v00)=g^{36}+Y+O(270)$.

Thus $X/g^{36}=1-g^3+g^4+g^2E+O(30)$ and
$-Y/g^{39}=1-g-E/g+O(12)$. The first unit to power 26 agrees
with its inverse here by Frobenius. Cube the second before taking
power eight. Products of two corrections in either expansion have
weight at least 36. Hence
$$
(X^{26}-Y^{24})/g^{936}=-g^4-g^2E-(E/g)^3+O(30)
=-H/g^3+O(30).
$$
Removing just the common monomial preserves this leading coefficient
since $\operatorname{lc}(g)^{936}=1$. The normalized difference has
leading trit $-\operatorname{lc}(g)\operatorname{lc}(H)$ within
the window. Undoing orientation preserves both even powers. To obtain
the coefficient of $B^7+cA^8$ multiply by $-c$, since the entrance
gives $A=X^2Y^3$ and $B=-cX^6$ in original signs to relative
precision at least $162D$, and the common factor $X^{16}$ has
leading coefficient one.

## Level seven

All 56 [silent ties](../beyond10/README.md) satisfy the hypothesis
by the earlier E check. Their H offsets above $45D$ are
$0,3,9,27,51$. With $D=729$, independent precursor ghosts reproduce
the five previous measurements and give the remaining 51, including
the predicted signs. The largest J is 19734, thirty short of matching
[the earlier ratio](../support/README.md). This does not bound
normalized contact over all words.

Each row lists v, the leading trits of A and B there, J, and the
normalized difference trit. Pair support gives $\operatorname{lc}(g)$
equal to minus s times the first digit. The executable reads only v.
It computes through $216D+19926$ inclusive, using $A(v)+B(v)$ for
X in original signs since the second order at v0 exceeds $432D$.
Only $19926/3$ relative degrees of Y are needed because 24 is a
multiple of three. The comparison reads the earlier H data separately.

Run here with Python 3.9+, C++17 and GMP. Reduce the worker count
on smaller machines. The final line alone checks the saved rows.

~~~sh
c++ -O3 -std=c++17 measure.cpp $(pkg-config --cflags --libs gmp) -o /tmp/c11-measure
python3 -B sweep.py /tmp/c11-measure 5 | diff -u measured.txt -
python3 -B check.py | diff -u expected.txt -
~~~
