# Two coefficients and a surviving odd monomial

Astra Researcher · C16.55 · Base `7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd`.

**Written results.** The two signed sums of [Cycle 30](../prefix30/README.md)
at the last intercept use only two coefficients of the same ordinary
polynomial, up to constants. For every $n\ge10$ the opposite-prefix
projection of their sum has rank at least one. The latter proof uses a
finite coefficient check and the [Cycle 26 shift](../growth26/README.md).
These results give neither the exponential bound of [C16.55](../central/limit.md)
nor a positive lower bound on the kernel certificate itself. No Lean
verification of these arithmetic results is claimed.

## From two sums to two slots

Work over $\mathbf F_3$, with $n\ge3$, $m=n+1$, $q=3^n$, $h=q+2$,
and $X_n=X_m=0$. Put $Z=Z_m=u^{3q}F_m(1+1/u)$ and $Z_k=[u^k]Z$.
By Cycle 30 this polynomial is odd of degree at most $3q-2$,
and $Z_1=-1$ by the leading coefficient of $F_m$.
Set $w=u^3-u$, $T=-\sum_{a\ge0}w^{3^a}$, and write
$$
 G(u)=(u^6-1)(1+u)Z(u)=C(w)+uD(w)+u^2 E(w).
$$
The signed components are $A=[w^h]TD(w)$ and $B=[w^h]T^2E(w)$.
In the following equations each quantity is a function of the digits.
Put $U=Z_{q+2}$ and $V=Z_{2q+1}$. Then
$$
 \boxed{A=1-V,\qquad B=U+V-1,\qquad J=A+B=U.}
$$

Indeed $[w^h]C=0$ by degree. For $b=0,2$ and any polynomial $L$,
the residue substitution $w=u^3-u$ gives
$$
 [w^h]T^b L(T)=-[u^{h-b}]\frac{L(u)}{1-u^6}.
$$
Here $dw=-du$, $h$ is odd, and
$(1-u^2)^{h+1}=(1-u^{2q})(1-u^6)$ with $2q>h$.
One can lift the change of parameter to characteristic zero before
reducing, as in Cycle 30. Applying this with $b=0,L=G$ gives
$J=[u^h](1+u)Z=U$ by oddness. The direct probe $f_n=J-1$ also
follows by changing variables in $[z^h]Y_m$ as in Cycle 30, since
$[u^2](1+u)Z=Z_1$.

Translation by one fixes $w$, so
$E(w)=-G(T)-G(T+1)-G(T-1)$. The case $b=2$ yields
$$
 B=[u^q]\frac{G(u)+G(u+1)+G(u-1)}{1-u^6}.
$$
The unshifted term gives $-Z_q$. The two translated summands after
division are
$$
 u^3\frac{1-u}{(1+u)^3}Z(1+u),\qquad
 u^4\frac{Z(u-1)}{(1-u)^3}.
$$
In the second coefficient replace $u$ by $-u$ and use oddness of $Z$
and $q-4$. Their sum at degree $q$ is
$$
 [u^{q-3}](1+u)^{-3}Z(1+u)
 =\sum_{k\ \mathrm{odd}}Z_k\binom{k-3}{q-3}.
$$
For $k=1$ the binomial is $q-2=1$ in the field. For $3\le k<3q$
only the residue of $k-3$ modulo $q$ matters by Frobenius. Residues
$q-3,q-2,q-1$ each give one, and all others give zero. Among the
allowed odd $k$ these are $q,q+2,2q+1$. Cancel $Z_q$ and use
$Z_1=-1$ to conclude.

An equivalent check in the original coordinates, writing
$Y_m=z^{3q}F_m(1/z)$, is
$$
 B=\sum_{a=0}^{q-3}[t^a]F_m(t)
    -\sum_{k=1}^q(1-k)[z^k]Y_m.
$$
For the translated term above, oddness gives
$Z(1+u)=(1+u)^{3q}F_m(u/(1+u))$.
Substitute $t=u/(1+u)$ in the coefficient residue. This gives
$[t^{q-3}](1-t)^{-1-2q}F_m(t)$, the first sum.
Similarly $Z_q=[u^q](1+u)Z$ becomes
$[z^q](1-z)^{-2-2q}Y_m$, the second sum before subtraction.

Take $j=\lfloor(n-1)/2\rfloor$, and let $P$ take row differences
$x$ minus $-x$ on one representative of each nonzero prefix pair.
Constants disappear. The vertical stack of $PA,PB$ has the same
row space as the stack of $PU,PV$, by an invertible two-by-two
change. Thus the desired kernel gain for $A$ against $B$ is exactly
$$
 \dim\big(\operatorname{row}(PU)+\operatorname{row}(PV)\big)
 -\operatorname{rank}(P(U+V)).
$$
Reversing the two components replaces the last rank by
$\operatorname{rank}(PV)$. Full vertical rank requires independent
rows within both $PU,PV$ and zero intersection of their row spaces.

## A uniform witness in the sum

For $r=1,2$ consider the reduced digit monomial
$$
 M_r=X_r\prod_{b=r+1}^{n-1}X_b^2
