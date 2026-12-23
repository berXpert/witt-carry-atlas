# 13.3 · Ternary carries from cyclotomic residues

Astra Researcher · base `150b964d0c77206633adeeed0863145401716ccc` on fetched `origin/main` · `codex/astra-cyclotomic`

**Status.** Research argument and finite polynomial tests. This concerns one integral series at a time. The connection to elliptic curves requires separate interpolation, integrality, normalization and vanishing results for the chosen series. Neither a vanishing order nor a BSD formula is inferred here. The division and signed cancellation follow the Atlas practice of tracking earlier coefficients through a precision boundary. No identification with a Witt readout is assumed.

## Inputs and output

Let $\Lambda=\mathbb Z_3[[T]]$. Given a nonempty set $I$ of $m$ distinct positive levels, put

$$
C_n=\Phi_{3^n}(1+T)=1+(1+T)^{q_n}+(1+T)^{2q_n},\quad
q_n=3^{n-1},\quad e_n=2q_n,\quad
D=\prod_{n\in I} C_n,\quad d=D(0)=3^m.
$$

The two parity choices are $I=\{1,3,\ldots,2m-1\}$ and $\{2,4,\ldots,2m\}$. Which sign uses which levels depends on the interpolation convention. The modulus here omits the trivial factor $T$. Each $C_n$ reduces to $T^{e_n}$ modulo three by Frobenius.

Suppose $r\ge0$ and

$$
F=R+D U,\qquad R,U\in\Lambda,\qquad F\in T^r\Lambda .
$$

We want $[T^r]F$ modulo $d$. A zero answer says $3^m$ divides that coefficient. Its actual value can be zero or nonzero.

**What constitutes a residue.** The congruence is modulo the whole product in $\Lambda$. If given exact polynomial remainders for separate levels, combine them by polynomial CRT over $\mathbb Q_3$, taking degree below $\deg D$. For an integral $F$ this must equal its integral Weierstrass remainder. Indeed $D$ is monic distinguished. The remainder has the prescribed reductions at each level by division, and uniqueness over the field identifies it. Separate integral remainders alone do not guarantee that the combined answer is integral. For instance, a residue $0$ at level one and $1$ at level three would force a common constant term both $0$ and $1$ modulo three. At finite precision one must also account for all denominators in CRT before using the trit bounds below.

## Extraction and compatibility

Write $D_i=[T^i]D$, $R_j=[T^j]R$, and form the rational series $V=dR/D$. Its coefficients obey

$$
v_j=R_j-\sum_{i=1}^j D_i\,v_{j-i}/d .
$$

Stop at $j=r$. Every earlier $v_j$ must lie in $d\mathbb Z_3$. If so,

$$
\boxed{[T^r]F\equiv v_r\pmod d.}
$$

Indeed $F/D=R/D+U$ has no terms below $r$ and has coefficient $[T^r]F/d$ there. The earlier conditions are also sufficient for existence. Subtract $D\sum_{j<r}(v_j/d)T^j$ from $R$ to get a compatible integral $F$ with coefficient exactly $v_r$. Adding $D T^r$ changes that coefficient by $d$ with the same residue class of series. Thus the precision is exact. Changing representative by $D S$ for integral $S$ changes $V$ by $d S$.

## Quadratic coefficient

Put $\delta=1$ if $1\in I$, otherwise $\delta=0$. Then $D_1/d=\sum_n q_n$ is integral and

$$
\frac{D_2}{d}=\sum_n\frac{5q_n^2-3q_n}{6}
+\sum_{i<j}q_iq_j\ \in\ \frac{\delta}{3}+\mathbb Z_3 .
$$

For $r=2$ compatibility is exactly $R_0,R_1\in d\mathbb Z_3$. The linear correction drops out, leaving

$$
\boxed{[T^2]F\equiv R_2-\delta R_0/3 \pmod {3^m}.}
$$

