# 13 · Recovering a signed leading coefficient

[Contents](README.md) · [Claims and sources](evidence.md) · [Numerical tables](tables.md)

## 13A. A coefficient that changes

At the third cyclotomic layer of $E_{34}:y^2=x^3-34^2x$, the [reduced plus representative](../cyclotomic/trits.txt) begins
$$
 R=-18-126T-634T^2+O(T^3).
$$
Its quadratic coefficient is $5\bmod9$. The signed series has a double zero, and its quadratic coefficient is **$2\bmod9$**. Where did the difference enter?

Write $Y=1+T$ and $\phi_i=\Phi_{3^i}(Y)$ for $i\ge1$. The row determines a class modulo
$$
 D=\phi_1\phi_3=9+90T+651T^2+O(T^3).
$$
We must choose a representative whose constant and linear terms vanish. In $R-Dq$ the constant term forces $q_0=-2$ and then $q_1=(-126+180)/9=6$. Thus
$$
 [T^2]\big(R-Dq\big)=-634-90\cdot6+651\cdot2-9q_2
             =128-9q_2.
$$
The unknown $q_2$ disappears modulo nine. The two earlier divisions have changed the residue. We call their contribution the **carry**. The [exact row argument](../cyclotomic/vela/README.md) supplies the lower zeros and the analytic conventions for this example.

## 13B. Extraction and sharp precision

[Typeset proofs](../../output/pdf/13bc.pdf) · [LaTeX source](13bc.tex) · [Independent review](proofs/README.md) · [Lean theorem map](lean/README.md)

**Theorem 13B.1 (attainable coefficient, C13.81).** Work in $\Lambda=\mathbf Z_3[[T]]$. Put $Y=1+T$ and $\phi_i=1+Y^{3^{i-1}}+Y^{2\cdot3^{i-1}}$ for $i\ge1$. Take a product $D$ of $m\ge1$ distinct factors $\phi_i$, with minimum factor degree $e$. Let $d_i=[T^i]D$, so $d_0=3^m$. For $R\in\Lambda$ and target degree $r\ge0$ compute
$$
 b_j=[T^j]R-\sum_{i=1}^j d_i q_{j-i}.
$$
For $0\le j<r$ require $3^m\mid b_j$ and set $q_j=b_j/3^m$. Success is equivalent to existence of a lift $F\in R+D\Lambda$ with $T^r\mid F$. On success the possible degree-$r$ coefficients are exactly $b_r+3^m\mathbf Z_3$.

*Proof.* In $F=R-Dq$ the equations below $r$ force the quotient prefix since $D(0)\ne0$. Conversely that prefix extended by zeros gives one lift. Varying $q_r$ fills the entire coset. Thus compute $b_r$ by subtraction and stop **before** dividing it.

**Theorem 13B.2 (sharp precision, C13.87).** A trit is one digit of absolute base-three precision. The uniform bounds are sharp, including when success is promised for extraction.

| Task | Least uniform number of input trits |
|---|---|
| Extract the residue on successful inputs | $m+\lfloor r/e\rfloor$ |
| Decide success at $r>0$ | $m+\lfloor(r-1)/e\rfloor$ |
| Decide success at $r=0$ | $0$ |

*Proof.* Set $Z=3^m/D=\sum z_jT^j$ over $\mathbf Q_3$. Give $cT^i$ weight $e v_3(c)+i$. In $\phi_i/3$ the constant term has weight zero, and the only other term of weight zero among these factors is the top monomial of the unique smallest factor. This follows by reduction of $\phi_i$ to its top monomial modulo three. Consequently in $D/3^m=\sum u_iT^i$ equality of weight to zero occurs exactly at $0,e$, with $u_0=1$ and $3u_e\equiv1\bmod3$. The recurrence $z_j=-\sum_{i=1}^j u_i z_{j-i}$ now gives
$$
 v_3(z_j)\ge-\lfloor j/e\rfloor,\qquad 3^h z_{he}\equiv(-1)^h\bmod3.
