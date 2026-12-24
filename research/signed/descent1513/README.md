# 14.6 · Two explicit obstruction classes on 1513

Astra Researcher · `codex/astra-sha-1513` · fetched base `91a9ee126f16b72e66a891d3548e9e6d184257b2`

For $n=1513=17\cdot89$ and $E:y^2=x(x-n)(x+n)$ the result is
$$
 \operatorname{rank}E(\mathbf Q)=2,\qquad
 \mathrm{Sha}(E/\mathbf Q)[2^\infty]\simeq(\mathbf Z/2)^2 .
$$
The two points in the [original height pair](../unit-tests/replay.txt) generate a lattice of odd index modulo torsion. The fourfold contribution to the conjectural arithmetic factor comes from the two independent classes below. This argument uses no leading coefficient, analytic rank, global finiteness of Sha or numerical rank output. It leaves the odd index and the odd-primary groups to separate investigations.

## Full 2-Selmer group

Use [split 2-descent and the Kummer sequence](https://math.mit.edu/~poonen/f01/weakmw.pdf#page=6) with roots $(e_1,e_2,e_3)=(0,n,-n)$. The map records the three square classes of $x-e_i$. Their product is trivial. At a root replace the zero entry by $3e_i^2-n^2$, and at the identity use $(1,1,1)$. We multiply square classes coordinatewise. The images of $(0,0),(n,0)$ are
$$
 T_0=(-1,-n,n),\qquad T_n=(n,2,2n).
$$

At every odd prime outside $17,89$, the local image consists of **all four unit triples of square product**. For nonintegral $x$ all three valuations agree and are even since their sum is even. For integral $x$ at most one factor has positive valuation, so that valuation is even. The root cases follow from the displayed torsion images. For equality, reduction identifies the local quotient by doubles with $E(\mathbf F_p)/2$, since the formal group is uniquely 2-divisible there. This quotient has size four by full rational 2-torsion. Thus no further local conditions remain at good primes.

Global representatives have squarefree entries supported on $-1,2,17,89$. There are $16^2=256$ triples of square product. Real solubility requires the third entry positive and the first two of equal sign, leaving 128. At 2 the first entry must have even valuation. Indeed for even integral $x\ne0$ the other factors are units, for odd $x$ the first is a unit, and for nonintegral $x$ all three valuations agree. The torsion triples satisfy this requirement too. This leaves 64 candidates, with the other two valuations equal modulo two.

Multiplication by $T_0$ clears negative signs and multiplication by $T_n$ removes any remaining factors of two if necessary. Each orbit has one representative
$$
 (a,b,ab)\quad \text{in square classes},\qquad a,b\in\{1,17,89,n\}.
$$
Each is positive and trivial locally at 2 since $17,89\equiv1\bmod8$. At $p=17,89$, $-1,2$ and the other prime are squares. For the latter use $89\equiv4\bmod17$ and quadratic reciprocity. Therefore the two torsion triples at $p$ reduce to $(1,p,p)$ and $(p,1,p)$ in local square classes. They realize every pattern needed. All 64 candidates lie in the Selmer group.

Here are the free directions and two more Selmer classes, normalized modulo torsion. The table gives squarefree representatives.

| Class | Triple |
|---|---|
| $P=(-1088,34680)$ | $(17,n,89)$ |
| $Q=(-1225,-31080)$ | $(n,n,1)$ |
| $A$ | $(17,1,17)$ |
| $B$ | $(1,17,17)$ |

These four rows are independent modulo torsion. In the first two entries the 89-parities distinguish $P,Q$ and the remaining 17-parities distinguish $A,B$. Together with $T_0,T_n$ they give a basis of $\operatorname{Sel}_2(E)$.

## A Cassels pairing with one contributing place

For the explicit pairing use [Shukla–Stoll §3.2, equations (3.9)–(3.10)](https://arxiv.org/pdf/2302.01640#page=7), using their $\Gamma_i$ as our $u_i$. For the radical and alternation use [Fisher–Schaefer–Stoll §3](https://www.dpmms.cam.ac.uk/~taf1000/papers/casselspairing.pdf#page=3). Given triples $\beta,\beta'$ in the Selmer group, take cyclic $(i,j,k)$ and form
$$
 H_i=\beta_j u_j^2-\beta_k u_k^2+(e_j-e_k)t^2.
$$
The equations $H_i=0$ express that all $\beta_i u_i^2+e_i t^2$ agree. Let $L_i$ be a rational tangent to the conic in variables $(u_j,u_k,t)$ and $q_v$ a point of the intersection over $\mathbf Q_v$ avoiding the tangents. The pairing is the product over places and $i$ of $(L_i(q_v),\beta'_i)_v$, the quadratic Hilbert symbols. Rational rescaling of a tangent is harmless by reciprocity.

These are the conic points and tangent coefficients, **each in cyclic order** $(u_j,u_k,t)$. The points only have to lie on their indicated conics.

| First class | $i$ | Conic point | Coefficients of $L_i$ |
|---|---:|---|---|
| $A$ | 1 | $(289,75,2)$ | $(17,-75,356)$ |
| $A$ | 2 | $(45,44,1)$ | $(45,-44,-89)$ |
| $A$ | 3 | $(19,68,1)$ | $(19,-4,-89)$ |
| $B$ | 1 | $(87,91,2)$ | $(-87,91,-356)$ |
| $B$ | 2 | $(19,68,1)$ | $(-19,4,89)$ |
| $B$ | 3 | $(51,8,1)$ | $(3,-8,-89)$ |

For $\langle A,B\rangle$ only $L_2,L_3$ enter, both against 17. The real, 2-adic and 89-adic factors are trivial because 17 is a square there. At 17 use the local point
$$
 (u_1,u_2,u_3,t)=(\sqrt{89},0,\sqrt{178},1)\equiv(-2,0,5,1)\bmod17 .
$$
The two roots lift by Hensel. This point lies above $(n,0)$. The tangent values modulo 17 are $(15,3,9)$. Their relevant product is $3\cdot9\equiv10\bmod17$, a nonsquare. For a unit against the uniformizer 17 the symbol is the Legendre symbol, giving **$-1$**.

For the reverse order $\langle B,A\rangle$ use
$$
 (0,\sqrt{-89},\sqrt{89},1)\equiv(0,-8,-2,1)\bmod17 .
$$
This point lies above $(0,0)$. The tangent values are $(5,8,9)$ and the product of the first and third is $11\bmod17$, again a nonsquare.

### All other places

At a good prime $p$ use primitive integral coordinates. Avoiding tangent zeros is possible since the smooth covering has a local point and the forbidden intersections are finite. For each contributing row let $L_i'$ reverse the sign of the $t$ coefficient of $L_i$. On $H_i=0$ the identity $s L_i L_i'=W^2$ has the following data.

| First class | $i$ | $s$ | $W$ |
|---|---:|---:|---|
| $A$ | 2 | 1 | $45u_1-44u_3$ |
| $A$ | 3 | 17 | $19u_2-68u_1$ |
| $B$ | 1 | 1 | $91u_2-87u_3$ |
| $B$ | 3 | 17 | $8u_1-51u_2$ |

If both linear factors vanished modulo $p$, then $t$ and $W$ would vanish too. The two linear forms in $u_j,u_k$ have determinant of absolute value 89 or 712, a unit at $p$. Thus $u_j,u_k$ vanish, and the other conic equations force $u_i$ to vanish. This contradicts primitivity. Consequently $v_p(L_i)$ is even, and the symbol against the unit 17 is trivial. This proves both global pairing values without a prime cutoff.

## From the pairing to the whole 2-primary group

The alternating pairing has radical the image of $\operatorname{Sel}_4(E)\to\operatorname{Sel}_2(E)$. Rational Kummer classes lie in that image. The nontrivial pair $A,B$ forces codimension at least two, and the four independent rational classes force dimension at least four. Hence the radical **equals** $E(\mathbf Q)/2E(\mathbf Q)$ and has dimension four. As the rational 2-torsion has dimension two, the rank is exactly two. The two independent torsion columns exhaust the torsion contribution modulo doubling, proving that $P,Q$ are 2-saturated modulo torsion.

By Kummer exactness the quotient is $\mathrm{Sha}(E/\mathbf Q)[2]$, of dimension two. If a class of order four existed, lift it to $\operatorname{Sel}_4(E)$. Its image in $\operatorname{Sel}_2(E)$ would project to its nonzero double in Sha. This is impossible since the image is already the rational subspace. Every class of higher 2-power order would give one of order four. Thus the 2-primary group has order **exactly four** and exponent two.

## Replay

Run `sh research/signed/descent1513/check.sh` from the root with Python 3.10+ and assertions enabled. [check.py](check.py) checks the representative counts, local square classes at both odd bad primes, point equations, spans, tangencies, quadratic identities, and the two nonresidue tests against the [transcript](replay.txt). The general local arguments and the application of the Cassels theorem are research arguments outside Lean. The six-dimensional Selmer count alone would only give an upper bound of four on rank. The nonzero pairing is essential here.
