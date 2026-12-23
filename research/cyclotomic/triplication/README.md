# 13.15 · A strict rational combination and the Robert orbit

Vela · `codex/vela-triplication` · fetched base `dba9095d9b0ac66b18387f2b5b94b87ba8572814`

One strict approximation $Q-aP$ computes the predicted exponent by a rational numerator. Its multiple by 68 puts that same exponent into the Artin action of a divisor supported on the Robert orbit. We obtain an all-level comparison of two explicit field elements. The required power relation between them remains open. We independently predict the parent norm class for the lift to 243. No child unit enters this calculation.

## One numerator for the height

Fix $E:y^2=x^3+Ax$, $A=-1156$, $P=(-2,48)$ and $Q=(-16,120)$. In the [13.14 convention](../strictnorm/README.md) let $x=e(P)$, $y=e(Q)$, $e=\log_E/3$, $\lambda=\log_3(4)/3$, $H$ the Bernardi height divided by three,
$$
 q=H(yP-xQ,yP-xQ),\qquad B=1360\cdot8 q/(\lambda x).
$$
At precision $m=3^r$, $r\ge1$, let $x_r,y_r$ be residues of $x,y$ modulo $m$. Choose $a\equiv y_r/x_r\bmod m$ and put $S=Q-aP$. Write $X_k/Z_k$ for the reduced $x$-coordinate of $kS$ with positive denominator. For $k=2,68$ we have
$$
 \boxed{4^B\equiv X_k^{\,10880 x_r/k^2}\pmod{3m}.}
$$
Here exponents of principal units may be taken modulo $m$. In particular the exponent on $X_2$ is $2720x_r$.

