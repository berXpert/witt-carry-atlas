# Level eight · The first differentiated scalar cost

Base `71f23a33cde26a237fae8f044d1af270e7f9504e` ·
[Prediction](prediction.md) · [Zero-prefix prediction](zeros-prediction.md)

For any number of initial zeros followed by seventeen units giving
orders $(13122,26244)$, let s be the leading sign of the second
response and d the final digit. Then
$$
 d=s\quad\Longleftrightarrow\quad [E]\ne0\text{ in }H^1(C_{33863}),
 \qquad E=sB_{\rm final}-A_{\rm final}^2.
$$
The sharp inclusive endpoint with trigger and class is **33862**,
nine below forecast. For `21111212212111111` and
`21111212212111112`, both with $s=1$, the classes there are
$2t^{33862}$ and zero. The [ghost check](verify.txt) evaluates
the sixteen endpoint words and siblings directly.

This is a research result for the stated family, with no
classification of interior zeros. It prices precision, leaving
individual measurement costs open. Write $\partial=t\,d/dt$ and
$h(F)=\operatorname{ord}\partial F$ with infinity allowed. The
[discrepancy complex](../cohomology/README.md) detects the first
noncube term at h. The test survives invertible substitution.

## Last two pairs

Use X,W for the responses after thirteen units, and call the last
four digits a,b,c,d. The [support theorem](../support/README.md)
gives first order 1458 and second order at least 2916. Put
$$
 P=X^2,\quad Y=W-aP,\quad z=Y_{2916},\quad s=z-c,\quad
 Q=aP^2-bY^2.
$$
We require $s\ne0$. The [wider map](../compose/README.md) at
scale 729 followed by the leading map at 2187 uses intermediate
exclusive cutoff $33863-21870=11993$, below $12392=17\cdot729-1$.
The factor $1+ds$ kills opposite digits. For matching digits,
$$
 \min(h(E),33863)=\min(26244+h(Q),33863),
 \qquad \partial Q=-a(P+bY)\partial P+bY\partial W.
$$

Measure offsets for P,Y,W from 2916 and for Q from 5832. We need
offsets through $1786=33862-32076$. The first noncube offset of
P is between 728 and 1084, checked at every prefix. For W it is
at least 1214 by the estimate below. When $1+bz\ne0$, P supplies
the first noncube offset of Q. Otherwise $P+bY$ has gap at least
486 by sparse support. Thus the derivative of P is needed only
through offset 1300. The undifferentiated factors are needed through
1058 and 572 respectively. W needs derivative precision through 1786.

The eight latest unit words have $a=b=c=d$ and one of four
thirteen-unit prefixes in [verify.txt](verify.txt). Then $P+bY=bW$.
The first noncube offset of P is 811, W starts at 975 and its
derivative is silent through 1786. This accounts for the endpoint
$32076+811+975=33862$.

## A direct control at eleven units

Use R,S for the responses after eleven units and p,q for the next
pair. Put $H=S-pR^2$. In the following formulas $O(n)$ means
order at least n, in absolute degrees. The [level-seven proof](../scale12/README.md)
at tripled degrees gives
$$
 X=R^3+pR^4+R^5-qH^2+O(2916),\qquad
 W=H^3+qH^4+O(4374),\qquad
 \partial W=qH^3\partial H+O(4860).
