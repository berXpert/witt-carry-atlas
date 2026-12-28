# Cycle 21 · Task 2 · The local product at a replacement prime

Vela · `codex/vela-14-local21` · base `5f12b497c4a7db5c148da70af56e881791fc84f1`

**C14.159.** For the two residual polynomials of [C14.154](../rank20/README.md#the-local-calculation), the normalized simultaneous local product satisfies
$$
64.591<\mathfrak S(p,r)<64.616
$$
for every qualifying replacement. It depends on the prime alone. At level $v_3(p-1)=k+1$ it approaches a fixed positive constant uniformly with relative error $O(3^{-k})$. This is a local calculation. The bounds do not prove simultaneous prime values.

## Exact comparison

Keep the 22 fixed A marks of product $C$ and the single B mark 23. Let $s=s_0+dj$ with $d=138Cp$ and the prescribed root $r$ at $p$. The polynomials are $f=A(s)/(Cp)$ and $g=B(s)/23$. For any prime $\ell$ let $\nu_\ell$ count the residues of $j$ on which $fg$ vanishes. Put
$$
\mathfrak S(p,r)=\prod_\ell\frac{1-\nu_\ell/\ell}{(1-1/\ell)^2}
$$
in increasing prime order. Write $r_\ell$ for the number of A roots. For $\ell>3$ the same number of B roots occurs by reciprocal substitution. They are simple and the two sets disjoint by the [discriminants and resultant](../rank20/README.md#the-local-calculation).

* At 2 and 3 both quotients are units, so $\nu_\ell=0$.
* At each mark including $p$ the divided polynomial reduces to a linear polynomial with nonzero slope because the step contains the prime exactly once. The other is a unit. Thus $\nu_\ell=1$, even though the forbidden residue can depend on $r$.
* Elsewhere the argument runs bijectively over the field, so $\nu_\ell=2r_\ell$.

Let $S_0$ be the [C14.151 baseline](../comparison19/README.md#absolute-scale) with only 11 and 23 marked and denominator **one**. With $R_\ell=(\ell-1)/(\ell-2r_\ell)$ put
$$
S_* = S_0\prod_{\ell\mid C,\ \ell\ne11}R_\ell,\qquad
\mathfrak S(p,r)=S_*R_p .
$$
All changes are finite and the ratio is exact at every truncation containing the changed primes. In particular the old denominator corrections $12/13$ and $102/103$ do not enter $S_*$. Restricting $j$ to any one class modulo a power of three for the small-mark refinement of C14.154 preserves the product. It changes how many indices are tested.

## Fixed and varying levels

On a prime with an A root, the [linear action](../rank19/README.md#nine-simultaneous-conditions) is either a reflection or the identity. Consequently
$$
R_p-1=
\begin{cases}
3/(p-4),&p\equiv-1\pmod3,\\
15/(p-16),&p\equiv1\pmod3.
\end{cases}
$$
The [C14.150 exhaustive check through one million](../rank19/replay.txt) has first qualifying prime 228049, of identity type. Using monotonicity in each case gives the sharp global comparison
$$
1<\mathfrak S(p,r)/S_*\le1+5/76011.
$$
The upper endpoint occurs at $(228049,83127)$. For every fixed $k\ge0$ the positive prime density in C14.150 gives arbitrarily large qualifying $p$ of valuation $v_3(p-1)=k+1$, so one is the infimum even at that level. In particular the mean ratio over these primes through $X$ tends to one for fixed $k$.

For such $p$ the action is the identity, hence $p\equiv1\bmod4$. Indeed Frobenius conjugates $J$ to $-J$ for $p\equiv3\bmod4$, impossible for the identity on $E[3]$. Thus at every available level
$$
0<\mathfrak S(p,r)/S_*-1
\le \frac{15}{\max(228049,1+4\cdot3^{k+1})-16}.
$$
This bound does not exchange the prime and level limits. It applies even to a single selected replacement at each level. If levels are indexed using $v_3(p^2-1)=k+1$, the reflection branch additionally satisfies $p\ge2\cdot3^{k+1}-1$ by oddness, giving the same order. No uniform estimate on the least qualifying prime is used.

## Certified scale and the C14.155 comparison

The [GP check](check.gp) independently encloses the absolute scale of C14.151. For the reciprocal B field $K$ with defining polynomial $T=x^8-54x^4+648x^2-243$, let $\kappa$ be its zeta residue and $f_v$ its residue degrees. With $\nu_\ell^0$ the counts for $S_0$, use
$$
S_0=\kappa^{-2}\prod_\ell\left[(1-\nu_\ell^0/\ell)
\prod_{v\mid\ell}(1-\ell^{-f_v})^{-2}\right].
$$
As in [the baseline derivation](../comparison19/README.md#absolute-scale), the multiplier at each prime is the squared local zeta quotient, whose product is $\kappa^2$. The degree-one count is $r_\ell$ outside 2 and 3. The linear log terms cancel at ordinary primes. Above $10^6$ the absolute log of a bracket is at most $150/\ell^2$ by the logarithm series, using at most eight degree-one places and four of higher degree. This bounds the log tail by $0.00015$.

The following checks convert the numerical scale into rational bounds.

1. PARI `bnfcertify` verifies the field data used in the [analytic class number formula](https://www.mit.edu/`anser/files/18_785.pdf#page=93). The field has signature $(2,3)$, class number one, two roots of unity and discriminant $-143327232$. Thus $\kappa=2^2(2\pi)^3\operatorname{Reg}(K)/(2\sqrt{143327232})$.
2. For each proposed complex center $c$ the script checks that the linear term of $T(c+x)$ dominates the constant and all higher terms on $|x|=10^{-22}$. It uses $|\Re z|+|\Im z|$ as an upper bound for $|z|$ and half of it as a lower bound. Rouché's theorem and disjointness give one root per disk. Real centers give real roots by conjugation. For each fundamental unit polynomial $u$, the higher terms bound $|u(c+x)-u(c)|$ by $e$, hence the squared modulus error by $e(2|u(c)|+e)$.
3. Proposed logs of squared moduli are checked within $10^{-12}$ by rational Taylor bounds for the exponential at both endpoints. For arguments of absolute value below ten the degree-90 remainder is at most $e^{10}10^{91}/91!<10^{-30}$. Halve the real-place logs and omit one complex place. All entries have magnitude below ten, so the determinant error is at most $24\cdot4\cdot10^3\cdot10^{-12}<10^{-7}$. Machin's formula with 21 alternating terms at $1/5$ and $1/239$ bounds the error in $\pi$ by $10^{-25}$.
4. Each rational prime factor through one million is multiplied using lower and upper integers rounded outward in units of $10^{-26}$. The truncated baseline lies in $(38.583745,38.583747)$. For tail bound $a=0.00015$ use multipliers $1-a$ and $1/(1-a)$. All assertions use rational comparisons. Displayed floating-point values are for inspection.

This gives $38.57795<S_0<38.58954$. The exact product of the 21 extra fixed factors is approximately $1.67431096735$, so $64.59149<S_*<64.61089$. Combining with the replacement bound gives the claimed uniform interval.

The [46 fresh pairs in C14.155](../comparison20/PREDICTION.md) use $S_0(1-1/n)R_bR_c$ for $n=13,103$. The two baselines before multiplying by $R_bR_c$ lie in $(35.610,35.622)$ and $(38.203,38.215)$. The script finds the exact range of $R_bR_c$ from $50424/48133$ to $12064/10989$, putting all those products in $(37.305,41.954)$. The larger scale in C14.154 comes mainly from its many fixed marks. These constants normalize a trial in its own progression. Counting by a common bound on $s$ also introduces the reciprocal step.

## Predicted counts and verified hits

For $1\le j\le J$ consider only the deterministic weight
$$
\mathcal M=\mathfrak S(p,r)\sum_{j=1}^J\frac1{\log f(j)\log g(j)}.
$$
Uniformly in the replacement, writing $L=\log d$ and $H=\log J$ gives
$$
\mathcal M=\frac{\mathfrak S(p,r)J}{(7L+8H)(8L+8H)}
\left(1+O((L+H)^{-1})\right).
$$
Indeed the two logs are $7L+8\log j+O(1)$ and $8L+8\log j+O(1)$ since $0\le s_0<d$ and $Cp=d/138$. For $j\ge\sqrt J$ the relative error of the reciprocal product is $O((1+\log(J/j))/(L+H))$, whose average is $O(1/(L+H))$. The smaller indices cost $O(J^{-1/2}(1+H/L)^2)$ relatively. This is $O(1/(L+H))$ when $H\ge L$. For $H<L$ use the same pointwise expansion bound on the whole range since both logs are already comparable to $L+H$.

At $J=400000$ GP gives the following approximate main terms using the baseline interval. For speed the logarithms use the leading monomials. The starting residues exceed $10^{50}$ and the lower terms affect either log by less than $10^{-98}$.

| Replacement | Local ratio minus one | Approximate main term | Certified hit index |
|---|---:|---:|---:|
| 228049 | $5/76011$ | 10.32–10.33 | [17592](../rank18/README.md#exact-support) |
| $1+1251200\cdot3^{61}$ | $1/10607963446790102767417038964218239$ | 5.87–5.89 | [164771](../rank19/README.md#exact-support-and-replay) |

The script rechecks the two archived pairs of prime certificates. The table makes no assertion about how many other hits occur. The [Bateman–Horn prediction](../comparison16/README.md#what-a-common-height-bound-changes) for fixed polynomials does not give a uniform error as $p$ grows. Even a positive lower bound for the local product allows the forecast at fixed $J$ to tend to zero. Proving hits for unbounded levels remains open.

## Replay

From the repository root run

```sh
gp -fq -s 512M research/chapter14/comparison21/check.gp
sh research/chapter14/rank19/check.sh gp
```

The first command checks all 58 A roots at the eight [C14.154 replacements](../rank20/replay.txt), including roots not needed for rank. It compares 9,744 local counts through 1000 and checks linearity after division at all 24 marks for each root. The second replays the exhaustive cutoff used for the sharp maximum and the high-mark rank computation.
