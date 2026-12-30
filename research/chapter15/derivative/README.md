# Derivative orders at one for two positive even runs

Astra Researcher · codex/astra-15-derivative · fetched base
00cc959a1a4ec78aa3c07050770d78cf041bdea3.
[Integer seeds and predictions](check.py) · [Output](results.txt)

**Research proof with finite seeds.** The [independent review](../recheck/README.md)
extends the precision in (7) and compares the two terminal signs.

Let $1\le h<k$, $v=k-h$, $w=1^{2h}2\,1^{2v}2$ and $s=x-1$.
Set $p=o(s\,dA_w(1+s)/ds)$ with $o=\operatorname{ord}_s$.
Then
$$
 p\equiv1\pmod3,\qquad c_1=(p-1)/3.
$$
This includes $k\equiv2\pmod3$, outside the equal-multiplicity domain.
In the [Cartier pair](../../cyclotomic/continuation/cartier.md) at
$j=(p-1)/3$ the left trit is zero and the right one is nonzero. Both
entries of every earlier pair vanish. The curve order is $2c_1$.

## Formula

Use $B=2\cdot3^h$. Start $a_1=10,a_2=28,a_3=106,a_4=262$. For $j\ge4$
put $r=3^j$ and
$$
 a_{j+1}=a_j+6r+
 \begin{cases}
 r+3\cdot3^{(j+1)/3}& j\equiv2\pmod3,\\
 0&\text{otherwise}.
 \end{cases}
$$
Write $a=a_h$ and
$$
 E=\begin{cases}
 4B & h=1,\\
 3B/2+3\cdot3^{(h+2)/3} & h\ge4,\ h\equiv1\pmod3,\\
 0&\text{otherwise}.
 \end{cases}
$$
For $v=1,2,3$, return $a+7B,a+25B,a+85B$ respectively.
For $v\ge4$ start $P_3=a+85B+E$. At $j=3,\ldots,v-1$, use
$r=B3^j$ and $P_{j+1}=P_j+6r+e_j$, with
$$
 e_j=\begin{cases}
 r+3(3B+E)3^{(j-4)/3} & j\equiv1\pmod3,\ j+1<v,\\
 2r/3-e_{j-1}& j\equiv2\pmod3,\ j+1=v,\\
 0 &\text{otherwise}.
 \end{cases}
$$
Return $p=P_v$. All increments are divisible by three.
Changing the final sign is essential. Using the internal transition
at $k=6,h=1$ would give 5044 instead of 4432.

## Inputs and notation

