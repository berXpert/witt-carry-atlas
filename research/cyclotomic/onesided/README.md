# 13.16 · Two split residue tests and prime divisors of the pole denominator

Vela · `codex/vela-onesided` · fetched base `0ff702ff3d9c44141d284bf26650112d2352547f`

**The two rational coefficients pass through $729$.** The computation works over a single prime field. Independently, for every $m=3^r$ we construct a family of strict lifts with a prime divisor of the pole denominator at which a single residue equality can test the exponent. The prime itself has trivial Artin action on $E[3m]$. The missing identity involves the action of the remaining factors of the denominator.

## Two tests in a single residue field

Use the [odd quotient](../robertnorm/README.md) $h$ and the [global descent](../pole/README.md). Put $K=\mathbf Q(i)$, $N=3m$, and let $T$ generate $E[N]$ over $\mathbf Z[i]$. At a good split rational prime $p$ where $E[N]$ is rational over $\mathbf F_p$, take a reduction of $T$. For $B=3T$ let $M_{B,D}$ be the Miller function $f_{m,B}$ evaluated on $[D+R]-[R]$, with $R$ chosen to avoid the support. Define
$$
 U_T=\prod_{a\in(\mathbf Z[i]/N)^\times}
 h([a]T)^{-l(a)\operatorname{Re}(a^{-1})},
 \qquad N_{K/\mathbf Q}(a)\equiv\pm 4^{l(a)}\pmod N.
$$
The symbol notation is $\langle w\rangle=w^{(p-1)/m}$. The predicted identities are
$$
 \left\langle U_T M_{B,P}^{A}M_{B,Q}^{C}\right\rangle=1,\qquad
 \left\langle U_{iT} M_{iB,P}^{A}M_{iB,Q}^{C}\right\rangle=1.
$$
Here $P=(-2,48)$ and $Q=(-16,120)$. In the [height convention](../strictnorm/README.md) with $H$ the matrix of the Bernardi height divided by 3, $x=e(P),y=e(Q)$ and $\lambda=\log_3(4)/3$, take
$$
 (A,C)^t=(-1)^r\frac{544}{\lambda}\operatorname{adj}(H)(x,y)^t\bmod m.
$$
The predicted scalar is $k=A+C\,y/x\bmod m$. Under the global descent the actual coefficients are a common scalar multiple of this pair, with the same scalar relating the actual and predicted $k$. Changing the primitive $T$ need not fix complex conjugation. The pair of equations changes by an invertible linear substitution. Indeed replacing $T$ by $[d]T$ also shifts $l$ by a constant, whose contribution vanishes by the zero augmentation in the global argument. For $d=i$ even this shift is zero.

[split.py](split.py) uses $p=19131877=1+4374^2$, $i=4374\bmod p$. The points $[4\cdot729]P,[4\cdot729]Q$ have order three and different $x$ coordinates. Thus $[4]P,[4]Q$ generate $E[2187]$ over the integers by reduction modulo three. Also $T=[4\cdot 3^{6-r}]P$ and $iT$ give a basis of $E[N]$, since $i$ has irreducible polynomial modulo three. The calculations use $R=(34,0)$. For $a=u+iv$ one pair $a,-a$ contributes the exponents $-2l(a)(u,v)/(u^2+v^2)$ to the two products. This uses $h(-Z)=h(Z)^{-1}$ and relabels the second product by $a\mapsto ai$.

The [transcript](replay.txt) gives both unit symbols and the two columns of Miller symbols before comparison. It checks the proposed pair and rejects all eight nonzero perturbations by $(m/3)(j,k)$ with $j,k$ trits. This proves uniqueness at that precision, since any nontrivial kernel in $(\mathbf Z/m)^2$ contains an element of order three.

| $m$ | $A$ | $C$ | $A+C\,y/x$ | $20(A+C\,y/x)\bmod m$ |
|---:|---:|---:|---:|---:|
| 3 | 0 | 2 | 2 | 1 |
| 9 | 3 | 7 | 7 | 5 |
| 27 | 24 | 11 | 2 | 13 |
| 81 | 30 | 16 | 25 | 14 |
| 243 | 213 | 227 | 218 | 229 |
| 729 | 273 | 259 | 25 | 500 |

The finite field identities are direct. Their interpretation as a new trit of the local exponent uses the global descent.

## A pole prime with a primitive residue test at every level

Fix $r\ge1$. We can choose $a\equiv y/x\bmod m$ and $n\equiv1\bmod m$ so that $Z=2n(Q-aP)$ reduces to a pole of $h$ at a split rational prime $p$ with

* $E[N]\subset E(\mathbf F_p)$,
* $P$ of order $m$ in $E(\mathbf F_p)/m$ and $Q-aP$ zero there.