$$
Indeed at $he>0$ only the summand with $i=e$ can have weight zero.

Since $ZR=3^m(R/D)$, success means divisibility by $3^m$ of the first $r$ coefficients of $ZR$, and on success $[T^r]ZR=b_r$. Knowing $[T^i]R$ to $m+\lfloor(r-i)/e\rfloor$ trits suffices for the joint task. Write $r=he+j$, $0\le j<e$. The inputs $0$ and $3^{m+h-1}T^j$ both succeed, agree at one trit less than the uniform bound and give outputs differing by $(-1)^h3^{m-1}\bmod3^m$. Apply the argument through $r-1$ for success alone. The [independent derivation](proofs/README.md#which-precision-is-sharp) also proves coordinatewise necessity for the joint task on unrestricted inputs.

**Corollary 13B.3 (retained augmentation, C13.93).** Suppose instead that the class is given by $P\bmod TD$, $P(0)=0$ exactly and $r\ge1$. Dividing the entire congruence by $T$ reduces extraction to degree $r-1$ for $P/T\bmod D$. The sharp uniform budget on the remaining coefficients is $m+\lfloor(r-1)/e\rfloor$, by multiplying both witnesses by $T$. This is a research consequence of the formal theorem.

For 13A, the augmented quotient starts $(0,54,668)$. Its canonical remainder after subtraction of $2D$ starts $(-18,-126,-634)$. Both give $b_2=128\equiv2\bmod9$. Their algebraic input domains need two and three trits respectively in the worst case.

## 13C. From trace to two series

**Theorem 13C.1 (reconstruction, C13.88).** Put $\omega_n=Y^{3^n}-1=TB_nD_n$, with $D_n$ the product of $\phi_i$ for $1\le i\le n$ of the same parity as $n$, and $B_n$ the opposite product. Empty products are one. Set $\epsilon_n=(-1)^{\lfloor n/2\rfloor+1}$ and use $\sigma(n)=+$ at odd levels and $-$ at even levels including zero. Integral lifts $\Theta_n$ satisfy
$$
 \omega_{n+1}\mid\Theta_{n+2}+\phi_{n+1}\Theta_n\qquad(n\ge0)
$$
if and only if there is a unique pair $F^+,F^-\in\Lambda$ with
$$
 \Theta_n\equiv\epsilon_n B_n F^{\sigma(n)}\pmod{\omega_n}\qquad(n\ge0).
$$

*Proof.* Induct from $B_0=B_1=1$ using $B_{n+2}=B_n\phi_{n+1}$ and $\omega_{n+1}=TB_{n+2}D_n$ to obtain $B_n\mid\Theta_n$. Cancelling in trace shows that $P_n=\epsilon_n\Theta_n/B_n$ satisfies $P_{n+2}\equiv P_n\bmod TD_n$. Since each factor lies in $(3,T)$, the coefficient of degree $k$ in a multiple of $j$ factors is divisible by $3^{\max(0,j-k)}$. Hence the $P_n$ converge coefficientwise on each parity. For fixed $n$ the integral quotients $(P_{n+2j}-P_n)/(TD_n)$ are Cauchy too, because their successive differences contain $j$ new factors. Taking limits preserves the whole congruence, including augmentation. The coefficient bound forces uniqueness. Conversely substitution gives trace on the displayed representatives and changes of lifts preserve it.

**Lemma 13C.2 (evaluation, C13.90).** Use a complete Hausdorff topological integral domain $S$ with a basis of open ideals at zero, a continuous unital map $\mathbf Z_3\to S$ and a continuous embedding into a Hausdorff topological field $K$. Choose $\zeta_n$ in $S$ of order $3^n$, $n>0$, and put $t_n=\zeta_n-1$. Then
$$
 H(t_n)=0\quad\Longleftrightarrow\quad \phi_n\mid H\quad(H\in\Lambda).
$$
Indeed $t_n^{3^n}\in3S$ ensures convergence by reduction modulo each open ideal. Exact order gives $\phi_n(t_n)=0$ and $t_n\ne0$. If $H(t_n)=0$, then $H$ cannot be a unit. Its constant term is $3u$, so $H=u\phi_n+TH_1$ with $H_1(t_n)=0$. Iterate to obtain a quotient in $\Lambda$. The reverse implication follows by evaluation.

**Theorem 13C.3 (finite and infinite interpolation, C13.91–92).** Under trace, choose one primitive root at each positive level, with no compatibility requirement. The signed pair is uniquely determined by
$$
 F^{\sigma(n)}(t_n)=\epsilon_n\Theta_n(t_n)/B_n(t_n)\quad\text{in }K .
$$
For just one sign, let $F\in\Lambda$ satisfy these exact identities through level $n$ on that branch. Then $D_n\mid F-P_n$. In particular, given $T^r\mid F$, use any $P\equiv P_n\bmod D_n$ and an approximation $R$ obeying
$$
 v_3([T^i](R-P))\ge m+\lfloor(r-i)/e\rfloor\quad(0\le i\le r),
 \qquad m=\lceil n/2\rceil ,
$$
with $e=2$ for plus and $e=6$ for minus. Extraction on $R$ succeeds and returns $[T^r]F\bmod3^m$. The precision budget concerns $R$, while the field identities are exact.

*Proof.* All factors of $B_n$ have smaller index, so $B_n(t_n)\ne0$. Reconstruction gives the identities. Conversely Lemma 13C.2 gives $\phi_n\mid F-P_n$. Join the factors inductively. The previous step and trace give $D_{n-2}\mid F-P_n=\phi_n U$ after the first positive level of that branch. Since $\phi_n\equiv3\bmod D_{n-2}$, this implies $D_{n-2}\mid3U$. Reduction modulo three in $3U=D_{n-2}V$ forces $3\mid V$, since $D_{n-2}$ reduces to a nonzero monomial. Cancel three to finish the induction. Apply 13B for extraction. With all levels the coefficient bound in 13C.1 forces uniqueness. The [independent review](proofs/README.md#primitive-evaluation-by-integral-division) also proves uniqueness from unbounded subsequences and gives counterexamples to dropping trace or extrapolating a finite prefix.

**Proposition 13C.4 (Hecke input).** A periodic integral symbol $f$ of period one satisfying $\sum_{u=0}^2 f((x+u)/3)=-f(3x)$ gives rows $\Theta_n=\sum_{j<3^n} f(4^j/3^{n+1})Y^j$ satisfying trace. Successive cubing gives $4^{3^k}\equiv1+3^{k+1}\bmod3^{k+2}$. Apply the law to $x=4^i/3^{n+2}$. The upper indices are $i+u3^{n+1}$ and the lower index is $i\bmod3^n$. Folding the three upper blocks proves the assertion. The [Lean certificate](lean/README.md) applies to symbols on $\mathbf Q$. Extension by zero from $\mathbf Z[1/3]$ preserves both laws.

**Arithmetic normalization (C13.94).** At generator $4$ on the trivial tame branch, the Atlas uses $f=2s$ with $s$ the real modular symbol divided by the least positive period. The character has order $3^n$ and conductor $3^{n+1}$. The two units $\pm4^j$ explain the pairing in $f$. Independently, [Pollack, section 5.2.1](https://math.bu.edu/people/rpollack/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf#page=19) doubles the primitive real period for disconnected real locus. Thus $F^\pm=2L^\pm_{3,\mathrm{Pollack}}$ on $E_{34}$ in the same orientation. The [normalization appendix](normalization/README.md) derives both signs and checks 1,092 symbols through layer six by Fourier expansion, with the [Manin computation](../cyclotomic/vela/README.md) supplying a rational grid. The analytic identification, period and lower zeros remain external to Lean.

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
