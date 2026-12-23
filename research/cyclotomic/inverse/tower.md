# 13.14 · Norm compatibility and the first nonzero row

These local arguments use the [balanced Robert blocks](../hilbert/README.md), the [Witt transfer](../witt/README.md) and two finite base checks. They are outside Lean. Neither the height nor the value of $u$ enters.

## A unique norm-compatible solution

Write $N=3^n$, $n\ge1$, $D_n=K_0\mathbf Q_3(\zeta_{3N}+\zeta_{3N}^{-1})$, $K_n=\mathbf Q_3(s(T_{n+1}))$, $L_n=K_n(i)$ and $\Phi=\mathbf Q_3(i)$. The respective ramification degrees of $D_n,K_n$ are $8N,8N^2$. Let $T=\gamma-1$, $\gamma=[-2]$. In each group of cube classes use additive notation. Write $w_n=[W_n]$ and $x_n=[X_n]$ for the balanced unit and the Hilbert 90 norm class in $D_n$. The [distribution calculation](../hilbert/README.md#balanced-weights-and-the-small-field), using [Rubin's Theorem 7.6](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=30) with the [specified root](../artin/README.md#the-unit), gives $\mathrm N w_{n+1}=w_n$. The [tame check](../hilbert/tame.py) gives $w_0=0$.

Restriction on cube classes along the $D$ tower is injective. A root of an element downstairs, if present upstairs, is unique since $\mu_3$ has no nontrivial element there. Thus the root is fixed. In fact the image equals the invariant classes. For a cyclic generator $g$, if $g(a)/a=b^3$, then $\mathrm N b=1$ by the same argument. Write $b=g(z)/z$ by Hilbert 90 and descend $a/z^3$.

In $D_{n+1}$, $\sigma=\gamma^N$ rotates the three blocks $V_0,V_1,V_2$. Since $V_1 V_2^2 X_n$ is a cube there by the [cyclic calculation](../descent/README.md),
$$
 \operatorname{res} x_n=[V_2/V_1]
   =(\sigma^2-\sigma)(1+\gamma+\cdots+\gamma^{N-1})w_{n+1}
   =T^{2N-1}w_{n+1}.
$$
Indeed in characteristic three $\sigma=1+T^N$, and the extra term $T^{3N-1}w_{n+1}$ is the restriction of $w_0=0$. Multiplication by $T$ now gives $T x_n=w_n$, also proved directly by [telescoping](../hilbert/README.md#a-cyclic-difference-identity-at-every-level).

**Compatibility.** Restrict both sides of $\mathrm N_{D_{n+1}/D_n}x_{n+1}=x_n$ to $D_{n+2}$. On the left the norm contributes $1+\gamma^N+\gamma^{2N}=T^{2N}$ acting on $T^{6N-1}w_{n+2}$. On the right replace $w_{n+1}$ by $T^{6N}w_{n+2}$. Both give $T^{8N-1}w_{n+2}$.

**Uniqueness.** The difference of two compatible solutions to $T x_n=w_n$ is $\gamma$-invariant at every level. At $n+1$ it therefore comes from $D_n$, so its degree-three norm is zero modulo cubes. This kills the difference at $n$. In particular one may solve $T z=w_{n+1}$ arbitrarily at the next level and norm down to obtain $x_n$.

This does not identify the height. A change in the top Miller row preserves the single-level equation. To invoke uniqueness for proposed classes one needs them to exist and to satisfy the norm relation throughout the tower. Forming them by dividing the proposed expression by $N$ already needs the preceding power match.

## First depth theorem

With the [base measurement](../hilbert/norm1.json) at $n=1$, the first nonzero Witt row of the principal norm class in $K_n$ is exactly
$$
 \boxed{m_n=3N^2+7N+1.}
$$
Here and below depth means the largest $m$ for which the class has a representative $1+O(\pi^m)$ in the field under discussion, measured in that field's uniformizer. The class has a principal representative since $\alpha=[-1]$ inverts it and thus its valuation vanishes modulo three. Residue units are cubes. A first nonzero term at a depth prime to three below $3e/2$, for ramification degree $e$, cannot be removed by cubing. At smaller divisible depths one can always remove the leading term because the residue field is perfect. These facts follow from the leading-depth formula for cubes and hold also after an unramified quadratic extension.

### Two ramification calculations

1. In $D_{n+1}/D_n$ the generator $\sigma$ has lower break $12N-4$. For a uniformizer $\pi$ put $b=v(\sigma\pi-\pi)-1$. For any element of positive valuation $r$ prime to 3 its displacement has valuation $r+b$, by expanding in $\pi$ with fixed residue lifts. For general positive $r$ this is a lower bound. Apply this to $z=\zeta+\zeta^{-1}-2$, $\zeta$ primitive of order $9N$. In the compositum with $\Phi$ the root of unity is available by the Weil pairing and the norm-one description of $D_{n+1}$. Indeed $\Phi D_{n+1}$ is fixed in $L_{n+1}$ by the principal norm-one scalars. The extension by $\Phi$ is unramified. Here $v(\zeta-1)=4$, $v(z)=8$ and $\sigma\zeta/\zeta$ has order 3 since $v_3(4^N-1)=n+1$. Thus
$$
 v(\sigma z-z)=v(\sigma\zeta-\zeta)+v(1-1/(\sigma\zeta\cdot\zeta))
             =12N+4 .
$$
This gives the asserted break.

2. At fixed $n$ take the cyclic tower $F_0=\Phi D_n\subset F_1\subset\cdots\subset F_n=L_n$ with successive degrees 3. The Galois group over $F_0$ is the principal norm-one group. It is cyclic of order $N$, generated for example by $(1+3i)/(1-3i)$, by the binomial expansion of successive cubes. The lower break of $F_k/F_{k-1}$ is
$$
 b_k=9^k-1 .
$$
Indeed every lift $g$ of a generator inside $\mathrm{Gal}(L_n/F_{k-1})$ is a scalar differing from 1 by exactly a multiple of $3^k$ times a unit. For $t=s(T_{n+1})$, $v_{L_n}(gt-t)=9^k$ by the formal addition law and triplication. More explicitly $s((g-1)T_{n+1})$ has this valuation by the torsion degrees, and addition multiplies the displacement by a unit.

To see that the same displacement holds downstairs, take $J=\mathrm{Gal}(L_n/F_k)$, $f(Z)=\prod_{h\in J}(Z-ht)$. Its constant coefficient is a uniformizer of $F_k$ up to sign. Evaluating $f-gf$ at $gt$ gives valuation $|J|9^k$ by the product. The constant term of the difference attains the minimum alone, since the difference of any integral coefficient with its translate has at least the uniformizer displacement, and positive powers of $gt$ increase valuation. Dividing by $|J|$ proves the claim.

### Transport along the degree-three steps

For one vertical step $F_k/F_{k-1}$ write $b=b_k$, $e'=8N3^k$ and take a uniformizer $t$ upstairs with minimal polynomial
$$
 Z^3+a Z^2+c Z-z .
$$
Then $z$ is a uniformizer downstairs and $v(t^3-z)=2b+3$. Indeed the derivative at $t$ is the product of two differences of depth $b+1$. Its three summands have distinct valuations modulo three. As $2b+2<e'$ and $2b+2$ is divisible by three, $c$ has valuation $2b+2$, and $2at$ has greater valuation.

For a principal class beginning at depth $m$ prime to three downstairs, substitute $z=t^3+O(t^{2b+3})$ in its expansion. Remove the cube of the series in $t$ with coefficientwise Teichmüller cube roots and the same indices. The first substitution error has depth exactly $3m+2b$ because $3\nmid m$. All mixed terms from cubing have depth at least $e'+m$. Thus if $2m+2b<e'$ the first surviving depth is $3m+2b$, prime to three and below $3e'/2$. For a representative starting at or above any $m$, the same argument gives the lower bound $\min(3m+2b,e'+m)$.

At $n=1$ the observed first depth 49 in $K_1$ persists in $L_1$. The class in $D_1$ must begin at 11. Indeed depths below 12 can be taken prime to three and map to $3m+16$, while all depths at least 12 map to at least 52.

Now use norm compatibility in the $D$ tower. The break $12N-4$ is at least 32. For a representative $1+a$ of depth $r\le11$, its three conjugates differ by terms of depth at least $r+32>3r$. Its norm has the same leading term as $(1+a)^3$ at depth $3r$ upstairs, hence depth $r$ downstairs. If $r$ is prime to three this depth survives modulo cubes. Depths at least 12 yield norm depth at least 12 by the same bound applied at 12. Consequently depth 11 in $D_n$ forces depth 11 in $D_{n+1}$.

Finally start each vertical tower at depth 11 and iterate $m\mapsto 3m+2(9^k-1)$. After step $k$ the result is $3\cdot9^k+7\cdot3^k+1$. The required inequality holds since $2(3\cdot9^{k-1}+7\cdot3^{k-1}+1)+2(9^k-1)<8\cdot9^k\le e'$. Each resulting depth is prime to three. Restriction from $K_n$ to $L_n$ preserves such a first depth by the same leading-term test (and a deeper representative would remain deeper). This proves the formula.

## Only the last row feeds the last row

By the [13.13 divisor formula](../witt/README.md#which-lower-rows-feed-the-next-pivot) all potential contributors to the upper last row except the lower last row divide $4\cdot3^j-1$ with $j\le2n-1$ or properly divide $12N^2-1$. The former are below $m_n$. Every proper divisor of $12N^2-1$ is at most $(12N^2-1)/5$ since it is odd and prime to three. These also lie below $m_n$. The last row transfers with coefficient 1, proving
$$
 \ell_n(X_n)=\ell_{n+1}(V_2/V_1)\pmod3 .
$$
Here $\ell$ is applied to the principal representative of each cube class. This equality uses the depth bound for this specific norm system. It fails for arbitrary principal units.
