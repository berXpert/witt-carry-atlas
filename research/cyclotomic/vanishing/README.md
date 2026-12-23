# 13.19 · One Artin element for the infinite discrepancy

Astra Researcher · `codex/astra-vanishing` · fetched base `107d6b11277e9ec63fac897c750ac78231023453`

A single explicit norm-compatible sequence of global units, after a quadratic extension split at 3, detects the **full order** of the discrepancy at every level. Over the original torsion field **every** sequence of global units fails this test. Both statements follow from reciprocity. For the actual Robert function the detecting symbols give an integral cyclotomic measure generating the augmentation ideal. Its first derivative is a unit. The exact value needed for $u=2$ remains open.

These are research arguments outside Lean. The unit construction, the point evaluation, the obstruction to using global units and the direct first-level calculation are independent of the height prediction. To identify the discrepancy we use the [13.15 local comparison](../robertnorm/README.md#what-happens-to-the-corrected-classes), the [13.16 point projection](../pole/README.md#global-direction-and-normalization) and the [13.18 degree calculation](../rootdegree/README.md#the-intersection-is-exactly-the-maximal-unramified-part) with their stated inputs.

## A unit with one split pair of places

Let $m=3^r$, $r\ge1$, $\pi=-3$, $\Phi=\mathbf Q_3(i)$ and $E:y^2=x^3+Ax$ with $A=-1156$. Write $L_r=\mathbf Q(i,E[3m])$ and $F_r=\Phi(E[3m])$. The full scalar group occurs locally, so there is only one place over 3 in $L_r$. Use generators $T_r$ of order $3m$ with $[\pi]T_{r+1}=T_r$ and $B_r=3T_r$. Choose $\sqrt{34}\equiv1\bmod3$ and put
$$
 c=i\sqrt{34},\qquad f(s)=\frac{1+cs}{1-cs},\qquad f_r=f(s(T_r)),
 \qquad s=1/\sqrt{x},\quad y=-\sqrt{1+As^4}/s^3.
$$
The formal branch is global at these points. For $Y$ the unique half of $T_r$ in $E[3m]$, duplication gives $s(T_r)=-2y(Y)/(x(Y)^2-A)$, with the sign fixed by the linear term. Thus $f_r\in L_r(\sqrt{34})$. The square root is outside $L_r$ since a quadratic subfield split at 3 contradicts uniqueness of that place.

Here the [triplication formula](../local/README.md#how-the-elliptic-unit-is-computed) has a useful integral form. For $X=f(s(Z))$ substitution of $cs=(X-1)/(X+1)$ and $A/c^4=-1$ gives
$$
 f(s([\pi]Z))=\frac{V(X)}{W(X)},\qquad
 V=X^9-12X^7+30X^5+36X^3+9X,\quad
 W=9X^8+36X^6+30X^4-12X^2+1 .
$$
For any value $t$ at the lower point, $V-tW$ is monic with constant $-t$. Its nine roots are exactly the nine values upstairs, distinct since $s$ is a parameter on the formal disc and $f$ invertible there. Starting at $f(0)=1$ shows integrality and unit status at **all** primes by induction. The nine lifts of $T_r$ are conjugate over $F_r$, giving $\mathrm N f_{r+1}=f_r$. The same polynomial gives the product identity for any formal point and all its nine preimages.

## Its Artin action on the rational point

Write $D=\sqrt{1+As^4}\,d/ds$, $g=D\log f$, and $P=(-2,48)$, $x_P=\log_E(P)/3\in\mathbf Z_3^\times$. Logarithmic differentiation of the nine-preimage product in the invariant parameter gives
$$
 \sum_{[\pi]Y=Z}g(s(Y))=\pi g(s(Z)).
$$
The derivative of each local inverse in this parameter is $1/\pi$. Iterating at the origin and subtracting consecutive totals leaves the primitive trace
$$
 \operatorname{Tr}_{F_r/\Phi}g(s(T_r))=\pi^r(\pi-1)g(0),\qquad g(0)=2c.
$$
Apply [Wiles's reciprocity law, Theorem 4](https://www.mathi.uni-heidelberg.de/~otmar/papervenjakob/explizitreciprocityLaw.pdf#page=10) to the norm-compatible sequence, including the level of order 3, and $2P$ in the formal group. Use the [13.12 convention](../artin/README.md#normalizing-the-artin-map). Dividing by 2 gives the coefficient against $T_r$ for the displacement of a $\pi^{r+1}$-division of $P$,
$$
 \pi^{-r-1}\log_E(P)\operatorname{Tr}g(s(T_r))=8c\,x_P\bmod 3m.
$$
Reversing reciprocity changes all signs together. Multiplication by $3(-1)^{r+1}$ converts the division point to an $m$-division. Thus the displacement is $(-1)^{r+1}8\sqrt{34}\,x_P\,iB_r$, up to that sign.

Use $(a,b)_r$ for the $m$th Hilbert symbol obtained by acting on an $m$th root of $a$ by the local Artin image of $b$. Write $M_r=M_{B_r,P}$ for the [Miller quotient](../local/README.md#from-the-artin-functional-to-a-power-test). Pairing the displacement with $B_r$ gives
$$
 \operatorname{ord}(M_r,f_r)_r=m,
$$
since $B_r,iB_r$ are a basis. This also follows from the [order-three conductor 2](../rootdegree/README.md#computing-all-local-breaks). The cubic character kills the real line in the first unit quotient by conjugation fixing $T_r$ and inverting $\mu_3$. The imaginary tangent $2c$ generates the other line.

One $\sigma$ in the absolute Galois group of $\bigcup F_r$ realizes these symbols simultaneously. At each $r$ take the closed coset in the absolute group of $\Phi$ lifting the Artin image of $f_r$ in $G_{F_r}^{\rm ab}$. Norm compatibility makes the cosets nested and compactness gives the lift. Embed the local group as a decomposition group. Each field $J_r=L_r(m^{-1}(Q-a_r P))$ of strict divisions splits at 3 by 13.18, so $\sigma$ fixes their union as well. For $\Delta_r=U^h_r M_r^{b_r}$ the local comparison gives
$$
 (\Delta_r,f_r)_r=(M_r,f_r)_r^{b_r-k_r}.
$$
Its order is exactly $d_r$ of 13.18. This is a single element on which the infinite discrepancy vanishes if and only if it vanishes identically. The choice of lift outside the abelian quotients does not affect any test.

## Why the global product formula does not kill the discrepancy

For every $v\in L_r^\times$ which is a unit away from 3 the two symbols $(M_{B_r,P},v)_r$ and $(M_{iB_r,P},v)_r$ are trivial. Indeed the Kummer extensions for both Miller classes are unramified away from 3 by the [point division argument](../rootdegree/README.md#the-intersection-is-exactly-the-maximal-unramified-part). Local units act trivially there and the [global product formula](https://www.math.u-bordeaux.fr/~dbenoua/Documents/vostokov-volume.pdf#page=3) leaves just one place. More generally this works for valuations divisible by $m$ away from 3.

In particular any such sequence given by a norm-compatible integral unit series $v(s)$ satisfying the nine-preimage product has $D\log v(0)=0$. Repeat the trace calculation with $v$ and use both Miller directions. They kill the whole displacement, so $4x_P D\log v(0)=0\bmod m$ for all $r$. This rules out a global unit in the original tower with the required tangent. Over $L_r(\sqrt{34})$ the involution changing the square root inverts $f_r$ and fixes the discrepancy and $\mu_m$. The two symbols over 3 cancel exactly in the product formula, even if each has maximal possible order. In particular the product formula cannot by itself establish vanishing at the chosen place.

## A simple zero of a measure from the actual divisor

Use the [degree-512 odd function](../robertnorm/README.md#removing-the-auxiliary-five) $h$. For $a\in A_r=(\mathbf Z[i]/3m)^\times$ define $p_r(a)\bmod m$ by
$$
 (h([a]T_r),f_r)_r=(M_r,f_r)_r^{p_r(a)}.
$$
Put $\ell(a)=j$ if $\mathrm N a\equiv\pm4^j\bmod 3m$, $0\le j<m$. Define
$$
 \nu_r(j)=(-1)^r\sum_{\ell(a)=j}\Re(a^{-1})p_r(a)\pmod m.
$$
These are the reductions of a bounded integral measure on $\mathbf Z_3$. Indeed multiply the upstairs symbols over the nine lifts of $a$, and cube to pass from $3m$ to $m$. The first entries multiply to $h([a]T_r)$ by Robert distribution, so restriction of reciprocity on the second entry gives precisely the downstairs symbol by $\mathrm N f_{r+1}=f_r$. For the denominator the $m$th pairing uses $3B_{r+1}=-B_r$, hence the inverse downstairs symbol by Weil pairing compatibility. Thus the sum of the lifted $p$ values reduces to $-p_r(a)$. The sign in $\nu_r$ removes this minus. The weights reduce compatibly. For any fixed residue class, summing its refinements therefore gives a compatible limit in $\mathbf Z_3$.

The total mass is zero because the unweighted projection is locally an $m$th power, by [scalar covariance at $-2$ and local matching](../sublinear/README.md#removing-the-unweighted-term-with-local-input). The derivative sign follows directly from the negative weight in $U^h_r$. For the power series
$$
 \mathcal H(X)=\int_{\mathbf Z_3}(1+X)^j\,d\nu(j)
$$
we obtain
$$
 \mathcal H(0)=0,\qquad
 \mathcal H'(0)\equiv(-1)^r k_r\bmod m.
$$
The independent calculation below gives $\mathcal H(X)\equiv X+X^2\bmod(3,X^3)$ after including the sign. Thus $\mathcal H$ generates $(X)$ in $\mathbf Z_3[[X]]$. This is an exact simple zero of the symbol measure. The infinite discrepancy on our element, in the compatible coordinates $(-1)^r(b_r-k_r)$, is
$$
 544x_P D_{\rm strict}/\lambda-\mathcal H'(0),
$$
with $D_{\rm strict}=H(Q-tP,Q-tP)$, $t=e(Q)/x_P$ and $\lambda=\log_3(4)/3$ as in [13.16](../pole/README.md#global-direction-and-normalization). The outstanding arithmetic problem is the *value* of this derivative. The simple zero alone leaves its unit factor free. For example replacing $h$ by $h^{1+3^j}$ for fixed $j\ge1$ preserves the distribution, vanishing tangent and first $j$ trits of the symbols but multiplies the derivative by $1+3^j$. This changes divisor multiplicities and is only a control.

## Independent cubic Hilbert calculation

The [replay](replay.txt) computes all 72 values of $p_1(a)$ before using the weights. It uses the existing curve, torsion polynomial, Miller formula and exact $h$ construction. It uses no previous matching exponent to compute any symbol. The unsigned blocks are $(0,1,2)$, giving $k_1=2\bmod3$ and $\nu_1=(0,2,1)$.

Here are the reduction details for [check.py](check.py). Write braces for additive cubic symbols, up to one common nonzero scale. We use [bilinearity, perfection and skew symmetry](https://server.mcm.ac.cn/~zheng/ant2.pdf#page=67). The Steinberg relation $\{z,1-z\}=0$ follows since $1-z$ is the norm of $1-\sqrt[3]z$ in the nontrivial case. In $F_1$ the absolute ramification index is 72. Units deeper than 108 are cubes by taking one third of their logarithm and exponentiating. The script checks $3\equiv s^{72}\bmod s^{108}$ in the torsion field. Calculations modulo 9 have depth 144.

Factor each principal unit by successively removing $1-a s^j$ with $a$ an eighth root of unity lifted from the leading residue. For $X=a s^j$, $Y=b s^k$ use Steinberg at $X(1-Y)/(1-XY)$ to get
$$
 \{1-X,1-Y\}=-j\{s,1-XY\}-\{1-Y,1-XY\}+\{1-X,1-XY\}.
$$
Teichmüller units are cubes. Each recursive pair has strictly larger sum of depths. For $j+k>108$ the symbol is zero directly by the same identity since $1-XY$ is a cube.

Write $C_j(a)=\{s,1-a s^j\}$. This is zero for $3\nmid j$ by Steinberg. For $j=3d<108$, put $b=a^3$ so $b^3=a$. Dividing by $(1-bs^d)^3$ leaves $1+3bs^d/(1-bs^d)^2$, giving
$$
 C_{3d}(a)=-\sum_{1\le t\le36/d}t C_{72+td}(b^t).
$$
Products of two terms of depth above 72 drop out. Every index increases because $d<36$. At 108 the residue functional is additive and kills the real line by the involution fixing $s$ and inverting $\mu_3$. Set $C_{108}(i)=1$. This is possible since otherwise the entire pairing would vanish by these recursions on the uniformizer and unit generators, contradicting perfection. The missing common scale cancels in $p_1$. Terms at depth 108 in the two input units may be dropped since the other argument is principal.

From the repository root, with Python 3.10+, python-flint 0.9.0 and PARI/GP 2.19.1 run

```sh
d=research/cyclotomic/vanishing
python3 -B "$d/check.py" "$(command -v gp)" | diff -u "$d/replay.txt" -
```
