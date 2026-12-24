# 13 · Recovering a signed leading coefficient

[Contents](README.md) · [Claims and sources](evidence.md) · [Numerical tables](tables.md)

## 13A. A coefficient that changes

At the third cyclotomic layer of $E_{34}:y^2=x^3-34^2x$, the [plus representative](../cyclotomic/trits.txt) begins
$$
 P=-18-126T-634T^2+O(T^3).
$$
Its quadratic coefficient is $5\bmod9$. The signed series has a double zero, and its quadratic coefficient is **$2\bmod9$**. Where did the difference enter?

Write $Y=1+T$ and $\phi_i=\Phi_{3^i}(Y)$ for $i\ge1$. The row determines a class modulo
$$
 D=\phi_1\phi_3=9+90T+651T^2+O(T^3).
$$
We must choose a representative whose constant and linear terms vanish. In $P-Dq$ the constant term forces $q_0=-2$ and then $q_1=(-126+180)/9=6$. Thus
$$
 [T^2]\big(P-Dq\big)=-634-90\cdot6+651\cdot2-9q_2
             =128-9q_2.
$$
The unknown $q_2$ disappears modulo nine. The two earlier divisions have changed the residue. We call their contribution the **carry**. The [exact row argument](../cyclotomic/vela/README.md) supplies the lower zeros and the analytic conventions for this example.

## 13B. Extraction and sharp precision

**Theorem 13B · Formal algebra (C13.81, C13.87).** Work in $\mathbf Z_3[[T]]$. Let $D$ be a product of $m\ge1$ distinct $\phi_i$, with minimum factor degree $e=\min_i 2\cdot3^{i-1}$. Given a representative $P$ and target degree $r\ge0$, compute
$$
 b_j=[T^j]P-\sum_{i=1}^{j}([T^i]D)q_{j-i}.
$$
For $0\le j<r$ require $3^m\mid b_j$ and set $q_j=b_j/3^m$. Stop at the first failed division. Success is equivalent to the existence of a lift $F\equiv P\bmod D$ with $T^r\mid F$. The possible degree-$r$ coefficients then form exactly $b_r+3^m\mathbf Z_3$.

Indeed the coefficient equations below $r$ force the quotient prefix since $D(0)=3^m$. Conversely that prefix, extended by zero, produces the required lift. Varying $q_r$ fills the entire coset. In particular the algorithm returns $b_r$ modulo $3^m$ **before** any division at degree $r$.

| Task | Least uniform number of input trits |
|---|---|
| Extract the residue on successful inputs | $m+\lfloor r/e\rfloor$ |
| Decide success at $r>0$ | $m+\lfloor(r-1)/e\rfloor$ |
| Decide success at $r=0$ | $0$ |

A trit is one base-three digit of absolute precision. The bound applies to the coefficients through the requested degree. A sufficient budget at index $i\le r$ is $m+\lfloor(r-i)/e\rfloor$. Each factor reduces to its top monomial modulo three, so one lost trit costs at least $e$ degrees. For sharpness write $r=he+j$ with $0\le j<e$. The [sharpness proof](../cyclotomic/sharpformal/README.md) compares zero with $3^{m+h-1}T^j$. Both succeed and the latter returns $(-1)^h3^{m-1}\bmod3^m$. At the parameters of 13A this is the pair $0,9$ with respective outputs $0,-3\bmod9$. The two inputs coincide modulo nine.

## 13C. From trace to two series

**Theorem 13C · Formal reconstruction (C13.88).** Put $\omega_n=Y^{3^n}-1=TB_nD_n$, with $D_n$ the product of $\phi_i$ for $1\le i\le n$ of the same parity as $n$, and $B_n$ the opposite product. Empty products are one. Let $\epsilon_n=(-1)^{\lfloor n/2\rfloor+1}$. Integral lifts $\Theta_n$ satisfy
$$
 \omega_{n+1}\mid\Theta_{n+2}+\phi_{n+1}\Theta_n\qquad(n\ge0)
$$
if and only if there is a unique pair $F^+,F^-\in\mathbf Z_3[[T]]$ with
$$
 \Theta_n\equiv\epsilon_n B_n F^{s(n)}\pmod{\omega_n},
 \qquad s(n)=+\text{ for odd }n,\quad s(n)=-\text{ for even }n.
$$

The trace congruence first gives $B_n\mid\Theta_n$ by induction. Cancelling $B_{n+2}=B_n\phi_{n+1}$ gives $P_{n+2}\equiv P_n\bmod TD_n$ for $P_n=\epsilon_n\Theta_n/B_n$. As the number of factors increases, every fixed coefficient of the difference tends to zero. To keep the whole congruence in the limit one also takes limits of the integral quotients $(P_{n+2j}-P_n)/(TD_n)$ for fixed $n$. The converse follows by substitution. The [Lean proof](../cyclotomic/quotientformal/README.md) also establishes invariance under changing the lifts.

