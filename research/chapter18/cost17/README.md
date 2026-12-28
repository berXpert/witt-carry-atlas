# Level ten · The fourth sharp endpoint

Base `8606d33e198661b2888dc9205a834419e3522918` · [Forecast](prediction.md) · [Checks](expected.txt)

For any number of initial zeros followed by twenty-one units
giving orders $(118098,236196)$ with second sign s and last digit d,
$$
 d=s\quad\Longleftrightarrow\quad
 [sB_{21}-A_{21}^2]\ne0\text{ in }H^1(C_{304727}).
$$
The sharp inclusive endpoint given s and the class is **304726**.
Exactly eight matching words first register there. Use either
`2111121221122121` or `2111221221122121`, append any one unit,
then four copies of any unit. The [delay theorem](../delay15/README.md)
proves the lower bound and gives the opposite-digit controls.

This research argument combines earlier word results with a
finite reduction. It does not address interior zeros or prove
sufficiency at further scales.

## What iterates

Use the [third endpoint proof](../cost16/README.md) with its
row numbers increased by two. All series have the baseline powers
removed. Let $N=t^{1458}$, $M=N^3$, $\partial=t\,d/dt$ and
$h=\operatorname{ord}\partial$.

| Units | Last digits | Responses | Baseline degrees |
|---:|---|---|---|
| 13 | | x,y | 1458,2916 |
| 14 | p | H | 2916 |
| 15 | p,k | D,R | 4374,8748 |
| 16 | i | L | 8748 |
| 17 | i,j | X,W | 13122,26244 |