There are infinitely many choices of $p$ as the lift varies. The action of the full denominator raised to $c_r$ from [13.15](../compatibility/README.md#a-single-reduced-denominator) is unchanged by these choices. Indeed the numerator formula for $2n(Q-aP)$ uses $H(n(Q-aP),n(Q-aP))\equiv H(Q-aP,Q-aP)\bmod m$ and the point is still strict at 3 and smooth at the bad fibers. Monicity and coprimality apply as before.

**Prescribe the prime-to-three part.** Set $D=272$ and
$$
 F=K(E[D^2],D^{-1}P,D^{-1}Q).
$$
This extension is Galois and has degree prime to 3. The torsion image is in the Gaussian unit group modulo $D^2$, whose order is a power of two because 17 splits and $17-1=16$. The division fibers add only factors of 2 and 17. It is unramified at 3 by good reduction and finite étaleness. Prescribe the Frobenius at a chosen prime over $p_0=17233921$. The [seed check](seed.gp) gives
$$
 E(\mathbf F_{p_0})\simeq C_{272}\times C_{272\cdot233},\qquad
 W=[466](Q-P)=(16865085,7417299).
$$
The order is 68, $[34]W=(34,0)$, and $[4]W$ is off the two CM eigenlines. Evaluating the exact polynomial $R(-Z)$ of 13.15 in [the script](split.py) shows **$-W$ is a pole**.

Here is why these data transfer when we prescribe the same Frobenius on $F$. For $\ell=2,17$, write $d=v_\ell(D)$. The seed Frobenius $f$ has $f-1=D L$ on the Tate module, with $L$ invertible there since its $\ell$-primary fixed group is precisely $E[\ell^d]$. Its action modulo $D^2$ determines $L\bmod\ell^d$. For a reduced point $V=P,Q$ the Kummer displacement $(f-1)D^{-1}V$ has $\ell$-part $L V_\ell$, where $V_\ell$ denotes the primary projection. Indeed on the primary part we may take the division point in $E[\ell^{2d}]$ and the other components contribute zero there. Consequently $V_\ell$ transfers under the chosen identification of torsion. The pole condition transfers as well because its orbit is Galois stable and reduces injectively. Choose $a\equiv1\bmod D$ and $n\equiv-233\bmod D$.

**Prescribe the three-part.** Take
$$
 J=K(E[N^2],N^{-1}P,N^{-1}Q).
$$
Over $K(E[N^2])$ the joint Kummer image is $E[N]^2$. To see this, $P,Q$ are independent modulo 3 over $\mathbf Z[i]/3$ in $E(K)/3$. First use the [rational independence](../selmer/README.md) and restriction followed by trace. Then conjugate any Gaussian relation and add and subtract to separate real and imaginary coefficients. Restriction to the torsion field stays injective on $H^1(K,E[3])$ by the central $[-1]$ argument. The image in $E[3]^2$ is stable under the full scalar group since the CM image is already full at the [Lubin–Tate completion](../artin/README.md#the-unit). A proper subspace over $\mathbf F_9$ would give a vanishing nonzero Gaussian linear combination of the restricted classes. Surjectivity modulo 3 implies surjectivity at $N$ by elementary lifting in the finite additive group.

Prescribe the scalar $1+N$ on $E[N^2]$ and Kummer displacements $V,aV$ in $E[N]^2$, with $V$ primitive. This gives exactly the stated divisibility conditions. In fact $f-1$ is $N$ times an invertible endomorphism at 3, so the same primary projection argument gives $(P_3,Q_3)=(V,aV)$.

**Combine.** The intersection of $F$ and $J$ has degree prime to 3 and hence lies in $K(E[N^2])$ by the Kummer kernel. That field is totally ramified at 3 while $F$ is unramified, so the intersection is $K$. [Chebotarev's theorem](https://math.mit.edu/classes/18.785/2021fa/LectureNotes28.pdf#page=6) supplies infinitely many degree-one primes of $K$ with the prescribed conjugacy class. Choose a prime above each to realize the specified element. CRT already fixes $a$ modulo $Dm$. For $n$ also impose divisibility by the part of $\#E(\mathbf F_p)$ prime to $6\cdot17$. This kills the remaining components. Thus $Z$ reduces precisely to the prescribed pole. The assertion concerns a varying representative of the height, without a claim about a prime of the least nonnegative lift.

## What this isolates

At such a pole prime $M_{B,Q}$ and $M_{B,P}^a$ have the same symbol. For at least one of $B,iB$ the symbol on $P$ has order $m$ by the primitive Kummer displacement and perfect Weil pairing. Use a moved divisor if necessary. Under the global comparison the problem becomes a **single** equality
$$
 \langle U_T\rangle=\langle M_{B,P}\rangle^{-k},
 \qquad (-2)^k\equiv \operatorname{den}(h(Z))^{c_r}\pmod{3m}
$$
with the primitive choice of basis direction. The prime $p$ contributes identity to this Artin action because it splits on $E[N]$. Its occurrence in the pole orbit therefore cannot by itself explain the right side. The remaining factors must be accounted for collectively. The calculation above uses a different prime with two independent rational classes, so it tests both coefficients directly. No proof of the displayed equality for unbounded $r$ is obtained here.

## Reproduce

Use Python 3.10+, `python-flint==0.9.0` and PARI/GP 2.19.1 with assertions enabled. Run from the repository root.

```sh
d=research/cyclotomic/onesided
python3 -B "$d/split.py" "$(command -v gp)" | diff -u "$d/replay.txt" -
```

The script recomputes the seed, both unit products and Miller tests for $1\le r\le6$. The final level visits $4\cdot729^2=2125764$ opposite pairs. These arguments are outside Lean.
