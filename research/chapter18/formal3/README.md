# 18.8 · A second collision at scale 3k

[Lean source](../../../lean/WittCarryAtlas/Binomial/Next18.lean) · [Axiom audit](Audit.lean) · [First collision](../formal2/README.md) · [Roadmap](../ROADMAP.md)

Base `5ef98c0548981333c578c7229970f935e49e6fc0`. Lean 4.30.0.
The theorems are conditional on polynomial coefficients. The transfer
from digits to those coefficients remains separate.

## What must cancel?

Use the [double-zero entrance](../entrance/README.md) with $s=3k$,
$k>0$, and the notation of [18.4](../formal2/README.md).
Work over $\mathbb F_3[t]$. The output units $U,V$ give
$J=\operatorname{ord}(V^7-U^8)$ for matching sign. Assume
$x(0)=y(0)=1$, $\delta\ne0$ and the following congruences through
degree $4k$ inclusive.

$$
x\equiv z^3+\delta t^{3k}y,\qquad
U\equiv x^2y^3,\qquad V\equiv x^6\pmod{t^{4k+1}}.
$$

Set $F=x^9-zy^8$. Multiplication by $x$ converts $x^{26}-y^{24}$
to $x^{27}-xy^{24}$. This gives the first reduction

$$
V^7-U^8\equiv x^{15}E,\qquad E=F^3-\delta t^{3k}y^{25}.
$$

For every $h\le4k$, $J>h$ exactly when the two terms of $E$ agree
at every index $0\le i\le h$. Read $F_{i/3}$ when $3\mid i$ and
zero otherwise, comparing with $\delta(y^{25})_{i-3k}$ where a
negative index gives zero. Hence **if $J\ge4k$**, the remaining test for
$J>4k$ is

$$
\delta(y^{25})_k=
\begin{cases}
0 & 3\nmid k,\\
F_{4k/3} & 3\mid k .
\end{cases}
$$

A failed match under this lower bound gives $J=4k$. Testing the
last coefficient alone can miss earlier failures.

## When z has a cube representative

Assume $J>3k$ and $z\equiv p^3\bmod t^{k+1}$. The first condition
forces $F\equiv\delta t^k\bmod t^{k+1}$. Use
$x^9 y^{25}=F y^{25}+z y^{33}$ and $\delta^2=1$. For

$$
G=x^3F-\delta t^k p y^{11}
$$

the next reduction gives $V^7-U^8\equiv x^6(G^3-t^{4k})$ through
$4k$. Thus

$$
J>4k\quad\Longleftrightarrow\quad
3\mid k,\quad \operatorname{ord}G=4k/3,\quad [t^{4k/3}]G=1.
$$

In particular $3\nmid k$ forces $189J\le4d$ for finite $J$ and
$d=189k$. For $k=6$ the test asks for the first term $t^8$ of $G$.
Divisibility of $k$ alone does not guarantee a second collision.

## Scale eighteen

An independent implication uses only output windows. Put
$A=t^{1134}U$, $B=c\,t^{1296}V$ for $c\ne0$. Suppose
$U\equiv1-t^{26}$ and $V\equiv1$ modulo $t^{27}$. These require
raw degrees through 1160 and 1322 inclusive. The normalized comparison
starts at $-t^{26}$. The matching residual $B^7-cA^8$ therefore
starts at $-c\,t^{9098}$, giving $J=26$ and $189J>4d$.
This shows why extending the prime-to-three bound to all scales fails
for these inputs. The reported words `12101220110011` and `12101220110022`
use $c=-1,+1$ respectively. The Lean proof assumes the displayed
factorizations and windows and does not check the word computations.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Next18
lake env lean ../research/chapter18/formal3/Audit.lean
```

The module imports `WittCarryAtlas.Binomial.Bound18` and
`WittCarryAtlas.Algebra.OrderBounds`. In
`WittCarryAtlas.Binomial.Next18`, the general reductions and tests
are `Windows.reduce`, `Windows.test`, `Windows.first` and `Windows.last`.
The cube case uses `Windows.next`, `Windows.exceeds_iff` and
`Windows.bound`. The output calculation uses `isolated` for any
positive discrepancy index and `scale_eighteen` for both signs.
The build passed. All nine checks reported exactly
`[propext, Classical.choice, Quot.sound]`.