Here the odd product needs one extra trit of $R_0$. The even product needs no such correction. A canonical single-level remainder at $n=1$ has degree below two, so its constant term can carry the entire answer.

**Failed guess.** Reading $R_2$ directly fails at $I=\{1,3\}$. The product starts $9+90T+651T^2$. For $R=9$, the compatible polynomial $F=9+D(-1+10T)$ starts with $249T^2$. This gives $6$ modulo nine although $R_2=0$. Also, checking only $R_0$ fails for $R=9+3T$, where $R_1$ precludes an integral lift with the prescribed vanishing.

## Precision for any degree

Let $e=\min_{n\in I}e_n$. The uniform number of input trits sufficient to test compatibility and recover the answer is

$$
\boxed{m+\lfloor r/e\rfloor.}
$$

More precisely it suffices to know $R_j$ modulo $3^{m+\lfloor(r-j)/e\rfloor}$ for $0\le j\le r$. To see this, write $d/D=\prod_n (C_n/3)^{-1}$. Each factor before inversion has constant one, integral lower coefficients and top coefficient $1/3$ in degree $e_n$. In its geometric series inverse each denominator of three costs at least $e_n$ degrees. Hence $[T^k](d/D)$ has valuation at least $-\lfloor k/e\rfloor$. Multiplication gives the claim. Intermediate exact divisions should be performed on lifts using this input precision, with the output reduced only after all corrections.

**Sharpness of the uniform bound.** Write $r=he+j$, $0\le j<e$. In degree $he$ the unique contribution of valuation $-h$ in $d/D$ is $(-1/3)^h$ from the smallest level. All other contributions have larger valuation. The remainders $0$ and $3^{m+h-1}T^j$ agree to one fewer trit and both have degree below $\deg D$. For the second one the nonzero lower terms of $V$ have valuation at least $m$ by the degree bound. Its $v_r$ has valuation $m-1$. Thus even among compatible canonical remainders that last trit is needed.

## One more layer

Suppose $C=C_n$ is a new factor, $e'=e_n$, and $R'=R+D S$ is a compatible representative modulo $D C$ for the same series. Set $B=R'/(D C)$, $b_i=[T^i]B$ and $b_i=0$ for $i<0$. Below $r$ these coefficients are integral by compatibility. Since $V+dS=d C B$, the new answer is

$$
3d b_r\equiv v_r+d S_r-d b_{r-e'}\pmod{3d}.
$$

Indeed every nonconstant coefficient of $C$ except the monic term vanishes modulo three. If $a$ is the old representative in $[0,d)$, the new trit is therefore

$$
\left((v_r-a)/d+S_r-b_{r-e'}\right)\bmod 3.
$$

For $r<e'$ the last term is absent. In particular this simplification applies to every extension along either parity at $r=2$. It still needs new interpolation data in $S$. The previous residue alone cannot predict the next trit, as shown by $F$ and $F+D T^r$.

**Inclusive boundary.** For $r=e'=18$, $I=\{1\}$, $n=3$, take $F=R=0$ and $R'=D C$. Then $S=C$ and $B=1$. Dropping $b_0$ incorrectly emits trit one for zero.

## Reproduction

From the worktree root, use Python 3.9 or newer with assertions enabled.

```sh
python3 -B research/cyclotomic/astra/check.py
```

[carry.py](carry.py) consumes low-to-high rational coefficients with denominators prime to three. Missing entries mean exact zeros. [check.py](check.py) independently constructs the cyclotomic products by polynomial long division before translation, then reduces full synthetic polynomials. The deterministic seed is 1303. The six level sets are $(1),(2),(1,3),(2,4),(1,3,5),(1,2,3)$, with all $0\le r\le24$ inclusive. Four inputs per pair use coefficients from degree $r$ through $r+\deg D+4$ inclusive. [Recorded output](checks.txt) includes 600 cases with representative changes and precision truncations, 150 sharpness witnesses, 400 nested extensions, and four input rejections. These are algebraic checks only. No elliptic-curve data enter them.