$$
Indeed the row bound at R for the auxiliary cube reaches 2916 by
[the differential estimate](../differential10/README.md#extra-precision-for-z).
For the auxiliary coordinate at H, the three preceding orders are
at least 486,324,162. Below 4860 the corresponding differentiated
scalar costs only use powers through 9,14,29. They all vanish,
as checked below. Earlier costs start at or beyond $81\cdot108$.
The divided third-power correction uses the second response at H,
of order 1458 with first noncube term at or above
$3\cdot486+728=2186$. Its derivative contribution starts no
earlier than 5102. The other term from the ninth power is later.
Finally H has no noncube terms below 1214 by sparse support, proving
the stated bound on W.

The [unit control](unit.py) reads full finite rows through 1942
after eleven units. This even permits X through 2914 and the
derivative of W through 4858. It uses the same endpoint test
through offset 1786. The [histogram](units.txt) covers all 43,776
matching histories without initial zeros.

## Reducing the zero-prefix calculation to degree 814

**Precision audit** · Starting SHA `b98746a55b712f4703c04a29bf02ba478172e737`.
The [audit](precision.md) establishes R,S as values through offset
652 inclusive, measured from 486 and 972. It establishes the Euler
derivative of S through 814. R can already differ in a noncube
slot at 653. The earlier argument changing only cube slots beyond
572 missed the truncation of a square in R. The [last comparison](unit.cpp)
now tests that the two routes of every later R error cancel on
each surviving branch. The resulting histogram is unchanged.
Downstream calculations needing eleven-unit values through 652
should use the corrected reduction, including its offset-648 term.

Now write A,B for the responses after nine units, i,j for units
ten and eleven, and $U=B-iA^2$, V for the responses after ten.
Write $C_9,C_{10}$ for the respective auxiliary coordinates before
appending i,j. By the [exact unit identity](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean),
$$
\begin{aligned}
 V&=C_9+iA^4+A^5-A^7-iA^8+iA^2B^2-A^4B,\\
 R&=V-jU^2,\\
 S&=C_{10}+jU^4+U^5+jU^2V^2-U^4V+O(1787).
\end{aligned}
$$
The $A^8$ term begins at 1296 and has no noncube term through
1300, so it can be omitted. For R through absolute degree 1138, the
square needs U through 814 and thus both A,B through at most 814.
For S through 1786 modulo unneeded cube slots, the fourth power
requires U through 814, and V in the products only through 652.
The [extended value calculation](precision.md) obtains $C_9,C_{10}$
through 1138,1624 respectively. The derivative calculations below
extend through 1300,1786.

### The surviving scalar cost

Use $D_k$ for the first response after k units and e for unit nine.
The original shorter value windows are
$$
 C_9=A^3+D_6^{27}+O(1059),\qquad
 C_{10}=U^3+D_7^{27}+O(1545).
$$
The longer derivative formulas are
$$
\begin{aligned}
 \partial C_9&=(eD_8^9-D_8^{10}+eD_8^{11})\partial D_8
                   -B^2\partial B+O(1301),\\
 \partial C_{10}&=i A^9\partial A-V^2\partial V+O(1787).
\end{aligned}
$$
The [reduction](reduce.cpp) restores noncube coefficients by
multiplying the Euler derivative coefficient by its degree modulo
three, the inverse of that degree.

To justify these formulas, use [the rational ghost differences](../../chapter16/transfer/README.md#notation-and-precision)
$L_k=G_{k+2}-\phi G_k$, where $\phi$ substitutes $t^3$.
A backward unit step subtracts the cost $\Delta_k$ evaluated on
an integral lift of the preceding first response. Agreement is
coefficientwise modulo $3\mathbf Z_{(3)}$. The first three cost
bounds follow from ordinary degree counting.

| Auxiliary | Minimum preceding orders | Last powers for values | Last powers for derivatives |
|---|---|---|---|
| $C_9$ | 108,54,36 | 9,19,29 | 12,24,36 |
| $C_{10}$ | 162,108,54 | 9,14,28 | 11,16,33 |

Earlier costs vanish by the [row bounds](../../../lean/WittCarryAtlas/Ternary/RowAgreement.lean).
For $C_9$ the next two lower bounds are $81\cdot18$ and
$189\cdot12$, for $C_{10}$ they are $81\cdot36$ and
$189\cdot18$. The subsequent bounds grow on each parity, and
the earlier zero and root bounds are larger.

For these shorter value windows, the only costs are $-T^9/3$ at position zero and
$-T^{27}$ at position two, with T the respective argument. In the
[normalized second ghost](../../../lean/WittCarryAtlas/Ternary/WordRows.lean)
the divided third power of the second response cancels the
$T^9/3$ contribution after subtraction of the cost. Indeed the
second response agrees with $T^3$ below $4r$ for $r=108,162$
respectively by [Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean).
Cubing and dividing by three preserves agreement below $10r$
using lifts agreeing below $4r$. Changing any lift by a multiple
of three is harmless for the divided power. The ninth power of
the current first response divided by nine is beyond the cutoff.
This leaves the displayed 27th powers.

For derivatives the first cost that survives is **power ten at
position zero**. With unit digit l, the coefficients of powers
10,11,12 in $T\Delta'_0(l,T)$ are $-l,1,-l$. The other two
positions give zero after differentiation in their tested windows.
[verify.py](verify.py) checks the binomial coefficients for both
signs as rationals before reduction. Since the cost is subtracted,
this gives the first terms in the derivative formulas. At $C_{10}$
the power eleven contribution starts at $1620+242=1862$ or later.
The derivative of the divided third power is retained explicitly.
That of the divided ninth power has order at least $8\cdot162+242$
at nine units and $8\cdot324+404$ at ten, both beyond precision.

The computation needs $D_6$ from 36 through 39, $D_7$ from 54
through 57, $D_8$ from 108 through 328, and A,B through 814.
[Recovering the offset-six term](precision.md) of $D_6$ uses these same
records. These requests hold uniformly over all initial zero counts.

## Finite coverage and replay

[rows.py](rows.py) uses [the complete finite rows](../../../exploration/finite-coverage.md#exact-finite-rows)
through 814. The full state agrees after 402 and 403 initial zeros.
Each of the 403 starting states supplies 512 prefixes of nine units.
The [reduced calculation](reduced.txt) enumerates i,j,p,q,a,b.
There are two admissible choices of c when z is zero and one
otherwise, with one matching d per choice. Of 17,641,728 matching
representatives, all are detected at 33862 or earlier. Only the
eight unprefixed examples attain 33862. The unit histogram agrees
at every degree with the separate longer-row control.

Both scans use [the decoder transition](../decoder/transition.cpp)
at modulus 2187. The larger cutoff gives a convolution bound
$1943\cdot2186\cdot2<2^{31}$. The lookup and reduction are research
calculations outside Lean. The all-zero-prefix result uses the
finite-row bounds and excludes histories with interior zeros.

Run from here with Python 3, C++17, threads and GMP. The temporary
rows occupy about 284 MB. Standard error shows batch progress.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B unit.py | diff -u units.txt -
python3 -B rows.py "$work/rows"
c++ -std=c++17 -O3 -pthread reduce.cpp -o "$work/reduce"
"$work/reduce" "$work/rows" 403 | diff -u reduced.txt -
c++ -std=c++17 -O3 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$work/ghost"
python3 -B verify.py "$work/ghost" | diff -u verify.txt -
python3 -B precision.py "$work/ghost" "$work/rows"
~~~
