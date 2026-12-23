# 13.19 · Integral annihilators across several levels

Astra Lean · `codex/lean-annihilator` · fetched base `107d6b11277e9ec63fac897c750ac78231023453`

A chain of $k$ compatible annihilators gives a test **modulo $3^k$** on one folded coefficient. Even when all low coefficients are divisible by three the test can detect agreement. This [standalone Lean argument](Annihilator.lean) gives a sufficient criterion and a sharp obstruction. Producing suitable chains for the actual Robert product at unbounded precision remains open.

## Inputs and statement

Use the [13.18 degree comparison](../degreeformal/README.md) and its arithmetic hypotheses (`Degree.Tower`). Write $3^{d_r}$ for the discrepancy order. Choose any $k$ levels $r_0<\dots<r_{k-1}$ with $1\le k\le r_0$. At level $r_i$ take an integral polynomial $f_i$ that annihilates every primitive discrepancy value in detector characteristic $p_i$, with mass $M_i=\sum_e |[X^e]f_i|<p_i$. As in 13.18, Lean requires only `Kills`, the resulting mask congruence for positive $d_{r_i}$. It is vacuous at order one. Genuine annihilation there also requires $f_i(1)=0\bmod p_i$.

Let $F_j(f)$ denote reduction modulo $X^{3^j}-1$ over the integers. Require the following transfer for each adjacent pair and $0\le j,b\le r_i$.

$$
3^b\mid F_j(f_{i+1})\quad\Longrightarrow\quad 3^b\mid F_j(f_i)
$$

Divisibility is coefficientwise. Lean uses sums against arbitrary binary masks of period $3^j$, equivalent by single-residue masks and addition. Constant families work. So do projections
$a f_i\equiv c f_{i+1}\pmod{3^{r_i},X^{3^{r_i}}-1}$ with $3\nmid a$ and arbitrary integer $c$ (`primitive_scale`). More generally an integral polynomial multiplier in place of $c$ works by convolution after folding.

For $n\ge1$ and $n+j\le r_0$, **either** $u\equiv2\bmod 3^n$ **or** $3^k\mid F_j(f_0)$ (`force`). In particular if $f_0(1)=0$, $F_j(f_0)\ne0$ and $M_0<2\cdot3^k$, the scalar agrees through $n$ (`light`). A nonzero coefficient divisible by $3^k$ costs at least $3^k$ in absolute mass, and its complement costs at least as much by augmentation zero.

## Why one factor of three accrues per level

Suppose agreement fails by $n$. Then $d_{r_i}=d_n+r_i-n$ is strictly increasing and $d_{r_0}>j$. At any step put $d=d_{r_i}>0$ and $H=3^{d-1}$. For any binary mask of period dividing $H$, split its weighted sum into the three parts indexed by $\lfloor e/H\rfloor\bmod3$. Rotation by $H$ equates these parts modulo $p_i$, and the mass bound makes them equal over the integers. Hence the original sum is **three times** the first part (`triple`).

The mask selecting that part has period $3^d$. At the next level this period still divides the new $H$, since $d_{r_{i+1}}>d$. By induction on the remaining length of the chain its sum for $f_{i+1}$ is divisible by $3^{k-i-1}$. Transfer applies since $d\le r_i$ and $k-i-1\le r_i$. This proves the same divisibility for the first part for $f_i$. Multiplying by three proves the induction step (`propagate`). The last level needs no transfer.

**Infinite consequence.** Suppose the small annihilators at an unbounded sequence of levels represent one nonzero integral $3$-adic measure on $\mathbf Z_3$. Precisely, the coefficient at each residue modulo $3^{r_i}$ agrees with that cylinder's measure modulo $3^{r_i}$. Then projections transfer by finite additivity. Choose a cylinder modulo $3^j$ whose mass has finite valuation $b$, take $k=b+1$, and for each $n$ start beyond $\max(k,n+j)$. Its first folded coefficient survives modulo $3^k$. Thus `windows` yields $u=2$. This interpretation uses only a fixed nonzero cylinder. The measure itself is an additional arithmetic input.

## Explicit construction and sharpness

For $j,k\ge1$ set $s=3^j$ and use the same polynomial throughout the chain,

$$
 f(X)=(X-1)\sum_{a=0}^{3^k-1}X^{sa}
     =(X-1)\prod_{\ell=0}^{k-1}(1+X^{s3^\ell}+X^{2s3^\ell}).
$$

The geometric sum vanishes at primitive orders $3^{j+1},\dots,3^{j+k}$ and the prefactor kills order one. This works integrally. Since $s>1$, the two supports are disjoint, $M=2\cdot3^k$ and $F_j(f)=3^k(X-1)$. For a discrepancy first failing at $n=h+1$ use $r_i=n+j+i$ with $k\le r_0$. Then $d_{r_i}=j+1+i$, and any detectors with $p_i>M$ suffice. This realizes equality in both cutoffs, even with a single common polynomial. The [perturbed rational-point classes](../rootdegree/README.md) give the order pattern for $h=9$ under the global projection. Whether the Robert product ever fails remains unknown.

Lean checks the one-factor construction $g=(X-1)(1+X^H+X^{2H})$ for $3\mid H$ (`filter_mask`, `sharp`). It kills order one and primitive order $3H$, has mass six and $F_1(g)=3(X-1)$. A second compatible annihilator would certify $r_0-1$ trits (`two`). Simply using $g$ again at the next larger primitive order fails, since the geometric sum has no zero of order $9H$. The general product and measure application above are paper arguments. No new scalar digits or unconditional annihilator family for $E_{34}$ are claimed.

## Reproduction

Run from the repository root with pinned Lean 4.30.0.

```sh
sh research/cyclotomic/annihilator/check.sh
```

The runner builds `Pole` and `Degree` in a temporary directory and checks 23 results with warnings treated as errors. The axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The main Lean library is unchanged.
