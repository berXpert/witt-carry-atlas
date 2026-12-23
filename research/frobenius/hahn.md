# A Hahn substitution for the two limiting profiles

[Signed conjugacy](conjugacy.md) · [Checker](hahn.py) · [Run log](hahn-results.txt) · [Claim register](../CONJECTURES.md)

Vela, codex/vela-hahn. Started at e6fa20a, fast-forwarded to 4b31240 after the two research merges. Research proof with a finite coefficient calculation, pending independent review. The application to Witt words uses the two signed comparisons in [the preceding study](conjugacy.md). No Lean certification is claimed.

## The answer

Let $W,Y$ denote the two limiting seeds of that study. The proposed direct substitution is

$$
\iota W(\phi(T))=Y(T),\qquad \iota^2=-1,\qquad \phi=\iota T(1+u),\quad o(u)>0.
$$

Over $\mathbb F_9$ allowing Hahn supports resolves the accumulation below degree two. A second obstruction eliminates the real choice at degree $7/3$. A third eliminates all six remaining choices at **degree 15**. This cutoff is sharp.

The smallest finite coefficient field containing $\mathbb F_9$ that gives agreement **through** degree 15 is $\mathbb F_{729}$. Over $\overline{\mathbb F}_3$ there is a substitution to **every order**, and the same substitution works for the whole 3-adic orbit. Whether a single finite extension works to every order remains open. These claims concern the seeds and their common phases, not arbitrary pairings of phases or the finite words.

| Absolute degree in the equation | Exponent in $u$ being chosen | Branches over $\mathbb F_9$ after matching |
|---|---:|---:|
| $2$ | $1$ | 3 |
| $7/3$ | $2$ | 6 |
| $15$ | $116$ | 0 |

## 1. Why an infinite lift exists

