# Three points on the ternary line

[Research map](../RESEARCH.md) · [Computation](three_points.py) · [Output](three-points-results.txt)

**Reflection is formalized; the remaining multiplicity claims are research results.** We usually measure a word at the origin. The same polynomial at the other two points of $\mathbb F_3$ reveals a reflection, a ramified point and a family with uniform multiplicity. Odd-prime reflection (G1) is [proved in Lean](../lean/WittCarryAtlas/Geometry/Reflection.lean) with boundary examples and the [recorded 11.1 verification](../lean/STATUS.md#milestone-111-results). The multiplicity calculations below, including G2, are not certified by that theorem.

For the normalized sum $(1,w,0,\ldots)+[t]$, let $A_w$ be the coordinate at $n=|w|+1$ and $B_w=A_{w0}-A_w$. Digits are read from low to high, with $2=-1$ in the coefficient field. Write $o_a(P)=\operatorname{ord}_s P(a+s)$ and $(d_a,e_a)=(o_a(A_w),o_a(B_w))$. The Atlas pair is $(d_0,e_0)$.

## A family with the same first order at all three points

Take $w_k=1^{2k}2$ (concatenation), $q=3^k$ and $k\ge0$. Then

$$
d_0=d_{-1}=d_1=2q,\qquad e_1=6q.
$$

Thus $(t^3-t)^{2q}$ divides $A_{w_k}$, and the quotient is nonzero at all three rational points. Other roots over extension fields are allowed. For $k\ge1$ the signs also match, giving the stronger congruence

$$
A_{w_k}\equiv -(t^3-t)^{2q}\pmod{(t^3-t)^{2q+1}}.
$$

| Word | At zero and minus one | At one | At zero in the quotient coordinate |
|---|---|---|---|
| 2 | (2, 4) | (2, 6) | (1, 3) |
| 112 | (6, 15) | (6, 18) | (3, 9) |
| 11112 | (18, 36) | (18, 54) | (9, 27) |
| 1111112 | (54, 108) | (54, 162) | (27, 81) |
| 111111112 | (162, 411) | (162, 486) | (81, 243) |

The table includes computed second orders at the origin. The proof below detects exactly when they exceed $4q$.

![Three points on the line, the two images under the reflection quotient and the two sibling braids](geometry.svg)

## Why there are two different measurements

For **any odd prime**, the positive coordinates of the normalized sum are invariant under $t\mapsto-1-t$. Indeed, the Witt vector

$$
[1]+[t]-[1+t]=[1]+[t]+[-1-t]
$$

is invariant since Teichmüller representatives respect negation for odd primes. Add to it the fixed input tail with coordinate zero cleared. The result still has zeroth coordinate zero. Adding back $[1+t]$ inserts just the zeroth coordinate by the Teichmüller–Verschiebung decomposition. This proves the claim and also gives invariance of the difference row by functoriality.

In characteristic three the involution exchanges $0,-1$ and fixes $1$. Every invariant polynomial satisfies $P(1+s)=P(1-s)$, so it has a unique expression

$$
P(t)=\bar P(z),\qquad z=(t-1)^2.
$$

Since $z-1=t(t+1)$, we have $o_0(P)=o_{-1}(P)=o_1(\bar P)$, whereas $o_1(P)=2o_0(\bar P)$. Thus every finite order at $t=1$ is even. By [04f](../lean/WittCarryAtlas/Witt/Nonvanishing.lean), $\deg\bar A_w=(3^n-1)/2$.

The family above therefore realizes **every power of three** as a first order at $z=0$ on this quotient, with second order three times as large. The original missing-power question measures $t=0$, which lies over $z=1$. It remains open.

### Values before multiplicities

At $t=0$ and $-1$ the readouts both vanish. At $t=1$, use balanced ternary digits $0,1,-1$ in $W(\mathbb F_3)\simeq\mathbb Z_3$. The sum $1+1=-1+3$ passes a carry. A subsequent $1$ passes it again, and either $0$ or $-1$ stops it. Hence $A_w(1)$ is one precisely for a word of all ones, including the empty word, and zero otherwise. Appending zero kills the carry, so $B_w(1)=-A_w(1)$. In particular $t^3-t$ divides both polynomials exactly when the word contains a digit other than one.

## Proof at the origin

The [signed run law](../lean/WittCarryAtlas/Ternary/RunLaw.lean) for a single odd run gives weight $2q$ and leading coefficient minus the first digit. This is $+1$ for $k=0$ and $-1$ otherwise.

For $k\ge1$, the even run $w_k1$ has weight $4q$ and coefficient $1-(k+1)=-k$ there, including the possibility of zero. This uses the sum of the digits in even positions, counted from one. Since $B_{w_k}=A_{w_k1}+A_{w_k}^2$, we obtain

$$
e_0\ge4q,\qquad [t^{4q}]B_{w_k}=1-k,\qquad
e_0>4q\iff k\equiv1\pmod3.
$$

For $k=0$ the even run 21 instead contributes $-1-1$, giving $[t^4]B_2=-1$. Reflection preserves both orders at $-1$ and multiplies each leading coefficient by $(-1)$ to the power of its order. In particular the first sign is unchanged.

## Proof at the fixed point

### Center an all-ones input

Set $f_i(s)=A_{1^{i-1}}(1+s)-1$ for $i\ge1$. These have zero constant term. For the infinite all-ones input the output coordinates are $-1+s$ in position zero and $-1+f_i(s)$ in positive positions. Indeed, the terminal input digit adds one to the readout at that position. Only finitely many coordinates are needed at any step.

Define

$$
F_j(b,X)=\frac{(b+X)^{3^j}-b^{3^j}}{3^j},\qquad D_j=F_{j+1}-F_j.
$$

Choose integer lifts $\tilde f_i$ with coefficient representatives $0,\pm1$. Throughout this step $\equiv$ means coefficientwise difference in the additive subgroup $3\mathbb Z_{(3)}$ of the rationals. We only add and subtract these comparisons or substitute integral polynomials. We do not multiply them by arbitrary rational factors.

Subtract the ghost at $s=0$ from the ghost at $s$ and divide by $3^j$. All constant input digits drop out. The [05.1 lift estimate](../lean/STATUS.md#milestone-051-results) permits the output representatives above because changing a lift by a multiple of three changes a $3^h$-th power by a multiple of $3^{h+1}$. This gives

$$
F_j(1,s)-F_j(-1,s)\equiv\sum_{i=1}^{j} F_{j-i}(-1,\tilde f_i).
$$

Subtract consecutive equations at $n$ and $n-1$ to get

$$
\tilde f_n\equiv D_{n-1}(1,s)-D_{n-1}(-1,s)
-\sum_{i=1}^{n-1}D_{n-i-1}(-1,\tilde f_i).
$$

### Determine the first possible degree

Write $H(2k+1)=2\cdot3^k$ and $H(2k+2)=4\cdot3^k$. The [05.2 scalar estimates](../exploration/scalar-bounds.md) give zero below $H(j)$ in $D_{j-1}(b,X)$ and coefficient $b$ there for odd $j$, $-b$ for even $j$. This includes $D_0=bX^2+X^3/3$ for the two unit signs.

Inductively $f_n$ vanishes below $H(n)$ and

$$
[s^{H(n)}]f_n=
\begin{cases}
-1 & n=2k+1,\\
k+2\pmod3 & n=2k+2.
\end{cases}
$$

Indeed the direct difference contributes $-1$ in odd positions and $+1$ in even ones. Each substitution costs at least $H(i)H(n-i)\ge H(n)$, with equality exactly for two odd summands by the two formulas for $H$. The chosen lifts have no lower terms, so no unexamined higher scalar power can contribute. For odd $n$ there are no ties. For even $n=2k+2$ there are $k+1$ odd choices of $i$. Each contributes $+1$ after the subtraction, since the scalar sign is $-1$ and the incoming coefficient $-1$ is raised to an even power. The even boundary can vanish.

### Change the last digit

Put $n=2k+1$, $N=2q$, $w=1^{n-1}$, and $a=f_n$, $b=f_{n+1}$, $c=f_{n+2}$. We have

$$
a=-s^N+O(s^{N+1}),\qquad b=O(s^{2N}),\qquad c=-s^{3N}+O(s^{3N+1}).
$$

All polynomials below are evaluated at $1+s$. By the [sibling identities](../lean/WittCarryAtlas/Ternary/Siblings.lean),

$$
A_{w2}=1+b-(1+a)^2=a-a^2+b.
$$

For the second response use $B_w=1+b+(1+a)^2$, $B_{w1}=1+c+(1+b)^2$ and $B_{w1}-B_{w2}=A_w^8-A_w^4-A_w^2B_w^2$. Expanding over $\mathbb F_3$ gives

$$
B_{w2}=c-a^8+a^7+a^5-a^4b-a^4-a^3b+a^2b^2-a^2b-ab^2-b^2
=c+O(s^{4N}).
$$

This proves the two fixed-point orders and both leading signs. For $k\ge1$ the first sign now agrees at all three points. Since $t^3-t$ has linear coefficient $-1$ at each point and $N$ is even, the three local congruences combine by coprimality to give the claimed global congruence.

## A second cancellation, offset by one step

At $t=1$ the first terms of $B$ and $A^3$ coincide. In fact, for $w_k$ we have

$$
B(1+s)-A(1+s)^3=-(k+1)s^{8q}+O(s^{8q+1}).
$$

**Proof.** First sharpen the odd-index calculation for $f_{2k+1}$. Every proper split into two positive indices costs exactly $8q/3$ when $k\ge1$, because one index is odd and the other even. The direct scalar difference contributes only $-s^{2q}$ up to and including this cutoff by the second-exponent estimates of 05.2. For $k=0$ the direct difference of the two $D_0$ terms equals $-s^2$ exactly and there are no splits.

Compare $c=f_{n+2}$ with $a^3=f_n^3$ through degree $8q=4N$. The direct terms agree. For each old split $i+(n-i)$, compare with $i+(n+2-i)$. The boundary degree triples, the scalar sign is unchanged by the index shift of two, and the entering coefficient is raised to three times its old exponent. The contributions agree because cubing fixes the residue field. This compares the resulting coefficients in the field, without cubing rational congruences.

Two new splits remain. The term $-D_1(-1,\tilde f_n)$ contributes $-1$ and $-D_0(-1,\tilde f_{n+1})$ contributes $u^2$, where $u=k+2$ in the field. Hence

$$
c-a^3=(-1+u^2)s^{4N}+O(s^{4N+1}).
$$

In $B_{w2}-c$ only $-a^4-a^2b-b^2$ can contribute at $4N$, giving $-1-u-u^2$. Also $A_{w2}^3=a^3+O(s^{6N})$. Adding gives $-2-u=-(k+1)$ as claimed.

Thus the origin loses the $4q$ term of $B$ when $k\equiv1$, while the fixed point loses the $8q$ term of $B-A^3$ when $k\equiv2$ modulo three. These tests concern different polynomials.

**Initial evidence for the deeper pattern.** For $k=3j+2$ the first three examples suggest

$$
o_1(B-A^3)=9q+3^{j+2},\qquad \operatorname{lc}_{1}(B-A^3)=+1.
$$

| $k$ | $9q$ | First surviving degree | Excess |
|---|---|---|---|
| 2 | 81 | 90 | 9 |
| 5 | 2,187 | 2,214 | 27 |
| 8 | 59,049 | 59,130 | 81 |

The boundary argument proves only strict rise above $8q$ in this class. The subsequent [two-rate research proof](../research/frobenius/two-rates.md) derives the proposed formula using two finite seeds and a signed polynomial comparison. The [independent proof and direct check](../research/frobenius/astra-review.md) confirmed the fourth value $1,594,566$ at $k=11$ with excess $243$.

## Where the two videos lead

### A cancellation counts turns

For two graphs through the origin, local intersection multiplicity is

$$
\dim_{\mathbb F_3}\mathbb F_3[[t,y]]/(y-f(t),y-g(t))
=\dim_{\mathbb F_3}\mathbb F_3[[t]]/(f-g)=o_0(f-g)
$$

when $f\ne g$. The first equality eliminates $y$. Thus $d(wb)$ for a unit $b$ measures contact of $B_w$ with $bA_w^2$.

At the parent 1 we have $A_1=-t^2+t^3+O(t^4)$ and $B_1=t^4+O(t^6)$. Consequently $A_1^2=t^4+t^5+O(t^6)$. The contacts are five for 11 and four for 12. This is the [04a example](../lean/WittCarryAtlas/Examples/SmallWords.lean).

There is a precise topological illustration. First form each graph polynomial over the finite field, **then** lift each of its coefficients separately to $0,\pm1$ in $\mathbb C$. This preserves the first unequal coefficient. Such a lift is only a choice of representatives, with no ring homomorphism implied. On a sufficiently small positively oriented complex circle the relative displacement is $t^m$ times a nonvanishing holomorphic unit on the disk. Its winding number is $m$. The two graphs trace a pure two-strand braid whose standard closure has linking number $m$. Each component alone is unknotted. Thus the extra degree in 11 becomes one extra full turn. This construction concerns links of graph germs. It gives no reciprocity statement about rational primes or spectral interpretation of zeta zeros.

### A surface for Frobenius comparisons

For difference coordinates $r_j$ in $\mathbb F_3[t]$, put independent variables $X,Y$ on a plane. Restrict the polynomial $r_{j+2}(X)-r_j(Y)$ to the Frobenius graph $Y=X^3$. The result is exactly $r_{j+2}(X)-r_j(X)^3$. The order studied in [05.1](../lean/WittCarryAtlas/Witt/RowNonvanishing.lean) is its local intersection multiplicity with that graph. The nonvanishing result rules out the graph being a component.

The quotient is compatible with Frobenius because $(t^3-1)^2=((t-1)^2)^3$. The [subsequent review](../research/frobenius/astra-review.md) confirms that the excess above $9q$ in this one-step family triples as k increases by three. This is a written proof. Compare the one-step expression $B-A^3$ with the actual two-step discrepancy $C-A^3$ where $C=r_2$. These are distinct expressions. A surface and a Frobenius graph alone do not supply the bundle and modification data of a shtuka.

## Reproduction

From this directory with Python 3, a C++17 compiler and GMP installed, run

~~~sh
g++ -O3 -std=c++17 three_points.cpp -lgmp -o /tmp/wca-points
python3 three_points.py --driver /tmp/wca-points
~~~

The [driver](three_points.cpp) reuses the Atlas evaluator at zero and separately computes centered integer ghosts at $1+s$. For every word through length five, the script computes both complete polynomials, translates them and checks all three centers. For $0\le k\le8$ it uses direct local expansions through $\min(10q,65535)$ for the family and checks the two auxiliary all-ones boundaries. Translation of a low-degree truncation generally loses information, so only complete polynomials are translated. At larger lengths the minus-one result follows from reflection. The finite checks supplement the argument.

## Background

- [Morishita, Knots and Primes](https://link.springer.com/book/10.1007/978-1-4471-2158-9) gives the arithmetic topology analogy that motivated the question.
- [Stacks Project, intersection multiplicities](https://stacks.math.columbia.edu/tag/0B01) and [Wall, Topology of the singularity link](https://www.cambridge.org/core/books/abs/singular-points-of-plane-curves/topology-of-the-singularity-link/4FDBD350DD3A477609921A6F40AD25C0) give geometric background.
- [Scholze and Weinstein, Berkeley Lectures on p-adic Geometry](https://www.math.uni-bonn.de/people/scholze/Berkeley.pdf) discuss shtukas. No absolute-shtuka proposal is assumed here.