Put $H=y-px^2$, $L=R-iD^2$, $\rho=L_0=W_0$.
By the [previous bounds](../cost16/README.md#conventions-and-inherited-bounds),
$728\le\delta=h(x)\le1084$, $h(y)\ge1214$,
$2186\le\alpha=h(D)\le3244$ and $h(R)\ge3644$.
Also $6560\le h(X)\le9724$ and $h(W)\ge10934$.
For the upper bound append a matching pair and use the previous
endpoint, giving $101578-65610-26244=9724$.

For the last four units a,b,c,d set
$P=X^2$, $Y=W-aP$, $z=\rho-a$, $s=z-c\ne0$ and
$Q=aP^2-bY^2$. The [two maps](../compose/README.md)
apply with intermediate precision $304727-196830=107897$
below $17\cdot6561-1$. Opposite digits give zero class.
For matching digits the total shift is 236196 and Q has baseline
52488. Thus we need $h(Q)\le16042$. As before
$$
 \partial Q=-a(P+bY)\partial P+bY\partial W .
$$
When $1+bz\ne0$ we finish by 9724. Assume henceforth $1+bz=0$.

* If $\rho=0$ then $a=b$ and $P+bY=bW$. Let
  $u=\operatorname{ord}L\le\alpha$. Now $h(P)=4374+\alpha$,
  W starts at $3u$ and $h(W)\ge\min(8748+3u+\alpha,17496)$.
  This is the same unit expansion as at the third endpoint.
  It suffices to test $u\ge2808$ since $4374+3244+3\cdot2808=16042$.
* If $\rho\ne0$, reverse signs if necessary to set $\rho=1$.
  Then $a=-1,b=1$ and $\partial Q=(W-P)\partial P+(W+P)\partial W$.
  For $j=-1$ the second term wins at $8748+\alpha$.
  For $j=1$ divide by $M^2$. The remaining budget is **7294**.
  Use the [same coefficients C,K](../cost16/README.md#when-w-has-constant-term)
  on $\partial D,\partial R$.

For $i=-1$ we have $H_0=0$. The previous delay check gives
$v=\operatorname{ord}H\le973$, excluding 972.
The [two orders](../cost16/README.md#case-i--1)
for comparison are $9v-4374+1458+\delta$ and
$2916+3v+\delta$. The first wins below 972, the second
above it. In particular the earlier order is at most 6919.
The auxiliary proof there scales directly. Its required absolute
cutoff $8748+6919=15667$ is below $3\cdot5227$,
so the same scalar powers suffice. The mixed derivative starts
at offset at least $5832+486+728>6919$.

## Two remaining tests

Both tests can use $H_0=-1$ after a common sign reversal.
Write $\lambda=x_0$. For the delayed case $\rho=0$ this
sets $i=-1$. If $k=-1$ then $\alpha=1458+\delta$ by
differentiating the unit formula. Hence $u\le2542$, so
only $k=1$ needs testing.

For the remaining derivative case $\rho=i=j=1$, the argument
of [case i = 1](../cost16/README.md#case-i--1) gives a hit
at $\alpha$ unless $(R+D^2)_{1458}=\lambda$. Otherwise
$K_0=1$ and C vanishes below 1458. With $k=1$ the K term
wins at $2916+\delta$, leaving only $k=-1$.

For either k put $F_k=px^4-kH^2$, $q=H+x^2$, $S=R+D^2$.
The [unit windows](../delay15/README.md) give
$$
 D=x^3+NF_k+N^2 x^5+O(N^3),\quad R=H^3+kN^2 H^4+O(N^3),
 \qquad \partial R=kN^2 H^3\partial H+O(N^4).
$$

### Delay test, k = 1

Here $L=S$. First check $S/N=q^3/N-\lambda F_1$ through
1058. This excludes all $p=1$ from $u>2516$ by finite
calculation. For surviving $p=-1$ use
$$
 S/N=q^3/N-x^3 F_1+N(H^4+F_1^2-x^8)
$$
through 1459. The parenthesis contributes just 1 at offset
zero and nothing at one. Values of x through 1058 suffice
because the derivative of $F_1$ with respect to x holding y
fixed is $px(x^2+H)$ of order at least 486. Higher changes
are quadratic. Values of y through 1459 follow from the
same row-11 input as before. If U denotes the first
normalized response at twelve units and r the thirteenth
digit in the chosen orientation, then
$$
 y=U^3+r t^{972}U^4+\lambda t^{1458}+O(t^{1460}).
$$
The last term is the ninth row's first response to power
27 by the [auxiliary comparison](../delay15/README.md#uniform-auxiliary-window).
The two products require U through 486 and 487.

Among all representatives the only offsets above 2516 are
2673 (1610), 2754 (2) and 2917 (2). The first two are
below the threshold. The last two sixteen-digit words in
[the check](expected.txt) have $\alpha=2917$ because
$h(L)=\alpha$ and 2917 is prime to three. Thus
$h(Q)=4374+2917+3\cdot2917=16042$ with $c=d=a$.
They are exactly the alternating extensions obtained by
appending 22 at row 11 and using the delayed triple 121.
The reverse [transition](../delay15/README.md#when-does-the-delay-propagate)
requires order 3889 at the preceding delay for order
$8748+2917=11665$ and excludes larger orders in its image.
The finite test includes histories outside that image.

### Derivative test, k = −1

Put $F=F_{-1}$. For the coefficient calculation set
$T=S^3/N^3-D^3SR$. Through offsets below $N^3$ the previous
C,K are
$$
 C=-D(TD^3R+1),\qquad K=-(TD^3L+1).
$$
Indeed $L=R-D^2$, $D^4-L^2=-SR$, and $W+P=-1$,
$L^3=1$, $X=D^3$ at this precision. After dividing the
remaining derivative by $N^2$ we need a hit by **4378**,
since $7294-2916=4378$. We test only through 2380.
At this precision the combination is $V\partial x+J\partial y$ with
$$
 V=(C/N)\big(px(x^2-H)-Nx^4\big)-p x K H^3,
 \qquad J=-(C/N)H-KH^3.
$$
The omitted terms have order at least $N^2$ because C
starts at N and the derivative error in R is $O(N^4)$.

To compute through coefficient offset 1058 write
$d_1=(x^3-\lambda)/N+F$, $s_1=q^3/N-\lambda F$.
We have $s_{1,0}=\lambda$ by the test above. Then
$$
 C/N=(s_1^3-\lambda)/N-d_1,\qquad K=1
$$
through 1058. Indeed $D=\lambda+Nd_1$,
$R=-1+N(s_1+\lambda d_1)$ modulo $N^2$ and
$T=s_1^3+N\lambda s_1$ there. Division by N after
cubing needs $s_1$ through 838. Unless $(C/N)_0=1$,
V has nonzero constant and the answer is $\delta$.
Otherwise V vanishes below 486 by the sparse gaps and
$J_0=-1$.

For **p = −1**, the check through 1786 uses x,y values
through 1058 and derivatives through 1300,1786. All hits
are by 1732. The initial guess that this window would
also handle p = 1 failed even without initial zeros.

For **p = 1**, $y_0=0$. The conditions $s_{1,0}=\lambda$
and $(C/N)_0=1$ give $y_{486}=y_{648}=0$ respectively.
With $v=\operatorname{ord}U$ the [earlier test](../cost16/expected.txt)
therefore gives $234\le v\le325$, $v\ne324$.
Write $w=3v=\operatorname{ord}y$ and let e be the first
noncube offset at row 11. By [the earlier derivative computation](../cost16/README.md#the-extra-derivative-precision-at-row-12),
$$
 \delta=486+e,\qquad h(y)=972+w+e .
$$
A [Laurent expansion](algebra.py) through 1706 yields
$$
 V=(x^{36}+x^{34}y)y^3/N-(x^{21}+x^{19}y)y^9/N^4-x^3y^2.
$$
The program retains monomials $x^a y^b N^c$ of weight
$702b+1458c\le1706$. Its remaining terms factor as
$(1-x^{36})(x^4 y/N+x^6/N-x^7)$, beyond precision since
$x^{36}-1$ has order at least 4374.

Compare $3w-1458$, $9w-5832$ and $486+w=h(y)-\delta$.
The $2w$ term is later than the third. The first two
tie only at $w=729$, cancelling there only if $\lambda=1$.
Their minimum ties the third only at the excluded 972.
Without cancellation a hit therefore occurs by 2311.

At $w=729$, $\lambda=1$, through 1652 the formula reduces to
$$
 V=(1+y)(y^3/N-y^9/N^4)-y^2.
$$
It uses y through 1036. If V begins before 1215 the
first term wins. Otherwise test the combination through
2380. Since $h(y)\ge1943$, J is needed only through
437 where it is $-1$. The derivative of x is needed only
through 1165. For y use
$\partial y=r t^{972}U^3\partial U$ through 2380.
In the earlier scalar computation the power-eleven threshold
is 5346 in absolute degree, above $2916+2380=5296$.
Powers through 10,16,32 still suffice. The same two terms
cancel and the mixed derivative is at least
$1944+243+242=2429$. Thus U needs derivative precision
679 and value precision 388 in the cube. The largest hit
in this test is 2113.

## Replay and limits

The [scanner](scan.py) substitutes [these tests](next.inc)
after the [row-11 reduction](../scale13/README.md#reducing-the-zero-prefix-calculation-to-degree-814).
For the ordinary product the scanner verifies
[late derivative cancellation](../cost16/README.md#late-derivative-cancellation)
with $M=pV,N=K$. In the special test the first possible
row-11 derivative error is at $1215+486+653=2354$
or $972+729+653=2354$, after every observed hit.
This uses only row-11 values through 572 and derivatives
through 652 and 814 respectively. Thus the same 403 starting representatives and
all 512 nine-unit words with their four-digit extensions
suffice. The growth is in the number of reductions and
the extra cancellation test at 243. No fixed input bound
for arbitrary levels follows. The histogram blocks report
zero count zero and all representatives. They count the
refined delay test and the two residual derivative tests,
excluding cases resolved algebraically.

Run here with Python 3, C++17 and threads. The temporary
rows require about 284 MB. Existing complete level-eight
rows can be reused.

~~~sh
set -eo pipefail
work=$(mktemp -d)
python3 -B algebra.py
python3 -B ../scale13/rows.py "$work/rows"
python3 -B scan.py "$work/rows" | diff -u expected.txt -
~~~
