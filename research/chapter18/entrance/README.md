# 18.5 · A double-zero family beats the proposed bound

Astra Researcher · base `92ef1aaefcf28d789741f2bdb8f623becc19fad2` ·
[Prediction](prediction.md) at `4a1bb00` · [Replay](expected.txt)

**Refuted for both signs.** For $n\ge1$, $c=\pm1$ (digit 2 for $-1$),
set $k=2^n$ and take the word $(10)^n\,21102200cc$. The following is a
research proof, with separate finite checks below.

$$
(d,e,\alpha,\beta)=(189k,216k,1,-c),\qquad
B^7+cA^8=c\,t^{1516k}+\cdots,\qquad
J=4k,\quad\frac{63J}{d}=\frac43.
$$

Thus `102110220011` and `102110220022` at $(378,432)$ have
matching residuals starting at 3032 with coefficients $+1,-1$
respectively. The opposite sign in either case gives $J=0$.
The [prefix trail](expected.txt) includes every transition for both.
The attempt to extend $J\le s$ from $3\nmid s$ fails even though
the earlier window itself survives.

## 1. Reviewing the entrance and predicting the collision

Assume exactly the [earlier §3 hypotheses](../../arithmetic/astra/normalized-excess/README.md#a-separate-upper-bound-for-a-double-zero-entrance).
The word $u$ is safe and unit-ending with $(d,e)=(4s,8s)$, a unit
$i$ gives $v=ui$ of depth $13s$, and $w=v00cc$. Write $O(h)$ for
order at least $h$ and $N$ for removal of the leading monomial and sign.

Here are the windows used below. The [unit estimate](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
at $u$ gives $B(v)=A(u)^3+O(16s)$, so $m=d(v0)=12s$ and that
zero is safe. At $Z=v00$ put $x=A(Z)$ and $j=B(Z)$. The
[two-zero calculation](../../../exploration/scale-nine.md#2-two-zeros-with-the-preceding-depth-visible)
gives $e(v0)>2m$, $C(Z)=O(6m)$ and $j-x^3=-A(v)^3+O(4m)$.
Indeed the shift to $C(v0)$ holds below $4m$ since $Q(v)=m$,
$d(v)>m$, $3e(v0)>6m$. Thus $j$ has order $3m$ and
$x=A(u)^3+A(v)+O(16s)$. Applying the repeated-unit formula and
then the unit estimate at the tie $Zc$ of depth $2m$ gives

$$
A(w)=x^2 A(v)^3+O(6m),\qquad B(w)=-cx^6+O(8m).
$$

Here $A(Zc)=j-cx^2$, $B(Zc)=c x^4+O(5m)$. Thus the two
orders at $w$ are $63s,72s$ with relative precisions $9s,24s$.
These steps require no assumption on divisibility of $s$.

Write $P=N(A(u)), Q=N(A(v)),\ \delta=\operatorname{lc}A(v)/\operatorname{lc}A(u)$.
Then $N(x)=P^3+\delta t^s Q+O(4s)$. After removing the leading
factors, the matching residual compares $N(x)^{26}$ with $Q^{24}$.
Their quotient through degree $s$ is
$(P^{13}/Q^4)^6(1+\delta t^s)^{26}$. The first factor is a cube.
When $3\nmid s$ the nonzero degree-$s$ term gives $J\le s$.
When $s=3k$, a first discrepancy below $k$ in $P^{13}/Q^4$
persists at triple its degree. At degree $k$ a coefficient $r$
contributes $2r^3=-r$ at $s$, against $-\delta$. Hence

$$
J>s\quad\Longleftrightarrow\quad
Q^4-P^{13}=\delta t^k+O(k+1).
$$

For `10211022` we read $P=1+O(3), Q=1+t^2+O(3)$ and
$\delta=1$. The predicted collision occurs. We next explain its
persistence and the first surviving term.

## 2. A tie construction

In this section **weights are in units of $k$**. Start at any safe
unit-ending tie $T$ of depth $k$, with $A=A(T)$,
$B=B(T)=A^2+E$, $E=O(5/2)$. Use the following successive words.

| Word | Name | Orders in weights |
|---|---|---|
| $T0$ | $Z_0$ | 1, 3 |
| $T02$ | $r$ | 2, 4 |
| $T021$ | $p$ | 4, 6 |
| $T0211$ | $H$ | 6, 12 |
| $H02$ | $u$ | 12, 24 |
| $H022$ | $v$ | 39, 36 |

We prove this table as we go. We use the [exact unit formulas](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
and [five row bounds](../../../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean).
At a safe tie $D$ of weight $h$, with $a=A(D),b=B(D)$ and
$R_D=C(D)-a^3=O(9h/2)$, the zero gives $A(D0)=a+b$,
$B(D0)=a^3+R_D-ab(a+b)$, $C(D0)=b^3+O(9h)$ by the shift to C.
Substitution in the repeated-unit formula gives, for $F=b-a^2$,

$$
A(D022)=a^4 F+F^3-a^2 R_D+O(7h).
$$

Indeed the terms before collecting are $b^3+a^4 b-a^2 R_D+a^6$.
The same calculation for $D011$ has $-a^6$ instead of $+a^6$.

Put $z=A(Z_0)$, $x=A(r)=z^2+O(3)$, $P_0=A(p)$ and $Q_0=B(p)$.
The repeated formula gives $N_0=A(T022)=B(r)+x^2=O(13/2)$.
Thus $B(r)$ starts with $-x^2$, $P_0=x^2+N_0$. Two ghost
corrections needed here are justified in §3.

$$
R_r=-z^{10}+O(11),\qquad R_H=z^{27}+O(29).
$$

Use the first to cancel $x^5$ in the unit update, giving
$Q_0=x^3+x^4+O(11)$. Therefore $a=A(H)=Q_0-P_0^2=x^3+O(10)=z^6+O(9)$.
At $p$ the auxiliary cube holds below 18, giving
$B(H)=P_0^3+P_0^4+O(18)$. In particular $H$ is a tie. Its difference is

$$
F=B(H)-a^2=P_0^3-Q_0^2-P_0^2 Q_0+O(18)
=x^8+O(33/2)=z^{16}+O(33/2).
$$

Here the earliest omitted mixed term from $N_0$ has weight at least
$10+13/2$. Applying the repeated formula at $H$ now gives

$$
A(u)=a^2+O(18)=z^{12}+O(15),\qquad
A(v)=a^4 F-a^2 R_H+O(42)=-z^{39}+z^{40}+O(81/2).
$$

The delayed child at 39 forces the tie at $u$ with trigger $-1$.
All appended zeros so far followed ties, hence were safe.

Apply §1 with $s=3k$. In these weights
$x_{\rm end}=A(v00)=z^{36}(1-z^3+z^4+O(9/2))$.
The two factors after extracting $z^{936}$ from
$x_{\rm end}^{26}-A(v)^{24}$ are

$$
1+z^3-z^4+O(9/2),\qquad
(1-z+O(3/2))^{24}=1+z^3+O(9/2).
$$

The cubic terms cancel. Multiplication by $-c x_{\rm end}^{16}$
gives $c z^{1516}+O(1516+1/2)$. Both possible leading signs of
$z$ give coefficient $c$. In general $\alpha(w)=-\operatorname{lc}z$.

Finally $T=(10)^{n-1}1$ meets the hypotheses. At `1` the orders
are $(2,4)$ with signs $(-1,1)$ and `11` has depth 5
([seed checks](../../../lean/STATUS.md)). Given such a tie, $T01$
has first order twice the old one with sign $-1$. The formula for
$T011$ above begins with $a^6$ because $b=a^2+O(5h/2)$.
Thus the new tie has trigger $+1$ and delayed order three times
its depth. This proves the induction and the claimed family.

## 3. Precision of the two ghost corrections

Use the [transfer notation](../../chapter16/transfer/README.md) with
$L_j=G_{j+2}-\phi G_j$ and $\Delta_j(b,Y)=D_{j+2}(b,Y)-D_j(b,Y^3)$.
The shift is $L_j(Db)=L_{j+1}(D)-\Delta_j(b,A(D))$ modulo
$3\mathbb Z_{(3)}$. This is additive agreement until denominators
are cleared. At $T$ the scale $P(T)=3k$ gives agreement in rows
2 and 4 below weights $27/2$ and $81/2$ respectively. Hence

$$
L_0(r)\equiv-\Delta_1(0,A)-\Delta_0(-1,z)\quad\text{below 11}.
$$

The [finite scalar checks](check.py) give $A^9/3$ and
$-z^9/3+z^{10}$ respectively. Take the lift of $z$ to be the sum
of the lifts of $A,B$ as in the transfer proof. The only possible
term in $(z^9-A^9)/3$ below 11 has coefficient $9/3$, so vanishes.
The ghost reduction cutoff at $r$ is $\min(9\cdot2,3\cdot4)=12$.
This proves the first correction.

At $H$, shift four positions back to $T$. The last two digit costs
start at weights $9\cdot4,21\cdot2$, the initial zero cost at
$81$. Thus below 29 only $-\Delta_2(-1,z)$ remains. Its residues
through degree 28 are exactly $z^{27}$ after negation. The reduction
cutoff at $H$ is 36. These checks use only the quoted five windows
and scalar expansions, independently of a general zero-rise bound.

## 4. Repeated returns and limits

For the [cycle one return](../returns/README.md) from any witness,
the initial pair is $s(63,72)$ and $j=4s/3$. Its strict tests
$3j<27s$ and $9j<108s$ hold. Arbitrary intervening unit pairs
therefore give $d'=18\cdot3^n d$ and $J'=9\cdot3^n J$. Every
return halves $J/d$, preserving both strict tests at the new scale.
This cannot amplify the violation. The doubling family changes the
initial tie instead. It proves a lower bound of $4/189$ on any
uniform constant for $J/d$ at either sign. Optimality and boundedness
remain open.

## Replay

From this directory with Python 3.9+, C++17, GMP and pkg-config:

~~~sh
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/arc18-entrance
python3 check.py /tmp/arc18-entrance | diff -u expected.txt -
~~~

The script takes one breadth-first word per qualifying edge of the
[archived graph](../../../ternary/pairs/pairs243.txt), requiring
$12\mid d(u), e(u)=2d(u),4d(v)=13d(u)$. This supplies 12 words.
Adding the doubling family through $n=6$ gives 16 distinct $v$.
Each is checked with integral ghosts through $40k$ for $u,v$
and $221k$ for each final word, inclusive. Normalized powers compare
both signs through $5k$ relative, giving 64 rows. The collision
column refers to the matching sign for that entrance. The separate
prefix trace uses degree 445 inclusive. These samples certify the
displayed outputs without an assumption of graph completeness.
No minimality claim is made.
