# 13.18 · How many roots must a direction polynomial have?

Vela · `codex/vela-sublinear` · fetched base `e1b743182bff06769c4e661ed84961404f71afc1`

Let $d$ be the [Kummer root degree](../density/README.md#density-from-the-root-degree) for $E_{34}$ at $m=3^r$. At each [detecting prime](../inert/README.md#why-an-inert-prime-detects-the-full-exponent) let $D_p$ be the least degree of a nonzero polynomial over the residue field vanishing on every primitive scalar discrepancy. We prove
$$
 D_p\le d \quad\text{always},\qquad
 D_p\ge 4d/27\quad\text{on at least two thirds of detecting primes}. \tag{1}
$$
The fraction is relative natural density at each fixed level. The proof uses the finite torsion and Kummer setup alone. We allow a nonzero unweighted symbol and do not use the signed scalar, the global height line or independence of the test direction.

Consequently a uniform sublinear bound for $D_p$ is equivalent to $d=o(m)$ along the levels under consideration. It is enough that $D_p$ have a common sublinear upper bound on a set of relative density **strictly greater** than $1/3$ at each such level. A second criterion uses just three sums, without finding a polynomial. Neither the required upper bound nor the nonvanishing criterion below is proved for unbounded levels.

## Covariance with the unweighted term retained

Use $N=3m$, $L=\mathbf Q(i,E[N])$, $S=Q-aP$ with $a\equiv e(Q)/e(P)\bmod m$, $J=L(m^{-1}S)$. Use the [odd quotient projections](../density/README.md#two-projections-at-a-single-level) $U_T,C_T$ and $\Delta_T=U_T M_{3T,P}^{b_r}$ with the pole prediction $b_r$. A detecting prime satisfies $p\equiv-1\bmod 12m$, $S\in mE(\mathbf F_p)$ and $P$ primitive modulo $m$. Let $T$ generate the negative Frobenius line of $E[N]$. Exclude bad primes and use disjoint representatives of Miller evaluations. The symbols below use reduction and the exponent $(p^2-1)/m$.

For any real scalar unit $w\bmod N$, in $L^\times/L^{\times m}$ we have
$$
 C_{wT}=C_T^w,\qquad
 \Delta_{wT}=\Delta_T^w C_T^{w\ell(w)},\qquad
 w^2\equiv4^{\ell(w)}\pmod N .
$$
Indeed, relabel $z\mapsto zw$ in the products. The inverse real coordinate gains the factor $w$ and the logarithm becomes $\ell(z)-\ell(w)$ in the new index. The Miller class is linear in the torsion argument by the Weil pairing.

By Kummer theory $d=[J(\Delta_T^{1/m}):J]$ is the order of $\Delta_T$ modulo $J^{\times m}$. Every scalar translate has the same order by Galois conjugation, since $J$ is Galois over $\mathbf Q$. Taking $w=-2$, for which $\ell(w)=1$, shows $C_T$ has order dividing $d$ too. At a detecting prime Frobenius squared fixes $J$, because it fixes $L$ and a division point of $S$ can be chosen rational after reduction. Thus both symbols lie in $\mu_d$. This gives the universal annihilator $X^d-1$. In particular the [finite saving in 13.17](../density/README.md#passing-the-finite-bound-up-the-tower) gives $D_p\le3^{\max(0,r-8)}$ for these actual products.

## Simultaneous primitivity

Assume $d>1$, the case $d=1$ giving only the root 1. Let $H$ be the joint image over $J$ of the Kummer characters of $\Delta_T$ and $M_{3T,P}$ on $m$th roots. Its projections onto $\mu_d$ and $\mu_m$ are surjective. The first is by definition. For the second use the [joint translations of $P,Q$](../onesided/README.md#a-pole-prime-with-a-primitive-residue-test-at-every-level) over $L$. Fixing a division point of $S$ leaves every translation of a division point of $P$ available. Pairing with $3T$ gives all $\mu_m$.

Fix an allowable Frobenius $F$ on $L$ and a lift $g$ satisfying the condition on $S$. Its square fixes $J$. Both classes invert modulo powers under $F$, since $FT=-T$, conjugation preserves the projection weights, and the Miller class is linear. Also $F$ inverts $\mu_m$. For the joint character $\chi$ this gives $\chi(g\tau g^{-1})=\chi(\tau)$ whenever $\tau$ fixes $J$. Hence
$$
 \chi((\tau g)^2)=\chi(g^2)\chi(\tau)^2.
$$
The pair of symbols is uniform on $H$ as the lifts of the chosen restriction to $J$ vary, since squaring permutes an odd-order group. Reduce each projection modulo cubes in its **own** target. The resulting subspace of $\mathbf F_3^2$ projects onto both coordinates, so is the plane or a line with both slopes nonzero. Conditional on the point symbol being primitive, the first symbol has order $d$ with probability $2/3$ or 1. The point condition is exactly primitivity of $P$ by the [Kummer displacement computation](../inert/README.md#why-an-inert-prime-detects-the-full-exponent).

Apply [Chebotarev](https://live.ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec28.pdf#page=8) in the finite normal closure, averaging over primitive $T$ on the negative line to make the counts conjugacy invariant. In particular at least $2/3$ of detecting primes have some direction realizing order $d$. All such directions for a given prime come from scalar units, so a single polynomial must include that direction and its whole scalar orbit.

## Exact degree at a prime realizing the order

Write $d=3^j>1$ and take the primitive discrepancy symbol as $\zeta$. Write the unweighted symbol as $\zeta^\beta$. This is notation for the proof, with no need to compute $\beta$. Put $q=-2$. Since $v_3(q^k-1)=1+v_3(k)$ for $k\ge1$ by the binomial expansion and cubing, the units modulo $N$ are exactly $\pm q^n$ for $0\le n<m$. The discrepancy symbols are therefore
$$
 \zeta^{\pm f(n)},\qquad f(n)=q^n(1+\beta n)\bmod d .
$$
The least degree is the number of distinct values, as the product of the corresponding linear factors works. We obtain the following exact table.

| Condition | $D_p$ |
|---|---:|
| $3\nmid\beta$ | $d$ |
| $3\mid\beta$ and $\beta\not\equiv3\bmod9$ | $2d/3$ |
| $\beta\equiv3\bmod9$, $d=9$ | $2$ |
| $\beta\equiv3\bmod9$, $d\ge27$ | $4d/27$ |

For $d=3$ take $0\le\beta<3$. The last two rows are possible for the scalar covariance law alone. We do not claim they occur on the curve. Under the [13.16 global comparison](../pole/README.md#global-direction-and-normalization), the unweighted projection vanishes and only the second row applies at nontrivial order.

**Proof.** For $k>0$,
$$
 q^{-n}\big(f(n+k)-f(n)\big)=(q^k-1)(1+\beta n)+kq^k\beta.
$$
If $\beta$ is a unit the valuation is $v_3(k)$, so even one sign covers everything. If $\beta=3b$ with $b\not\equiv1\bmod3$, dividing by $3k$ leaves $b-1$ modulo three. The valuation is $1+v_3(k)$, so the positive sign covers exactly the class $1\bmod3$ and the other sign its negative.

Now let $b=1+3t$. Then $f(n)\equiv1\bmod9$. For $3\mid k$ we have $(q^k-1)/(3k)\equiv-1\bmod9$ by expanding $(1-9)^{k/3}$. Thus
$$
 \frac{f(n+k)-f(n)}{9k}\equiv t-n\pmod3.
$$
On each of the two branches $n\not\equiv t\bmod3$, the image covers the whole class $f(n)\bmod27$ uniformly, since differences have valuation exactly $2+v_3(k)$ there. The three starting residues $(f(n)-1)/9$ modulo three for $n=0,1,2$ are $0,t-1,-t$. In each case the two nonexceptional branches have distinct residues and the exceptional branch repeats one of them. Thus for $d\ge27$ precisely two classes modulo 27 occur for each sign. The signs are disjoint modulo three. This gives the last row and proves (1).

## A nonvanishing target

In the residue field form the three sums
$$
 H_i=\sum_{\substack{0\le n<m\\n\equiv i\bmod3}}
       \left\langle\Delta_{[q^n]T}\right\rangle,\qquad i=0,1,2 .
$$
When $d\ge81$ and some direction realizes order $d$, **at least two of the sums vanish**. Indeed the valuation arguments above give uniform fibers over a whole class modulo $3$, $9$ or $27$ on at least two branches. Each such class contains full triples differing by $d/3$, whose roots sum to zero. Changing $T$ rotates the branches or replaces the values by their inverses, preserving the vanishing assertion. Inversion here is also the $p$-power field automorphism since $p\equiv-1\bmod m$.

Thus two nonzero sums on a relative density greater than $1/3$ of detecting primes imply $d\le27$ at that level. Obtaining this for unbounded $r$ would force the desired degree saving. The allowance for nonzero unweighted symbols makes the test applicable before identifying the global point line. With the [signed scalar comparison](../inert/README.md#exact-density-of-successful-tests) this would give $u=2$. The finite checks leave this nonvanishing question open.

## Removing the unweighted term with local input

A sharper conditional conclusion uses the [local matching relation](../robertnorm/README.md#what-happens-to-the-corrected-classes) without needing a global identification of the derivative line. Suppose $U_T=M_{3T,P}^{-k}$ modulo $m$th powers in the completion at 3, for some $k$. Conjugate by $[-2]$, which belongs to the local scalar group. The covariance identity gives $C_T^{-2}=1$ locally modulo $m$th powers. Since $m$ is odd, $C_T$ itself is locally trivial.

By the [first finite projection](../density/README.md#two-projections-at-a-single-level), globally $C_T$ is a Miller class of some $R\in E(\mathbf Q)/m$ up to inversion. In the local quotient at 3 the class of $P$ generates and its Miller class has exact order $m$ by [13.12](../local/README.md#from-the-artin-functional-to-a-power-test). Hence $R$ is locally zero. The kernel on $E(\mathbf Q)/m$ is generated by $S$ because $P,Q$ give a basis and $Q$ maps to $aP$. Thus $C_T$ vanishes modulo $J^{\times m}$, since $S$ is divisible there. This proves $\beta=0$ for the entire detecting family whenever the local matching input is available. It uses neither a prescribed $k$ nor an equality between that exponent and the height.

In particular the largest $D_p$ is then exactly $\varphi(d)$ for $d>1$. At a prime realizing order $d$ the complete sum over the positive sign alone vanishes already for $d\ge9$, by uniformity modulo three. If $d\le3$ each such positive orbit is constant with nonzero sum. Consequently, in this setting **nonzero positive sums at more than one third of the detecting primes force $d\le3$**. Local matching itself uses earlier comparison inputs. The weaker three-sum criterion above does not need them.

## Replay

Use Python 3.10+, `python-flint==0.9.0` and PARI/GP 2.19.1. Run from the repository root with assertions enabled.

```sh
d=research/cyclotomic/sublinear
python3 -B "$d/directions.py" "$(command -v gp)" > /tmp/witt-directions.txt
diff -u "$d/replay.txt" /tmp/witt-directions.txt
```

[directions.py](directions.py) exhausts the normalized coefficient $\beta$ modulo every $3^j$ through $2187$, checks every row of the table and checks cancellation by cubic fibers for $81\le d\le2187$. This portion is a finite model. Separately the script evaluates the actual $h$ at every Gaussian unit for $m=3,9,27$ and recomputes the two projections by reindexing the full table at all $2m$ scalar directions. The [transcript](replay.txt) gives degree 1 and all three sums $m/3$ in the residue field. Changing the prediction by 1 gives degrees $2,6,18$ and changing it by 3 gives $1,2,6$. These low-level controls test the sign, the scalar law and the degree count. The argument and computations here are outside Lean.
