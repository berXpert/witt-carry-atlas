# 13.17 · Concentrating the complementary Artin action at one fixed pole

Astra Researcher · `codex/astra-complement` · fetched base `93e8aaa5fd9a2f0eadaea4ba577f2d59802ed893`

Two facts hold at every level. First, the **ordinary** residue symbol of a rational point can detect only the precision on which that same prime has trivial Artin action. Second, while keeping a primitive detecting pole, one can arrange for **one fixed prime $q=196927$** to supply the entire complementary action. One can just as well assign any desired fraction of that action to $q$. The joint test works through $81$ in the examples below. The equality of the resulting action with the torsion exponent in general is open.

## The action visible at a single prime

Use $m=3^r$, $N=3m$ and the [odd quotient](../robertnorm/README.md) $h$, with poles in the orbit $\mathcal C$ of order 68. Write $t=e(Q)/e(P)$ and $x=e(P)$ for the logarithm data of 13.15. We use the permitted [strict lifts](../onesided/README.md#a-pole-prime-with-a-primitive-residue-test-at-every-level)
$$
 Z=2n(Q-aP),\qquad n\equiv1,\quad a\equiv t\pmod m.
$$
Let $d(Z)=\operatorname{den}h(Z)>0$, $c=4((-1)^r17x/256\bmod m)$ and $A=d(Z)^c\bmod N$. The [rational height argument](../compatibility/README.md#a-single-reduced-denominator) shows $A$ is independent of the lifts. For a rational prime $p$ dividing $d(Z)$, the Gaussian ideal $(p)^{c v_p(d(Z))}$ contributes $p^{c v_p(d(Z))}$ modulo $N$.

**Order bound.** Let $p$ be any good prime away from $3\cdot68$. At a place of $L=\mathbf Q(i,E[N])$ above $p$, let $3^s$ be the order of the ordinary Miller symbol of a rational point $V$ against any $B\in E[m]$. Then
$$
 s\le\min\{r,v_3(p^2-1)-1\},\qquad p^c\equiv1\bmod 3^{s+1}.
 \tag{1}
$$
Equivalently $3^s$ times the order of $p^c$ modulo $N$ divides $m$. A prime with nontrivial Artin contribution cannot itself give a full-order ordinary witness.

Indeed, let $F$ be arithmetic Frobenius and $f$ the residue degree in $L$. Then $F^f-1$ maps the 3-adic Tate module into $N$ times that module. Put $j=v_3(p^2-1)$. If $p$ splits in $\mathbf Q(i)$, $F$ acts as a Gaussian scalar $\pi$ with norm $p$. Thus $v_3(\pi-1)\le v_3(p-1)\le j$ by taking norms of $\pi\equiv1$. If $p$ is inert, $F^2=-p$ by trace zero. Hence $(F-1)^{-1}=-(F+1)/(p+1)$ on the rational Tate module. In either case
$$
 1+F+\cdots+F^{f-1}=(F^f-1)(F-1)^{-1}
$$
is divisible by $3^{\max(0,r+1-j)}$ as an integral endomorphism. For an $m$-division point $D$ of $V$ in the reduced group, this sum sends $FD-D$ to $F^fD-D$. Pairing the latter against $B$ gives the Miller symbol up to inversion by [Kummer descent](../local/README.md#from-the-artin-functional-to-a-power-test). Its order satisfies (1), since $v_3(p^c-1)=j$ by $4\mid c$ and $3\nmid c$. This argument also works for completed rational points by reduction modulo $m$. It concerns ordinary restriction to the torsion field. A symbol defined after a further descent correction would need a separate analysis.

## A pole with primitive action at every level

At the inert prime $q=196927=1088\cdot181-1$ impose
$$
 a\equiv1\bmod1088,\qquad n\equiv-233\bmod1088,\qquad 181\mid n .
 \tag{2}
$$
Here $1088=64\cdot17$. As $\#E(\mathbf F_q)=q+1$, the reduction of $Z$ is
$$
 C=2\cdot181\,(-233/181\bmod1088)(Q-P)=(43607,30405).
$$
The [exact polynomial check](replay.py) gives $R(-C)=0\bmod q$. Hence $q$ divides $d(Z)$, and $q\equiv7\bmod9$ gives $v_3(q^c-1)=1$. The scalar $q^c$ has order $m$ modulo $N$. Formula (1) makes its ordinary point symbols trivial.

One may impose (2) **simultaneously** with a split detecting pole $p$ from [13.16](../onesided/README.md#a-pole-prime-with-a-primitive-residue-test-at-every-level). That construction uses $a\equiv1$ and $n\equiv-233\bmod272$ on the 2- and 17-parts, so the stronger conditions reduce to the required ones. Choose the strict residues independently modulo $m$. The additional divisibility of $n$ by 181 is compatible with killing the remaining prime-to-$102$ part of $\#E(\mathbf F_p)$ by taking a least common multiple. At the resulting $p$ one has $P$ primitive modulo $m$, $Q-aP$ zero modulo $m$ and $p\equiv1\bmod N$. The primitive residue test is unchanged. This existence argument uses the joint Kummer and Chebotarev inputs of 13.16.

## Moving multiplicities and the exact complementary formula

If $\ell\mid d(Z)$ and $b$ is positive with $b\equiv1\bmod68$, then
$$
 v_\ell(d([b]Z))=v_\ell(d(Z))+v_\ell(b). \tag{3}
$$
In fact $Z$ reduces to a simple pole which lifts uniquely to a point $C_\ell\in\mathcal C$ over $\mathbf Q_\ell$ by good reduction of prime-to-$\ell$ torsion. The zeros and poles stay disjoint, so $1/h$ at the pole is a parameter times a unit. Thus $v_\ell(d(Z))$ is the parameter valuation of $Z-C_\ell$ in the formal group. The [formal logarithm](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=150) preserves that valuation over $\ell\mathbf Z_\ell$ since $\ell\ge5$ and the normalized invariant differential has integral coefficients. Now $[b]C_\ell=C_\ell$ and multiplication adds $v_\ell(b)$ to the logarithm valuation. This proves (3).

Let $e_0=v_q(d(Z))$. For any desired principal unit $V\bmod N$, choose $j\ge0$ such that
$$
 q^{c(e_0+j)}=V\bmod N.
$$
Take $b=q^j b_0$ with $b\equiv1\bmod1088m$, $b_0$ prime to $pq$, by CRT. Then $[b]Z$ still meets both poles with the same reductions, and still satisfies (2) and the strict conditions. By (3) its $q$ valuation is $e_0+j$ and its $p$ valuation is unchanged. Consequently
$$
 \boxed{
 \left(\frac{d([b]Z)}
 {p^{v_p(d(Z))}q^{e_0+j}}\right)^c
 \equiv A/V\bmod N .}
 \tag{4}
$$
This is the action of the full remaining integer, including any primes newly introduced by $b$. The same conclusion holds for an inert detecting pole with $p\equiv-1\bmod N$, as $p^c\equiv1$.

* Taking $V=A$ concentrates the entire complementary action at $q$. The residual integer acts trivially, though its individual prime factors need not do so.
* Taking $V=1$ moves the same action entirely off $q$. Thus the fixed reductions at the two poles cannot force the action of the factors outside them.

For the first choice put $E=e_0+j$ and let $\ell_r$ be defined by $(-2)^{\ell_r}=q^c\bmod N$. The desired reciprocity is now the congruence $k_r=E\ell_r\bmod m$ for unbounded $r$. Both $E\bmod m$ and $\ell_r$ are determined on the **rational** side. Equation (4) alone cannot identify them with the exponent of the exchanged torsion product. Conversely, choosing $V=(-2)^{k_r}$ would make triviality of the remaining action exactly the missing equality. This explains why prescribing the prime multiplicity using the answer one wants cannot prove the multiplier.

### A compatible sequence of concentrating valuations

The required multiplicities, modulo $m$, come from a single 3-adic unit. In the [strict height notation](../pole/README.md#global-direction-and-normalization) put $D=H(Q-tP,Q-tP)$ with $H$ the Bernardi height divided by three. Then
$$
 \boxed{\qquad E\equiv E_\infty=\frac{3072D}{\log_3 q}\pmod m .\qquad}
$$
Indeed the [strict numerator formula](../triplication/README.md#one-numerator-for-the-height) yields $4^B\equiv X_2^{2720x}\bmod N$ with $B=10880xD/\lambda$ and $\lambda=\log_3(4)/3$. Taking logarithms gives $\log_3 X_2\equiv12D\bmod N$. Monicity gives $\log_3 d(Z)\equiv256\log_3 X_2\bmod N$ for the basic lift, and the same logarithm for each allowed lift by invariance of $A$ and $3\nmid c$. As $v_3(\log_3 q)=1$, division loses exactly one trit. Thus this gives an explicit sequence of target **valuations**, requiring no factorization. It uses only rational height data.

## Two actual poles in one test

The [replay](replay.txt) uses inert detecting primes for speed. It takes $p=1088Nt'-1$ with $t'$ prime to $102$. Besides (2) impose $t'\mid n$ and choose $a$ modulo $N$ so that $1088t'(Q-aP)=O$ in the residue group. The script checks that this choice reduces to the strict ratio modulo $m$ and that $T_0=1088t'P$ has exact order $N$. At each level the initial lift has $v_q(d)=v_p(d)=1$. It then checks all $m$ choices $1\le E\le m$ by taking $b=q^{E-1}(q^{1-E}\bmod68m)$, which suffices to preserve both pole reductions. The [strict numerator ladder](../triplication/README.md#one-numerator-for-the-height) checks that the full action stays fixed in every case. For the concentrating choice it separately evaluates $R(-[b]Z)$ at both primes to verify both valuations directly.

| $m$ | Detecting $p$ | Concentrating $E$ | $q^{cE}\bmod N$ | Checked $k_r$ |
|---:|---:|---:|---:|---:|
| 3 | 2222783 | 1 | 4 | 2 |
| 9 | 23941439 | 7 | 7 | 7 |
| 27 | 194674751 | 16 | 4 | 2 |
| 81 | 1630456127 | 70 | 223 | 25 |

At $T=iT_0$ the [ordinary symbol test](../inert/README.md#why-an-inert-prime-detects-the-full-exponent) checks the published $k_r$ and rejects both other top trits. This is a joint pole and multiplicity check at low levels. It does not extend the precision in 13.16. All arguments here are outside Lean.

With Python 3.10+, `python-flint==0.9.0`, PARI/GP 2.19.1 and the C++17 compiler of 13.16, run from the repository root.

```sh
d=research/cyclotomic/complement
tmp=$(mktemp -d)
c++ -std=c++17 -O3 research/cyclotomic/inert/product.cpp -o "$tmp/product"
python3 -B "$d/replay.py" "$(command -v gp)" "$tmp/product" >"$tmp/result"
diff -u "$d/replay.txt" "$tmp/result"
```