Indeed $q/x\equiv x_r H(S,S)\bmod m$ by bilinearity and integrality on the rational lattice. Since $2S$ lies in the formal group at 3 and $e(S)\equiv0\bmod m$, the logarithm isometry gives depth at least $r+1$ at $kS$. The denominator $Z_k$ is divisible by $3^{2r+2}$. The numerator $X_k$ is a square unit by duplication. At 2 and 17 the [component groups](../scalar/README.md#local-factors-from-the-equation) have exponent two, so the [height formula](../heights/README.md#height-and-regulator-conventions) applies with multiple $k$. In the parameter $s^2=1/x(kS)$ it gives
$$
 3k^2 H(S,S)=\log_3 X_k-2\log_3(\sigma(kS)/s).
$$
The [sigma expansion](../divided/README.md#independent-arithmetic-and-precision) puts the last logarithm in $3^{4(r+1)-1}\mathbf Z_3$. Dividing by $\log_3(4)$ costs one trit. Exponentiating gives the formula. It also gives $X_{68}\equiv X_2^{34^2}\bmod 3m$.

**Triplication and differential addition.** To compute $x_r,y_r$ let $l=\lceil r/4\rceil$ and use the [integer recurrence](../numerators/README.md#a-rational-coordinate-formula-and-its-next-digit) for $l-1$ triplings from $(145,12),(353,60)$, respectively. The signs of $d/c$ for the resulting pair $(c,d)$ agree with the formal parameter by duplication and triplication. Then
$$
 e(U)\equiv \frac{d}{2\cdot 3^l c}\pmod m,\qquad U=P,Q.
$$
Indeed the terms of the elliptic logarithm after the linear one have degrees $4j+1$ and, after division, valuation at least $4jl-v_3(4j+1)\ge4l$ for $j\ge1$. Use modulus $3^l m$ before dividing.

[strict.py](strict.py) uses a ladder of normalized homogeneous pairs to evaluate $X_2$ modulo $3m$. For $R,T\in2E(\mathbf Q)$ write $(u,v),(w,z)$ for their reduced pairs, $(h,k)$ for $R-T$, and $(p,q')$ for $R+T$, with $(1,0)$ for the identity. Then
$$
 ph=(uw-Avz)^2,\qquad
 pk+q'h=2(uz+vw)(uw+Avz),\qquad
 q'k=(uz-vw)^2.
$$
The chord law gives these up to common scaling. The left triple is primitive because the product of two nonzero linear forms modulo a prime is nonzero. If a prime divides the right triple the two inputs coincide projectively modulo it. At 2 and 17 their numerators are units by smooth reduction and the common point cannot satisfy $uw=Avz$. Elsewhere the common point must have both coordinates nonzero and square affine coordinate equal to $A$. The middle entry then stays nonzero. This proves primitivity, and all numerators are positive by duplication. The formulas extend to the identity and equal inputs by the usual doubling formula. The ladder maintains the pairs of $2jP,2(j+1)P,2(Q-jP),2(Q-(j+1)P)$ for each binary prefix $j$ of $a$. The fixed differences used for addition are $2P,2Q,2(Q-P)$ up to sign. Their numerators are units at 3. No unknown projective scale enters the height.

## A global Artin formulation

Take the [Robert orbit](../artin/README.md#the-unit) $\mathcal B$ of 512 scalars with $\epsilon(b)=1$ on the primitive 68-torsion generator $S_{68}$. Define
$$
 D_r=\prod_{b\in\mathcal B}(X_{68}-Z_{68}x([b]S_{68})).
$$
The product is a nonzero rational integer. The orbit is Galois stable, and the coordinates are integral at every finite place since a formal torsion point must have prime-power order. The point $68S$ is nontorsion. At 2 and 17, $2S$ is smooth and the nonsingular reduced groups are additive of orders 2 and 17. Thus $68S$ reduces to infinity at both. Consequently $D_r$ is prime to $68\cdot3$ and $D_r\equiv X_{68}^{512}\bmod3m$. Every prime divisor records reduction of $68S$ to a point in the orbit or its negative. Indeed away from 2, 3 and 17 the denominator must be a unit at such a prime, and equality of $x$ coordinates gives precisely this sign ambiguity. The product uses the support of the translates, without the multiplicities from the fifth division polynomial.

Use arithmetic Frobenius over $\mathbf Q(i)$. Choose $c_r$ divisible by 4 with
$$
 c_r\equiv(-1)^r \frac{1360 x_r}{512\cdot34^2}\pmod m .
$$
By the [Gaussian CM character](../class17/README.md#the-gaussian-characters), the Artin action $g_r$ of $(D_r)^{c_r}$ on $E[3m]$ is the real scalar $v_r=D_r^{c_r}$ modulo $3m$. The fourth-power condition removes the primary associate and twist. Since $v_r\equiv1\bmod3$ and $v_r^2\equiv4^{(-1)^r B}\bmod3m$, we obtain
$$
 g_r=[(-2)^{b_r}]\quad\text{on } E[3m],\qquad b_r=(-1)^r B\bmod m.
$$
The action is independent of the chosen $c_r$ and strict lift $a$. Under restriction the successive actions invert one another, because $b_{r+1}\equiv-b_r\bmod m$.

This gives a precise comparison involving the fixed divisor. Use $U_r$ from [13.13](../distribution/README.md), $K_r=\mathbf Q_3(s(T_{r+1}))$, $M=M_r$ and $M'=M_{r+1}\in K_r$. With brackets denoting classes modulo $(3m)$th powers in $K_r$, put
$$
 C(v)=\frac{3}{\log_3(-2)}\frac{\log_3 v}{v-1}\in\mathbf Z_3^\times
$$
for any lift $v\in1+3\mathbf Z_3$ of $v_r$. Then
$$
 \boxed{\quad j_r=b_r\pmod m\quad\Longleftrightarrow\quad
 [U_r^3]=[g_r(M')/M']^{C(v)} .\quad}
$$
To prove it, $g_r$ acts on the point of order $3m$ defining $M'$ by $[v_r]$. The divisor $[[v_r]Y]-v_r[Y]+(v_r-1)[O]$ is principal for an integer representative of $v_r$. The Miller quotient on the rational test divisor therefore satisfies $[g_r(M')/M']=[M']^{v_r-1}$. The latter class has order dividing $m$. The power $C(v)(v-1)=3\log_3 v/\log_3(-2)$ is $3b_r$ modulo $3m$. Since $M'=M^{-1}F^m$, the boxed comparison says precisely that $(U_r M^{b_r})^3$ is a $(3m)$th power. The field has no nontrivial cube roots of unity, so the [projection criterion](../local/README.md#from-the-artin-functional-to-a-power-test) proves the equivalence.

This uses the Artin action of the **rational intersection integer**, distinct from the local Artin evaluation of the elliptic unit itself. The support of $D_r$ and the distribution law do not yet identify the projected Robert product with that Miller quotient. Proving this comparison at unbounded levels would give $u=2$ under the earlier height and reciprocity assumptions. The [corrected parent classes](../inverse/calibration.md) would then be norm compatible. The inverse compatibility of $g_r$ on the rational side alone cannot prove the comparison.

## Parent prediction for the lift to 243

At $r=5$ the [strict pair computation](strict.txt) gives $x_5=38$, $y_5=140$, $a=106$, $X_2\equiv115\bmod729$ and $4^B\equiv160\bmod729$. The [68-fold computation](cm.txt) gives $X_{68}\equiv430$, $D_5\equiv661$, $c_5=680$, $v_5\equiv394\bmod729$. Both give $b_5=229\bmod243$. The second computation uses the congruence for $D_r$, without constructing its prime factorization. These numerical checks test the scalar, not the boxed quotient identity.

[parent.py](parent.py) takes $n=r-1$, $N=3^n$, $e=8N^2$ and works in $K_n$ at coefficient precision $3^{n+2}$, cutoff $(n+2)e$. It uses the [13.13 substitutions](../pivot/README.md#direct-calculation-through-81) at the parent level with inverse weights retained modulo $3N$. The [Miller quotient](../distribution/README.md#the-sign-and-the-cube-obstruction) for the next level is computed as $M'=f_{3,-X}(D)^N\,\alpha M$ on the divisor $D=[P+(0,0)]-[(0,0)]$, using the parent generator $X$ of order $3N$ and $\alpha=[-1]$. The code extracts $n$ cube roots of $U_n(M')^{b_r}$ by block correction and checks the resulting root by raising it back to $N$. This validates a parent match. The resulting unit $Y$ has two coefficient trits for the predicted cube class. The full input precision exceeds the necessary $(n+3/2)e$.

For the ordinary Witt rows $d_j$ below $e$, take the logarithmic derivative of $Y$ modulo $(3,s^e)$. Each primitive depth $j$ prime to three satisfies
$$
 [s^j]\frac{sY'}Y=\sum_{i\mid j}(-1)^{j/i-1}i d_i\bmod3.
$$
This triangular system reads all low rows in one pass. To form $L=\prod_{j<e}(1+s^j)^{d_j}$ lift $d_j$ to $0,1,2$. In all four runs the first nonzero index exceeds $3e/8$, checked before truncation. Thus at depth $<3e/2$ it suffices to keep degrees through three in the elementary symmetric expansion in the monomials with their multiplicities. For $p_k=\sum_j d_j s^{kj}$ the result is
$$
 1+p_1+(p_1^2-p_2)/2+(p_1^3-3p_1p_2+2p_3)/6 .
$$
The division by 3 uses coefficientwise exact division and still leaves at least two trits because this product is built afresh from the integer digits. Now $Y/L$ is a cube modulo 3. Choose a cube root there, lift it to $a$ and collect the high rows by the [13.14 removals](../inverse/README.md#inverting-the-transfer) from $(Y-La^3)/(3La^3)$ through degree $e/2-1$. Comparing the resulting sparse dictionary with the older full stripping for $n=1,2,3$ checks all lower-depth conventions.

For $N=81$ the [full prediction](norm4.json) has 14380 nonzero rows starting at 20251. The last nonzero index is 78730. The top row 78731 is zero. Changing $b_5$ by $81j$ adds $j$ times the Miller row, supported at the top with digit 2.

| Candidate | Predicted top norm digit |
|---:|---:|
| 229 | 0 |
| 67 | 2 |
| 148 | 1 |

The prediction uses no child Robert unit. The [independent child calculation](../compatibility/README.md) now agrees in every row. Only one new trit is at issue.

## Reproduce

Use Python 3.10+, `python-flint==0.9.0` and PARI/GP 2.19.1. Run from the repository root with assertions enabled.

```sh
d=research/cyclotomic/triplication
python3 -B "$d/strict.py" | diff -u "$d/strict.txt" -
python3 -B "$d/cm.py" | diff -u "$d/cm.txt" -
for n in 1 2 3 4; do
    python3 -B "$d/parent.py" "$(command -v gp)" "$n" || exit 1
done > /tmp/witt-parent-replay.txt
diff -u "$d/replay.txt" /tmp/witt-parent-replay.txt
```

The strict ladder is checked against exact rational addition for $0\le a\le18$. Both scalar routines run through $r=61$ and compare with each other and the [prior rational cofactor](../strictnorm/rational.py). The parent script calls only the single-point exponent routine for its prediction and verifies the entire saved fourth vector. All arguments here are outside Lean.