**Arithmetic input.** For the applications we use the [paired modular-symbol convention](../cyclotomic/vela/README.md#which-series), the generator $\gamma=4$ of the cyclotomic group, $T=\gamma-1$ in its completed group ring, and Pollack's signs in plus, minus order. Identifying the formal pair with bounded signed $L$-functions requires integrality, the arithmetic trace relation, interpolation and a period choice. At this snapshot the formal primitive condition is divisibility by $\phi_n$. Evaluation at primitive characters remains a separate step. Trace alone supplies neither a rank nor the lower zeros used in 13B.

## 13D. An arithmetic prediction

Take $E_d:y^2=x^3-d^2x$ with $d>0$ squarefree and $3\nmid d$. Use the least positive real period $\Omega_1/\sqrt d$. For rational rank $r$ write $A=([T^r]F^+,[T^r]F^-)$ and $R$ for the [signed regulator](../cyclotomic/normalization/README.md) on the specified free basis. Set
$$
 [v,w]=v^+w^- - v^-w^+,\qquad
 f=\frac{2\prod_{q<\infty}c_q}{4^2},\qquad
 S_2=\#\mathrm{Sha}(E_d/\mathbf Q)[2^\infty].
$$
The factor two counts real components. The denominator uses the order of the rational torsion. Three questions arise in order. Does $[A,R]$ vanish? If so, what is the scalar $u$ in $A=uR$? Which arithmetic factors account for it?

**Observation 13D · Finite comparison (C13.85–86, C13.89).** On the [94 named twists](../cyclotomic/atlasextension/atlas.csv) we find
$$
 A\equiv fS_2R\pmod{3^{10}}.
$$
The ranks $0,1,2,3$ occur $6,4,78,6$ times. The sample combines earlier tests and selected examples, including two twists chosen for extra 2-Selmer dimensions. It does not estimate a population frequency. [Descent and lattice bounds](../cyclotomic/twistatlas/README.md) give $S_2=4$ on $82,1513,2329,3026$ and $S_2=1$ elsewhere, including the [six rank-three additions](../cyclotomic/atlasextension/README.md). Omitting $S_2$ fails on precisely those four rows.

If $s=\min_i v_3(R^i)$, division by a minimizing coordinate determines $u$ only modulo $3^{10-s}$. For instance $s=2$ on $4199$, leaving eight scalar trits. The rank-three rows also test the original carry mechanism. At plus layer three $C_3$ must be replaced by $C_3-C_1/3\bmod9$ for these representatives. On $3502,4199,4669$ the raw residues $8,3,6$ become $5,0,0$. The [tables](tables.md) compare this calculation with the moment outputs.

## 13E. What would determine the unit?

For $E_{34}$ the [basis](../cyclotomic/scalar/README.md) is $(-2,48),(-16,120)$ and $f=2$. Modulo $59049$ one obtains
$$
 R=(3304,22269),\qquad A=(6608,44538).
$$
The [projective argument](../cyclotomic/precision/README.md#the-projective-argument) gives $[A,R]=0$ under its interpolation, reciprocity and height identifications. Multiplication of $A$ by any unit preserves this equation. The [54-trit comparison](../cyclotomic/numerators/README.md) tests the scale directly. Any $2+3^{54}z$ still passes that finite test.

A different comparison uses torsion values and the rational pole action. In the [Hilbert measure coordinate](../cyclotomic/character/README.md) write $g=1+X$ and $G=\mathcal H-(g^\beta-1)$. Under the point and signed comparisons, $\beta$ is a unit and
$$
 G=X(\eta+XV(X)),\qquad \eta=\beta(u/2-1),\qquad V(0)\equiv1\bmod3.
$$
Inversion $g\mapsto g^{-1}$ induces a class of order $3^j/\gcd(3^j,\eta)$ in the level-$j$ augmentation ideal modulo $G$. The split calculation gives order one through $j=10$. An inversion-stable ideal at unbounded levels would force $\eta=0$. The needed identity for the actual divisor remains open (C13.78).

On [1513](../signed/unit1513/README.md) the analogous numerical target is $4\cdot4=16$, tested through 70 trits. In both cases the prime exclusions through 1000 have a finite cutoff. The determinant, the scale, and the full order of Sha require separate evidence. Chapter 14 pursues information that survives without an exact scalar formula.

[Continue to Chapter 14](chapter-14.md)