Write $O(L)$ for order at least $L$. Write $u_n$ for variation around
the constant output $b_n$ and $\dot u=s\,du/ds$. Use the
[centered ghosts](../../frobenius/two-rates.md#1-the-centered-input),
[scalar tripling table](../../../exploration/tripling.md) and
[differentiated recurrence (2)](../cartier/proof.md). The
term from $u_i$ in $\dot u_n$ is $K_{n-1-i}(b_i,u_i)\dot u_i$.
For $q=3^l$,
$$
 K_l(1,z)=z^q(1-z^{2q})/(1+z),\quad
 K_l(-1,z)=K_l(1,-z),\quad K_l(0,z)=z^{q-1}(1-z^{2q}).
$$
There is also the initial difference of unit kernels at scale $3^{n-1}$,
multiplied by $s$.

The undifferentiated update over two indices is
$$
 u_{m+2}\equiv u_m^3-D_1(b_m,u_m)-D_0(b_{m+1},u_{m+1})
 -\sum_{1\le i<m}\Delta_{m-1-i}(b_i,u_i)
 +\Delta_{m-1}(1,s)-\Delta_{m-1}(-1,s).
 \tag{1}
$$
Here $\Delta_l(b,z)=D_{l+2}(b,z)-D_l(b,z^3)$.
As in the centered ghost proof, use consistent integral lifts, subtract
the earlier equation evaluated at $s^3$, and reduce modulo the additive
subgroup $3\mathbb Z_{(3)}$ only after combining divided terms.
For units the first possible degrees of $\Delta_l$ start
$9,21,27,81,189,243$ and multiply by nine every three indices.
For zero the first degree is $3^{l+1}$ since
$D_l(0,z)=z^{3^{l+1}}/3^{l+1}-z^{3^l}/3^l$.

## A repeated pair calculation

Negating the variations on a stretch of negative digits changes the
two local signs to positive since $D_l(-1,z)=-D_l(1,-z)$ and the kernels
agree. Call successive variations $X_j,Y_j$ at scale $r$ with $r_+=3r$.
On a positive stretch the required windows are
$$
 X_+=X^3+X^4-Y^2+O(10r),\qquad
 Y_+=Y^3+Y^4-X_+^2+O(18r).                                   \tag{2}
$$
The leading order of $X$ is $2r$. Suppose a triple begins with
$d=o(Y)=5r+\delta$, $0<\delta<r/3$. In the next two pairs write
$Y=\sigma X^2+R$ with $\sigma=-1,+1$ respectively, at their own scales.
The first residual has order $3d$. The next two updates of a residual
of order $5r+\epsilon$, $0<\epsilon<r/3$, give $15r+\epsilon$.
Indeed $D=X_+-X^3=\sigma X^2R-R^2+O(10r)$ and
$R_+=R^3+Y^4+\sigma X^3D-\sigma D^2+O(18r)$.
The term $X^5 R$ wins since $15r+\epsilon<\min(15r+3\epsilon,16r)$.
Thus at the next triple start the order is $5(27r)+3\delta$.

For the derivative use $U=\dot X,V=\dot Y,P=o(U)$.
The calculation of [C15.4, (5)–(6)](../cartier/proof.md#two-short-derivative-windows)
uses only these windows and bounds, with either sign of the head of $X$.
Let $e_-$ be the preceding extra increment over $6r/3$.
For an internal positive step,
$$
 V=XU+H+O(6r+P_-),\quad H=Y_-^3 V_-,
 \qquad U_+=X^3 U+YV+O(P+8r).                                 \tag{3}
$$
A terminal negative sign on $Y$ changes $+YV$ to $-YV$.
The two next errors from $X$ have costs $P+4r$ and $P+8r$
respectively. The higher terms from $Y_-$ in the first formula cost
at least $P_-+2r/3+16r/3$. The next older kernel costs at least
$6r+P_-$ there, and $12r$ in the second formula.
For $P\le11r/3$, $0\le e_-<4r/9$, the gap of $H$ above $P+2r$
is $3o(Y_-)-10r/3-e_->2r/9$. Thus $o(V)=P+2r$.

At a triple start the increment is $6r$. At the second position with
positive sign, the cancellation leaves $X(X^2+Y)U$ with extra
$3d_{-}-4r$ by (2), where $d_-=o(Y_-)$. It is between $r$ and
$4r/3$, and $YH$ is $2r/3$ later. A terminal negative sign there
gives no extra. At the third position a positive sign gives
no extra. For a terminal negative sign the residual in $X(X^2-Y)U$
costs more than $r$ extra, so $-YH$ wins at extra $2r/3-e_-$.
All bounds propagate since $11r/3+6r+4r/3=11r$.
At a starting pair it suffices to have $o(V)=P+2r$ and the second
formula of (3).

## The initial negative run

Set $d=2h+1$. Continue the negative constants before the zero
hypothetically through $d+1$. At scale $3^j$, negate both centered
all-ones variations at indices $2j+1,2j+2$. Equation (2) follows from
[the centered windows](../../frobenius/two-rates.md#the-two-update-windows)
for $j\ge2$. The unit bounds there give the older kernel estimates
of (3) for $j\ge4$. At $j=4$ the seeds give $P=262$, $o(V)=424$,
$o(Y)=414=5\cdot81+9$. Thus the triple calculation gives $a_j$
and $o(Y_j)=5\cdot3^j+3^{(j+2)/3}$ for $j=4,7,\ldots$.
The shorter starts use the direct seeds.

Return to the original signs. Put $A=u_d$ and let $W$ be the hypothetical
variation at $d+1$. Thus $o(A)=B$ and $o(\dot A)=a$.
Write $L=W-A^2$. For $h\ge3$ the needed data are
$$
\begin{array}{c|c}
h\bmod3 & \text{initial data}\\ \hline
0 & W\sim -A^2\\
1 & o(W)=5B/2+3^{(h+2)/3}\\
2 & o(L)=5B/2+3\cdot3^{(h+1)/3}.
\end{array}                                                     \tag{4}
$$
Here $\sim$ means equal first terms. The last line follows from
the first residual, the first from the second residual. At $h=3$
use the same centered update at $j=2$ with $o(W_2)=36$ and
$W_2\sim A_2^2$ from the seed. This gives $W_3\sim -A_3^2$.

## The zero and the next three pairs

Assume $h\ge3$ until the small seeds below. Set $b_d=0$, followed by
positive constants. The last positive constant is changed to negative
when taking a terminal reading. Write
$$
 Z=u_{d+1},\quad X_j=u_{d+2+2j},\quad Y_j=u_{d+3+2j},
 \qquad r_j=B3^j.
$$
These $X,Y$ are in the original signs. We have
$Z=A+L$ exactly by changing $D_0(-1,A)$ to $D_0(0,A)$.
The [run bounds](../../geometry/two-run-excess-review.md#equality-criterion)
give $o(X_j)=2r_j$, $o(Y_j)\ge4r_j$. Use $X=X_0,Y=Y_0$,
$x=X_1,y=Y_1$, $z=X_2,t=Y_2$.

In this section $[n]$ denotes $O(nB)$.
At $m=d,d+1$ equation (1) gives
$$
 X=-Z^2+T+[6],\quad T=A^3-A^2L-AL^2,\qquad
 Y=W^3+A^4 W+[7].                                               \tag{5}
$$
The older unit terms start at $6B,9B$ respectively using
$o(u_{d-1})\ge2B/3$, $o(u_{d-2})=B/3$ and the tripling table.
For $X$, the divided cubes give $(A^3-Z^3)/3=-A^2 L-AL^2-L^3/3$.
For $Y$ the zero row contributes $-A^3$ below $7B$.
In $-D_1(1,Z)$ retain $Z^4+Z^5-28Z^6/3$.
The divided $-X^3/3$ cancels the fractional part through this window.
This leaves $L^3+Z^5-Z^2T-T^2=L^3+A^4L-A^6+[7]$, as claimed.
In particular $o(Y)\ge6B$. By (4),
$$
\begin{array}{c|c}
h\bmod3 & \text{consequence}\\ \hline
0&Y\sim A^6,\quad X^3\sim -A^6\\
1&o(Y)=13B/2+3^{(h+2)/3}<20B/3\\
2&Y\sim X^3,\quad o(Y-X^3)=13B/2+3\cdot3^{(h+1)/3}<20B/3 .
\end{array}                                                       \tag{6}
$$
Indeed $X^3=-A^6+[9]$ and $W^3+A^4W+A^6=L^3+A^4L$.

Now put $R=y+x^2$. The next four updates from (1) give
$$
\begin{aligned}
 x&=X^3+X^4+[9],& R&=Y^3+[20],\\
 z&=x^3+Z^{27}+x^5-x^2R+[36],&
 t&=y^3+y^4-z^2+[54].                                         \tag{7}
\end{aligned}
$$
Here is the precision audit. At $m=d+2$ the zero and $Z$ differences
start at $9B$. At $m=d+3$ the $Z$ difference starts at $21B$,
and $\Delta_0(1,X)=-X^9/3$ below $20B$
(the next scalar degree is ten). Combine with $-x^3/3$ since
$x=X^3+[8]$. At $m=d+4$ the difference $\Delta_2(1,Z)$
is $-Z^{27}$ below $36B$. Its contribution is needed for the stated expansion of $z$.
To check the gap, $D_2(1,Z^3)$ has a term at 30 and $D_4(1,Z)$
has the same one by the scalar difference formula below. The other
old terms cost at least $42B$. Expand $x^4-y^2=-x^2R-R^2$.
Here $R^2$ starts at or above $36B$, as do $x^6$ and $y^3$.
In particular, retain the actual $R$ in $x^2R$, since $R=Y^3+[20]$
alone only gives that product below $32B$.
At $m=d+5$ the $X$ and $x$ differences start at $54B$.
In all four updates, pre-zero terms obey the indicated cutoffs
by the same $2B/3,B/3$ bounds and the three-row tripling rule.

For the small gap just used, at $27\le i<36$ subtract
$D_2$ at $i/3$ (zero for nonintegral index) from $D_4$ at $i$ using
$[z^i]D_j(1,z)=\binom{3^{j+1}}i/3^{j+1}-\binom{3^j}i/3^j$.
The differences are integers with residues $2,0,0,0,0,0,0,0,0$.

Set $S=t-z^2$. By (7),
$$
 S=-x^3 Z^{27}+x^5R+[54].
$$
Indeed $S=y^3+y^4+z^2+[54]$, so the two $x^8$ terms cancel.
In $z^2$ the cross term using the error in $z$ starts at
$(18+36)B=54B$, and the square of $z-x^3$ also starts at $54B$.
This gives $z^5 S$ below $(90+54)B=144B$. The earlier $[33]$
remainder for $z$ only justified this product below $141B$, enough
for its use in finding the first order but short of the displayed precision.
At $m=d+6,d+7$, (2) is valid at $r=9B$.
Now (1) costs at least $108B,162B$ in old errors respectively
($\Delta_0$ on $y,z$, $\Delta_1$ on $x,y$, $\Delta_2$ on $Y,x$,
and $\Delta_3$ on $X,Y$). The same cutoffs scaled by three apply
to each later pair since the recent variations triple their lower
bounds and the older indices advance by two. More explicitly,
$L_{2l}\ge9\cdot3^l$, $L_{2l+1}\ge18\cdot3^l$ in the tripling table
give the bounds on post-zero pairs. The $Z$ index starts at $4,5$
with $L_4=189,L_5=243$ and each subsequence meets the scaled bounds
by checking three indices and multiplying by 81 every six indices.
The zero and pre-zero terms cost still more by the same table or the
exact zero difference.
Consequently
$$
 Y_3=S^3+z^5 S+[144]
 =-x^9 Z^{81}-x^{18}Z^{27}+x^{20}R+[144].
$$
Here $X_3=z^3+z^2 S+[90]$. The first two terms on the right cancel through
this window because $x=-Z^6+[8]$. By (6) and (7)
$o(R)=18B+E<20B$. Thus $o(Y_3)=138B+E$.

### Derivatives at the restart

Write $\langle n\rangle=O(a+nB)$ and use $U_j=\dot X_j,V_j=\dot Y_j$.
We have $a<2B$, $\dot Z\sim\dot A$, $U_0\sim Z\dot A$ and
$V_0=\langle4\rangle$. Indeed the preceding unit kernel at $d-1$
costs at least $2B$ in $\dot Z$, $6B$ in $U_0$, and $o(Y)\ge6B$.
The only term of lowest order in $U_1$ for either terminal sign is
$X^3 U_0$, of order $a+7B$. More explicitly the four next updates are
$$
\begin{aligned}
 U_1&=X^3 U_0+\langle9\rangle,\\
 V_1&=(x-x^2)U_1+H_1,\qquad H_1=X^9 U_0+\langle21\rangle
                  =x^2 U_1+\langle21\rangle,\\
 U_2&=xR U_1-x^2 H_1+\langle33\rangle,\\
 V_2&=z U_2+H_2+\langle51\rangle,\qquad H_2=-x^7 U_1 .
                                                                    \tag{8}
\end{aligned}
$$
These are internal signs. The $U_1$ error includes $K_2(1,Z)\dot Z$
of order $a+9B$. In $V_1$ the term $K_1(1,Y)V_0$ costs at least
$a+22B$, while $K_2(1,X)U_0$ has order $a+19B$.
For $U_2$ the coefficient on $U_1$ is
$K_1(1,x)+(y-y^2)(x-x^2)=xR+[30]$. The coefficient on $H_1$ is
$-x^2+[18]$. The next kernel at $Y$ costs $54B$ before differentiation.
In $V_2$, $K_1(1,y)V_1$ gives $-x^7 U_1$ to the stated precision and
the next kernel at $x$ costs $54B$. Earlier kernels clear all these
cutoffs since a step back triples the kernel exponent while the lower
bounds on the variations grow by at most a factor of two going forward
(use $4B$ for $Y$). The zero row has explicit kernel exponent $3^l-1$.

For a terminal sign at $U_2$ the two terms of order $a+25B$ add,
giving that exact order. Internally (8) gives $U_2=\langle31\rangle$,
$V_2=\langle49\rangle$. Hence for either sign
$$
 U_3^\pm=z^3 U_2\pm z^2 V_2+\langle87\rangle.
$$
The next kernel at $y$ costs $108B$. The negative sign leaves
$-z^2H_2$, of order $a+85B$. The positive sign gives
$$
 U_3=z^2(H_2-zU_2)+\langle87\rangle
    =-z^2 x^4 R U_1+\langle87\rangle .
$$
Indeed $z=x^3+[27]$ and $x^5 H_1$ cancels $H_2$ by (8).
Thus $P_3=a+85B+E$. Also $V_3\sim X_3 U_3$ since $K_1(1,t)V_2$
costs at least $a+157B$ and the next kernel at $z$ costs $162B$.

## Finishing the induction

For $h=1,2$, use direct seeds for the three terminal derivatives and
for $P_3$, $o(V_3)$ and $o(Y_3)$. All later steps use the same bounds.
In particular, the estimates on older terms in (2) at $j\ge3$ need
only the run bounds, valid also for the two small starts.
At $j=3$ we have $P_3\le11r_3/3$, $o(V_3)=P_3+2r_3$ and
$o(Y_3)=5r_3+3B+E$, where $0<3B+E<r_3/3$.
The second formula of (3) holds since the earlier kernel at $Y_2$
has cost at least $324B=12r_3$ and the preceding ones cost more.
The repeated pair calculation now proves the stated recurrence for
all $v\ge4$.

## Reproduction and scope

Run from the worktree root with Python 3 and assertions enabled.

```sh
dir=research/chapter15/derivative
python3 -B "$dir/check.py" | diff -u "$dir/results.txt" -
```

The seeds use centered integer ghosts in $s$ with inclusive caps 424,
900 and 2700. Each divided coefficient is checked. Reduction modulo
$3^{n+1}$ for final coordinate $n$ preserves the last trit, since
changing a lift by a multiple of three gains one additional power of
three on each cubing. Packed product slots strictly exceed
$(1+\mathrm{cap})(3^{n+1}-1)^2$ and products truncate before reuse.
The checker also compares the [45-row archive](../cartier/rows.txt)
on its 36 interior derivative orders and checks the [55-row archive](../review/centers.txt)
on the 45 interior Cartier orders. The printed $k=12$ values are
recurrence predictions. This argument uses no measurements from that
level, no assumption of injectivity and no Lean certificate for the
new formulas.