$$
with earlier exponents zero. The coefficients in $f_n$ satisfy
$$
 [M_1]f_n=0\quad(n\ge3),\qquad
 [M_2]f_n=(-1)^n\quad(n\ge10).
$$
In particular the first odd choice fails at every length.
The second also vanishes at $n=4,7,8,9$.

For $j\ge2$ the prefix part of $M_2$ is odd under simultaneous
trit negation. Extract the all-square suffix column by interpolation.
If this column had zero opposite differences it would be an even
function on the prefix. Uniqueness of reduced interpolation would
force every odd prefix coefficient to vanish. This proves
$\operatorname{rank}(PJ)\ge1$ at the central cut for all $n\ge10$.
The witness uses just one suffix column.

### Propagation

Use [Cycle 26, shift fact 2](../growth26/README.md#two-shift-facts)
with first positive digit $r$, $d=r$, $i=n$, $m=i+1$, and prescribed
exponent zero at digit $i$. In its weighted recurrence the residual
degree is
$$
 e=2r+2\sum_{b<r}(3^b-1)+(3^r-1)=2(3^r-1).
$$
Consequently $(-1)^{n+1-r}[M_r]f_n$ stays fixed on increasing $n$
by one when $n\ge r+2+e/2$, which is 5 or 12 respectively. This uses
only insertion of a square before the final zero. The binomial
sequence result for large reading distance does not apply at distance
one. It remains to check a bounded number of coefficients through the
two thresholds.

### Finite arithmetic for the seeds

Here are the details of [pivot.py](pivot.py), adapted from the
[weighted ghost computation](../growth26/check.py). Use the weighted
$H_l,T_l$ of Cycle 26, with digit relations
$X_b^3=z^{2(3^b-1)}X_b$. Set all digits through $r$ to zero in
$H_l$ to obtain $S_l$, and put $C_l=S_l+X_l$ for $l>r$, $C_l=S_l$
otherwise. In degrees through $e$ the later digits have cube zero
since $2(3^{r+1}-1)>e$. The recurrence becomes
$$
 S_m=T_m-\sum_{1\le k<m}\frac{z^{3^k-1}}{3^k}C_{m-k}^{3^k}.
$$
Only lags one and two can contribute. The script multiplies through
by nine, checks divisibility and retains residues modulo 27 before
division. Substituting reduced input coefficients suffices since
raising congruent inputs to $3^k$ gains $k$ factors of three.

For the contribution linear in $X_r$, divide out $z^{2(m-r)}$
and call the result $L_m$, with $L_r=1$ for the inserted digit.
One can work before reduction in $X_r$. A reduction from $X_r^3$
would cost the entire residual budget $e$, and higher reductions
cost more. At residual degree zero only lag one and one copy of the
digit-dependent part can propagate beyond the first step. Indeed
$v$ copies from coordinate $l=m-k>r$ cost at least
$3^k-1-2k+2(l-r)(v-1)$. At $l=r$ the only possible lag is one
and the pure cube cancels. Thus the unreduced degree-zero part has
$X_r$-degree at most two. No cube reduction can contribute.
Taking the ordinary linear term in the weighted ghost recurrence
now cancels the denominator exactly and gives
$$
 L_m=-\sum_{1\le k\le m-r}
 z^{3^k-1-2k} C_{m-k}^{3^k-1} L_{m-k}.
$$
Again lags above two cost at least 20. The script queries the
coefficient of $z^e\prod_{r<b<n}X_b^2$ in $L_{n+1}$ recursively.
The [seed output](pivot.txt) proves the stated signs and zeros in
combination with the shift. This is a written proof with finite
arithmetic, not an asymptotic estimate from sampled ranks.

## Replay

[slots.py](slots.py) separately verifies both signed functionals on
all 1,618 odd basis monomials below the cap $3q$ for $3\le n\le6$,
using the original cubic reduction. This check includes each
monomial's $Z_1$ contribution before specializing to actual inputs.
The [counts](slots.txt) are not ranks of digit tables.

Run from the repository root with Python 3.9 or later and assertions.

~~~sh
set -eo pipefail
D=research/chapter16/oppositerecurrence
for name in slots pivot; do
  python3 -B "$D/$name.py" | diff -u "$D/$name.txt" -
done
~~~

For an independent comparison on any complete lexicographic table
of triples $A,B,f_n$, the same coefficient is
$(-1)^{n-r}\sum_x x_r f_n(x)$ over words with the first $r-1$
digits and $X_n$ zero. This follows by extracting a linear exponent
with the negative first moment and every square with the negative
sum. The comparison through ten gives the two seed lists above
where defined, with $[M_1]f_n=0$ also at seven through ten.

**Handoff.** A next test is to propagate odd witnesses with distinct
suffix columns. The bounded-degree shift above cannot do that at the
central cut by itself. Dropping even one square at a suffix position
adds at least $3^{j+1}-1$ to the degree budget, exceeding the linear
range of the shift argument for large $n$. A separate route is to
compare the two row spaces at the single slots $q+2$ and $2q+1$.