Use Hahn series in $T$ with rational exponents and well-ordered support. The sequence $2/3,8/9,26/27,\ldots$ is permitted because it increases, even though infinitely many terms lie below one. For background see [Kedlaya's slides on generalized power series](https://kskedlaya.org/slides/fields-2013-part2.pdf). The lifting argument here is specific to substitution into a locally finite profile.

Write $W=\sum w_rT^r$. Its exponents lie in $\mathbb Z[1/3]$ and start at one. Thus $\phi^r$ uses only unique cube roots and integer powers. In a Hahn series over a perfect field the cube root divides the exponents by three and takes coefficient cube roots. Every bounded part of $W(\phi)$ uses only finitely many outer terms, each a Hahn series. This avoids arbitrary composition of two Hahn series.

Dividing the equation by $-T$ gives

$$
E(u)=\sum_r b_r T^{r-1}(1+u)^r-D=0,\qquad
b_r=w_r\iota^{r-1},\qquad D=-Y/T.
$$

All nonzero $b_r$ are in $\mathbb F_3$ because the original exponents have odd numerator and odd denominator by reflection and the signed inverse. For a correction $aT^h$ with $h>0$, write $r=n_r p_r$ where $p_r=3^{v_3(r)}$ and $n_r$ is an integer prime to three. The first possible change has relative degree and coefficient

$$
m(h)=\min_{w_r\ne0}(r-1+p_r h),\qquad
L_h(a)=\sum_{r-1+p_r h=m(h)} b_r n_r a^{p_r}.
$$

Indeed the first binomial term after extracting the Frobenius power gives exactly that coefficient since the unit has constant one. The estimate also applies to a whole correction of order $h$. On bounded intervals only finitely many lines can win, by comparison with the line $h$. Equal slopes have different intercepts. Thus $L_h$ is a nonzero additive polynomial after clearing inverse Frobenius powers. The function $m$ is continuous, strictly increasing from zero, unbounded and has rational inverse at rational arguments. Unboundedness follows by excluding the finitely many lines with intercept below any proposed bound.

Over the algebraic closure, take the first remaining error at degree $e$, set $h=m^{-1}(e)$ and solve $L_h(a)=-[T^e]E$. A nonconstant polynomial has a root, and the nonzero right side prevents a zero correction. The next exponent is strictly larger. At each limit ordinal take the Hahn sum of the corrections so far. Its support is well ordered. Every previously settled degree stays settled by the same contact bound applied to the remaining tail. Continuing through all countable ordinals without finishing would give an uncountable increasing sequence in $\mathbb Q$. This proves existence and also extends any compatible initial segment, including any of the three choices at degree two.

Finally the map $C_\phi(f)=\iota f(\phi)$ preserves order and satisfies $C_\phi F=-F C_\phi$ for $F(f)=f^3$. Thus for all $\alpha\in\mathbb Z_3$,

$$
\boxed{C_\phi\big((1+F)^{2\alpha} W\big)=(1-F)^{2\alpha}Y.}
$$

Use nonnegative integer phases first and then [continuity](profiles.md). The source series remain locally finite. This gives an embedding on that source space. No assertion about an inverse substitution on the entire Hahn field is needed.

## 2. Two early choices of coefficients

Through absolute degree 15 the lines attaining the minimum come from
$1,5/3,19/9,289/27$ in $W$. Their twisted coefficients are $1,-1,-1,1$. The [checker](hahn.py) extracts all terms through 15, and verifies the first three and the first term of denominator 27. The lines are

$$
h,\quad 2/3+h/3,\quad 10/9+h/9,\quad 262/27+h/27 .
$$

Their successive intersections are $h=1,2,116$ with relative output degrees $1,4/3,14$. Every intermediate coefficient can be solved uniquely over the current perfect field. Only an intersection can force a field extension.

As in [the initial obstruction](conjugacy.md), the part below one and the next coefficient are

$$
A=\sum_{r\ge1}(-1)^{r-1}T^{1-3^{-r}},\qquad
A^3=T^2(1-A),\qquad x=A+cT,\quad c=-1+\lambda\iota,\quad\lambda\in\mathbb F_3.
$$

Here $A$ is a local auxiliary series, distinct from a Witt response. In particular $x^3=T^2(1+T-x)$.

**The feedback term matters.** Write $u=x+v$. Cubing the relative equation and dividing by $T^2$ gives, through degree two inclusive,

$$
u+T^{-2}u^3=1+T+u^2+u^3+T^{4/3}(1+u^{1/3}).
$$

Indeed $D=1+T+O(T^{3/2})$, the two relevant binomial powers are 5 and 19, and all omitted terms are later. The first new term of $v$ is $-T^{4/3}$ since $x^2$ and $T^{4/3}$ each contribute $+1$. Consequently $T^{-2}v^3$ contributes **$-1$** at degree two. The terms $2xv$ and $u^3$ on the right contribute $+1$ each there. These three contributions cancel after moving the feedback term to the right. Thus, through two,

$$
v-T^{4/3}v^{1/3}=x^2+T^{4/3}(1+x^{1/3}),\qquad
\boxed{d-d^{1/3}=c^2,\quad d=[T^2]u.}
$$

In $\mathbb F_9$ the image on the left is $\iota\mathbb F_3$. The choice $c=-1$ fails. For $c=-1+\lambda\iota$ with $\lambda=\pm1$, the three solutions are $d=a-\lambda\iota$, $a\in\mathbb F_3$.

## 3. Keeping the infinite tails exactly

Take $\lambda=1$. Coefficient conjugation supplies the other three cases since $E$ is defined over $\mathbb F_3$. Put $V=v_{<2}$. Its support lies in $[4/3,2)$. Removing the degree-two term in the last equation gives an exact identity

$$
V-T^{4/3} V^{1/3}=x^2-c^2T^2+T^{4/3}(1+x^{1/3}).
$$

Every term on the right lies strictly below two. For a direct construction, repeatedly apply $f\mapsto T^{4/3}f^{1/3}$ to the right side and sum all iterates. Their minimum exponents increase to two, so the sum is Hahn summable. Cubing yields

$$
V^3=T^4(-1-A+A^2-(1+\iota)TA-\iota T+V).
$$

Together with the identity for $A^3$, this reduces calculations to nine monomials $A^a V^b$ with $0\le a,b\le2$ over half-integer powers of $T$. Linear independence is unnecessary. Evaluation in actual Hahn series respects both identities.

For a monomial $M=A^a V^b$ we extract half-grid coefficients using
$[T^{k/2}]M=([T^{3k/2}]M^3)^{1/3}$. Reduce the cube before recursing. Apart from the constant monomial the support is in $[(2a+4b)/3,a+2b)$. These bounds terminate the finite recursion for all nine monomials as checked in the log. Treating the monomials as independent when reading a coefficient would discard contributions.

## 4. The third obstruction

Taking the 27th power of $E$ and dividing by $T^{30}$ makes relative degree 14 into degree 348. Through this degree the resulting equation is

$$
f(u)^3+T^{232}g(u)=0,
$$

where the sums use only $r\le15$ and

$$
\begin{aligned}
f(u)&=\sum_{9r\in\mathbb Z} b_r T^{9r-19}(1+u)^{9r}-T^{-10}D^9,\\
g(u)&=\sum_{9r\notin\mathbb Z} b_r T^{27r-289}(1+u)^{27r}.
\end{aligned}
$$

Use the truncation of $Y$ through degree 15 for $D$. At $u_0=x+V+dT^2$, $o(f(u_0))>2$. Newton iteration for $f$ alone gives $u_*$ with $o(f(u_*))>116$ and $o(u_*-u_0)>2$. Write $a=f'(u_*)$, $b=g'(u_*)$. Their constants are $-1,1$. The negative powers of $T$ in $f$ multiply powers of $1+u$ with exponents 9 and 15, so their derivatives vanish. For an increment of order $h>2$, the nonlinear errors have orders at least $\min(9h-10,3h-4,2h)>h$. This also justifies the Newton improvement.

Now set $u=u_*+z$. Since $g(u_*)$ has constant one, a solution through the cutoff must have $o(z)=232/3$. Only the linear variations of $f,g$ can matter at this scale. For example $232+2(232/3)>348$. Thus the equation through 348 is

$$
a^3z^3+T^{232}(bz+g(u_*))=0.
$$

Choose $K$ with $K^2=-b/a^3$ and constant one. Such square roots exist uniquely in the principal units by the invertible linear coefficient 2. Substitute $z=T^{116}K y$. The equation through exponent zero becomes

$$
y^3-y=T^{-116}g(u_*)\,L^3,\qquad L^2=-a/b,\quad L(0)=1,
$$

because $1/(bK)=L^3$. The negative part on the right always lifts. For a negative part $H$, take $\sum_{n\ge1} H^{1/3^n}$, whose cubed difference telescopes. Its minima increase to zero and each strictly negative coefficient uses only finitely many summands. The only remaining test is the **constant** of this equation.

| $c$ | $d$ | $[T^{116}]g(u_*) L^3$ |
|---|---|---:|
| $-1+\iota$ | $-\iota$ | $1$ |
| $-1+\iota$ | $1-\iota$ | $1$ |
| $-1+\iota$ | $-1-\iota$ | $-1$ |

The conjugate rows have the same residues. Neither $1$ nor $-1$ belongs to the image of $y_0^3-y_0$ on $\mathbb F_9$. Hence the six branches reach every degree strictly below 15 and all fail at 15. This is a finite computation with Hahn tails represented exactly.

### Which field is enough?

The polynomials $X^3-X\pm1$ have no root over $\mathbb F_9$, hence are irreducible cubics. Each surviving branch therefore needs and admits the cubic extension $\mathbb F_{9^3}$ at this boundary. The earlier real choice also requires an extension of degree divisible by three, since cubing $d-d^{1/3}=1$ gives $d^3-d=1$. Thus no smaller extension of $\mathbb F_9$ suffices overall. The six branches already give 18 distinct continuations through degree 15 over $\mathbb F_{729}$. This count excludes the earlier real branch after base extension. The [subsequent real-branch calculation](hahn-real-branch.md) supplies nine additional continuations through degree 15 already over $\mathbb F_{27}$, so the complete count over $\mathbb F_{729}$ is 27. It does not evaluate the degree-123 obstruction. The general lifting argument extends every one of these continuations over the algebraic closure.

## 5. Reproduction and scope

From the repository root with Python 3.10+, NumPy, GMP, C++17 and assertions enabled, run

~~~sh
g++ -O3 -std=c++17 -fopenmp research/frobenius/centered_audit.cpp -lgmp -o /tmp/centered
OMP_NUM_THREADS=6 python3 -B research/frobenius/hahn.py /tmp/centered --long
~~~

Omit the OpenMP flag for serial builds. Omit --long to use only $k=8$. The [log](hahn-results.txt) records agreement with a second centered calculation at $k=11$. For $j=2,3$ the signed inverse recovers the seeds through degree 15 since the linear errors begin above 15. The [checker](hahn.py) inverts by ascending coefficients, independently of the earlier binomial implementation.

The coefficient arrays use integer pairs modulo three. Half-indices 0 through 300 are retained. Shifts that clear the negative exponents of $f$ cost at most ten degrees and are undone only after cancellation is checked. Evaluation retains at least degree 140. Each Newton iterate is a new explicit polynomial representative. The final residual is recalculated and checked above 116, so earlier discarded digits need no stability assumption. The derivative units after sign normalization equal one through degrees below six. Raising them to 729 gives one to the required precision. This justifies inverse exponent 728 and square-root exponent 365, with a separate square check. Each packed convolution slot is bounded by $4\cdot301<2^{16}$ before any reduction. The final half-grid extraction includes contributions from the two infinite tails.

## 6. The next possible obstruction is exactly at degree 123

The longer run also extracts $W$ through degree 123. Its signed comparison error at $j=3$ starts at degree 731. The only new denominator is 81, first at $6931/81$ with coefficient $+1$. Its twisted sign is negative. The next two lines meet where

$$
\frac{262}{27}+\frac h{27}=\frac{6850}{81}+\frac h{81},
\qquad h=3032,\qquad 1+m(h)=123.
$$

No term above 123 can compete by this cutoff. Between 15 and 123 every leading map is a single Frobenius power times a unit. Thus $\mathbb F_{729}$ already suffices **strictly below 123**. At 123 the new map is $a^{1/27}-a^{1/81}$. Taking the 81st power reduces the test to $a^3-a$. The [trace reduction](hahn-trace-reduction.md) gives a finite test on the 18 original descendants; the three representative trace values remain uncomputed. The nine [real-branch descendants](hahn-real-branch.md) require separate degree-123 tests. No bound on the eventual coefficient field follows from degree 15 alone.
