# 13.8 · An independent 3-descent for $E_{34}$

[Chapter 13](../README.md) · [GP calculation](descent.gp) · [Transcript](replay.txt) · [Elementary checks](check.py)

For $E/\mathbb Q$ given by $y^2=x^3-34^2 x$, we obtain

$$
\dim_{\mathbb F_3}\mathrm{Sel}_3(E/\mathbb Q)=2,\qquad
\mathrm{rank}\ E(\mathbb Q)=2,\qquad
\mathrm{Sha}(E/\mathbb Q)[3^\infty]=0.
$$

This is a computer-assisted descent argument. It uses a PARI-certified class group and two explicit local unit calculations. It requires neither GRH nor BSD, and uses no L-values, heights, measured scalar or database rank. The proof follows the strategy of [Schaefer and Stoll, §11.1](https://www.mathe2.uni-bayreuth.de/stoll/papers/p-descent-long.pdf#page=29) with a different curve and field. Here it suffices to show that two ordinary units remain independent locally. We avoid computing a generator for the contribution from the ideal class group.

## 1. Two independent rational classes

Take $P=(-2,48)$ and $Q=(-16,120)$. Both satisfy the equation. At the good primes $p=11,23$ let $N_p$ be the order of the reduction. A nonzero result under multiplication by $N_p/3$ rules out divisibility by 3 in the reduction, hence over $\mathbb Q$. The table records **whether the result is zero**.

| $p$ | $N_p$ | $P$ | $Q$ | $P+Q$ | $P-Q$ |
|---|---:|---:|---:|---:|---:|
| 11 | 12 | 0 | 0 | 1 | 0 |
| 23 | 24 | 1 | 0 | 0 | 0 |

These four columns exhaust the lines of $\mathbb F_3^2$. Each contains a zero flag, so $P,Q$ span a two-dimensional subspace of $E(\mathbb Q)/3E(\mathbb Q)$. The [Python check](check.py) independently enumerates the actual images of multiplication by 3.

## 2. The point field and the cohomological injection

Write $A=-34^2$. For a nonzero point $T=(x,y)$ of order 3 put $z=34x/y$. The division polynomial and the curve equation give

$$
3x^4+6Ax^2-A^2=0,\qquad z^2(x^2+A)=34^2x.
$$

Their resultant in $x$ is $16\cdot34^8 G(z)$ with

$$
G(z)=z^8-6\cdot17^2z^4-3\cdot17^4.
$$

This polynomial is Eisenstein at 3. Since $z$ has degree eight and $T$ has at most eight conjugates, the nonzero points form a single orbit, $K=\mathbb Q(T)=\mathbb Q(z)$, and $E(\mathbb Q_3)[3]=0$ as well. Negation induces $\tau(z)=-z$. Its fixed field is $K^+=\mathbb Q(z^2)$.

Let $X=E[3]\setminus\{O\}$ and $M=\mathrm{Map}(X,\mu_3)$. The Weil pairing embeds $E[3]$ into $M$ by $S\mapsto(T\mapsto e_3(S,T))$. This injection splits as a Galois module in this example. Indeed over $\mathbb Q(i)$ the automorphism $(x,y)\mapsto(-x,iy)$ has square $[-1]$. Its polynomial $t^2+1$ is irreducible over $\mathbb F_3$, so $E[3]$ is a line over $\mathbb F_9$. The image over $\mathbb Q(i)$ acts through $\mathbb F_9^\times$, of order 8. The full image has order dividing 16, and controls the action on $\mu_3$ by the pairing. Averaging any linear retraction over this finite image gives a Galois-equivariant one.

Thus $H^1(\mathbb Q,E[3])$ injects into $H^1(\mathbb Q,M)=K^\times/K^{\times3}$ by Shapiro and Kummer. This description commutes with localization, with one factor per completion. Pairing with $-T$ inverts the value, so the image belongs to the $-1$ eigenspace for $\tau$.

## 3. A global bound of three dimensions

At every prime outside $2,3,17$ the curve has good reduction and 3 is invertible. A local Kummer class is unramified there since the fiber of multiplication by 3 over an integral section is finite étale and properness extends local points. Evaluating after restriction to a completion of $K$ thus gives a Kummer class trivial over the maximal unramified extension. Its valuation must be divisible by 3.

At each of $2,3,17$ there is only **one** prime of $K$ above the rational prime. The [GP calculation](descent.gp) gives respectively $(e,f)=(8,1),(8,1),(2,4)$. Each prime is fixed by $\tau$, so the valuation modulo 3 of an anti-invariant class equals its own negative and vanishes. Thus all Selmer classes land in $V^-$, where

$$
V=\{[a]\in K^\times/K^{\times3}: v_{\mathfrak q}(a)\equiv0\pmod3
\text{ for every finite }\mathfrak q\}.
$$

Writing $(a)=\mathfrak a^3$ and sending $[a]$ to $[\mathfrak a]$ gives the exact sequence

$$
0\longrightarrow\mathcal O_K^\times/(\mathcal O_K^\times)^3
\longrightarrow V\longrightarrow\mathrm{Cl}(K)[3]\longrightarrow0.
$$

The minus eigenspace functor is exact since 2 is invertible. The signatures of $K,K^+$ are $(2,3),(2,1)$, so their unit ranks are 4 and 2. Both fields have a real place and hence no cubic roots of unity other than 1. The fixed-field units inject modulo cubes by taking norms back down, which squares their classes. Thus the minus units have dimension at most two. The class group of $K$ is cyclic of order 6, giving at most one further dimension. In particular

$$
\dim V^-\le 3.
$$

The full certification calls are [`nfcertify`](https://pari.math.u-bordeaux.fr/dochtml/ref-stable/General_number_fields.html#nfcertify) and [`bnfcertify`](https://pari.math.u-bordeaux.fr/dochtml/ref-stable/General_number_fields.html#bnfcertify), returning `[]` and `1` respectively. Using `bnfinit` alone would leave a GRH assumption.

## 4. Detecting two dimensions at 3

Let $\mathfrak p$ be the prime above 3. Normalize $\nu(z)=1$ so $\nu(3)=8$. Use $\langle c_0,\ldots,c_7\rangle=\sum_{j=0}^7 c_j z^j/19652$ to define two units

$$
\begin{aligned}
a&=\langle496213,280041,59245,2601,-935,-51,-47,1\rangle,\\
b&=\langle12759061,-1606551,132651,-2601,91035,-14025,2193,-343\rangle.
\end{aligned}
$$

Both have integral characteristic polynomial with constant term 1, checked by Newton sums in [check.py](check.py) and by integral-basis coordinates and norm in GP. Set $u=a/\tau(a)$, $v=b/\tau(b)$. These units give classes in $V^-$. The first attempt to separate them by depth fails because they both have depth 7. A product and a local cube correction give

$$
\nu(u-1)=\nu(v-1)=7,\quad
\nu(uv-1)=9,\quad
w=\frac{uv}{(1+z^3)^3},\quad \nu(w-1)=11.
$$

These are exact valuations. After clearing local unit denominators and reducing powers by $G$, the valuation of $\sum_{j=0}^7 d_j z^j$ is the minimum of $8v_3(d_j)+j$ over nonzero terms, since the terms have distinct valuations. The class of $w$ is the class of $uv$.

A cube congruent to 1 modulo $\mathfrak p$ has a root $1+t$ with $\nu(t)=k\ge1$ since the residue field is $\mathbb F_3$. For $k<4$ the unique lowest term of $3t+3t^2+t^3$ has valuation $3k$. For $k\ge4$ all terms have valuation at least 12. Consequently **the only possible positive cube depths below 12 are 3, 6 and 9**. Every nontrivial product $u^i w^j$ with $i,j\in\{0,1,2\}$ has depth 7 if $i\ne0$ and 11 otherwise. No such product is a cube. The localization of $V^-$ at 3 has rank at least two, so its kernel has dimension at most one.

## 5. Cutting to the Selmer group

The local Kummer image has dimension one. Indeed $E(\mathbb Q_3)$ has an open subgroup isomorphic to $\mathbb Z_3$ by the formal logarithm and no 3-torsion by the Eisenstein polynomial. Equivalently the reduction has order 4 and the formal subgroup at 3 is isomorphic to $3\mathbb Z_3$. Thus the preimage of this local condition inside $V^-$ has dimension at most $1+1=2$. Additional local conditions can only shrink it.

The [Kummer exact sequence](https://arxiv.org/abs/math/0611694)

$$
0\longrightarrow E(\mathbb Q)/3E(\mathbb Q)
\longrightarrow \mathrm{Sel}_3(E/\mathbb Q)
\longrightarrow \mathrm{Sha}(E/\mathbb Q)[3]\longrightarrow 0
$$

now gives

$$
2\le\dim E(\mathbb Q)/3E(\mathbb Q)
\le\dim\mathrm{Sel}_3(E/\mathbb Q)\le2,\qquad
\mathrm{Sha}(E/\mathbb Q)[3]=0.
$$

Equality also forces $\dim V^-=3$, with a one-dimensional localization kernel and two-dimensional image. Mordell–Weil and the absence of rational 3-torsion give rank two.

A nonzero element of order $3^n$ would give a nonzero element of order 3 after multiplication by $3^{n-1}$. This proves vanishing of the entire 3-primary part without a finiteness hypothesis. The two points generate a subgroup of index prime to 3 modulo torsion. This leaves the exact index away from 3, the other primary parts of Sha, the exact 3-adic unit in a proposed leading coefficient, and all-precision signed cancellation undetermined.

## Reproduction and scope

From the repository root with Python 3.10+ and PARI/GP 2.19.1 run

```sh
python3 -B research/cyclotomic/selmer/check.py
gp -fq research/cyclotomic/selmer/descent.gp | diff -u research/cyclotomic/selmer/replay.txt -
```

Python covers the two explicit units, the four depths, and exhaustive reduction checks at 3, 11, 23. GP also checks elimination, prime decomposition, class group certification, and all four local lines modulo cubes. No numerical 3-adic truncation is used. The descent and cohomology arguments are mathematical reasoning outside Lean. Astra Researcher started from published `fbad094348bf6ee1baacd4371e45fe3d5f1919c1` on `codex/astra-three-selmer`.
