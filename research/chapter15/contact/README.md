# 15.2 · Local–global contact of ternary words

[Plan](../README.md#152-localglobal-contact) · [All pairs](pairs.tsv) · [Census](contact.py) · [Finite obstruction](obstruction.py)

Vela Researcher · `codex/vela-15-contact` · fetched base `ab77e8d99a9894a47e1c21fc389733509bce8e9e`

**Result.** The only unordered pairs of distinct words with equality in
C15.3 are
$$
\{0,2\},\quad\{1,2\},\quad\{01,02\},\quad\{01,10\},\quad\{001,002\}.
$$
These are strings in low-to-high order. For every $n\ge5$, the residual
degree in $t$ is at least **12**. The argument below is a research proof
with a finite calculation. It uses the integral ghost equations and
[reflection](../../../lean/WittCarryAtlas/Geometry/Reflection.lean).
The new bound and classification are outside Lean. They require no
unproved reconstruction hypothesis.

## Symmetry and contact

Write $N=3^n-1$, $z=(t-1)^2$ and $\Delta=A_w-A_v$. If $\Delta=0$ all
orders are infinite, so no residual degree is assigned. The census checks
for collisions before measuring orders. The integral argument below
also excludes collisions of distinct words in general over $\mathbb F_3$.

For $\Delta\ne0$, reflection acts by negation on $t-1$, so
$\Delta=P(z)$. Since $z-1=t(t+1)$, factoring $P$ gives
$$
P(z)=(z-1)^a z^b S(z),\qquad S(0)S(1)\ne0,
\qquad (r_0,r_{-1},r_1)=(a,a,2b).
$$
With $R(t)=S((t-1)^2)$ and $r_\infty=N-\deg_t\Delta$, this proves
$$
2r_0+r_1+r_\infty=N-\deg_tR.
$$
Equality in the upper bound by $N$ holds exactly when $S$ is constant.
The identity uses only symmetry and degree accounting. For actual words
$a\ge1$ because each terminal input digit is zero and $[0]=0$.

At any fixed even degree $2d\le N$, symmetry alone allows *every*
$a,b,e\ge0$ with $a+b+e=d$. Choose $S(z)=(z+1)^e$, so
$\deg_t R=2e$. In particular $P=(z-1)z^{d-1}$ works at every positive
degree in the census, with the same $r_\infty$, both required roots
$0,-1$ and zero residual degree. At degree 160 it gives $(1,1,158,82)$
for the four orders. The genuine minimum residual degree at $(n,i)=(5,4)$
is 108. Scaling controls matches either leading sign. The obstruction
below therefore uses information specific to Witt addition.

## Complete measurements

[Census](contact.py) enumerates all unordered pairs, retaining zero digits.
The word counts are 3, 9, 27 and 81 for lengths 1 through 4. There are
3, 36, 351 and 3,240 pairs, with no collisions. Every degree comes from
a scan of the complete difference, independently of C15.1. The [ledger](pairs.tsv)
includes length, both words, first differing Witt slot $i$, degree, leading
trit, the four orders and residual degree. The last row is the separate
eight-digit example.

| $n$ | $i$ | Pairs | $\deg_t\Delta$ | $r_\infty$ | Min $\deg_tR$ | Witness | Max $\deg_tR$ | Witness |
|---:|---:|---:|---:|---:|---:|---|---:|---|
| 2 | 1 | 3 | 4 | 4 | 0 | `0,2` | 2 | `0,1` |
| 3 | 1 | 27 | 20 | 6 | 0 | `01,10` | 18 | `00,11` |
| 3 | 2 | 9 | 16 | 10 | 0 | `01,02` | 12 | `10,11` |
| 4 | 1 | 243 | 72 | 8 | 46 | `022,110` | 70 | `000,111` |
| 4 | 2 | 81 | 68 | 12 | 40 | `011,022` | 64 | `100,111` |
| 4 | 3 | 27 | 52 | 28 | 0 | `001,002` | 46 | `200,201` |
| 5 | 1 | 2187 | 232 | 10 | 184 | `1122,2212` | 230 | `0000,1111` |
| 5 | 2 | 729 | 228 | 14 | 162 | `0122,0211` | 224 | `1000,1111` |
| 5 | 3 | 243 | 212 | 30 | 138 | `0011,0021` | 206 | `2000,2010` |
| 5 | 4 | 81 | 160 | 82 | 108 | `2221,2222` | 154 | `2000,2001` |

**Smallest failed guess.** First disagreement and length do not determine
$\deg_t R$. At $n=2$ the pairs `0,1` and `0,2` already give 2 and 0.
At $n=1$ there is only the empty word.

**Independent extremum.** For the empty prefix the first response is
$1-z$. To check the parent `00` independently, set $x_0=1+t$ and form
$$
x_j=\frac{1+t^{3^j}-\sum_{k<j}3^k x_k^{3^{j-k}}}{3^j}
\quad(j=1,2,3)
$$
over the integers. Substitution gives $x_1=-t(t+1)$ and
$x_2=-t-4t^2-9t^3-13t^4-13t^5-9t^6-4t^7-t^8$.
Reducing the numerator of $x_3$ modulo 81 gives
$-27t(t+1)(t-1)^{24}$. Thus $A_{00}=z^{12}(1-z)$.
The [sibling identity](../../../lean/WittCarryAtlas/Ternary/Siblings.lean)
then gives $A_{001}-A_{002}=z^{24}(1-z)^2$, so the four orders
are $(2,2,48,28)$ and the residual degree is zero. The census checks
the resulting polynomial coefficient by coefficient.

**Shared pair.** For `11211112` minus `11112112` both individual
triples equal $(108,108,108)$. The difference has
$(r_0,r_{-1},r_1,r_\infty)=(132,132,126,38)$,
leading term $+t^{19644}$ and $\deg_tR=19254$.
All coefficients through $19682$ inclusive enter the calculation.
These are pairwise orders before Cartier.

## Integral calculation at the fixed point

Put $s=t-1$, $z=s^2$, $q_j=3^j$ and $m_j=(q_j-1)/2$. Lift digits to
$0,1,-1$ and extend by zeros. Let $X_j(z)$ be coordinate $j$ after
adding $[1+s]-[-1+s]$ to the lifted input. The zeroth output is 3.
On reduction, the subtracted Teichmüller term clears the original zeroth
coordinate. The positive coordinates are unchanged, since adding that
term back to a vector with zeroth coordinate zero just inserts the head.
Thus $X_n\bmod3=A_w(1+s)$. For $j\ge1$ the integral ghosts read
$$
q_j X_j=C_j-3^{q_j}+2\sum_{\ell=0}^{m_j}\binom{q_j}{2\ell} z^\ell
-\sum_{r=1}^{j-1}3^{j-r}X_{j-r}^{3^r},
\qquad C_j=1+\sum_{k=1}^j3^k w_k.
$$
Odd terms cancel and the leading coefficient is 2 in degree $m_j$,
since $3^r m_{j-r}=m_j-m_r$.

The census computes this expression modulo $3^{n+1}$. Each division by
$q_j$ is checked and leaves enough precision because the later occurrence
of $X_j$ carries the factor $q_j$. A cube of a row of length $L$ with
nonnegative entries below $M=3^{n+1}$ has coefficients at most
$L^2(M-1)^3$. The packing base exceeds this bound. Translation of the
complete polynomial in $s$ uses $(s+a)^{3^k}=s^{3^k}+a$ one exponent
digit at a time. The inclusive $t$ cutoffs are 8, 26, 80, 242 and 19682.

## A finite obstruction for every larger length

### Reversal and the leading term

Use $u=1/z$ solely in this proof. Set $G_j=u^{m_j}X_j(1/u)$. For
$j\ge1$ we have the following identity over the rationals with integral
left side.
$$
G_j=\sum_{\ell=0}^{m_j}
\frac{2\binom{q_j-1}{2\ell}}{2\ell+1}u^\ell
+\frac{C_j-3^{q_j}}{q_j}u^{m_j}
-\sum_{r=1}^{j-1}\frac{u^{m_r}}{3^r}G_{j-r}^{3^r}. \tag{1}
$$
For a first differing slot $i$, put $b_j=m_i+j-i$ and
$E_j=u^{-b_j}(G_j(w)-G_j(v))$ for $j\ge i$.
Then $E_i=w_i-v_i$ exactly. For $j>i$, the constant-input term in the
difference has exponent $m_j>b_j$. Each earlier power difference with
$j-r\ge i$ starts no lower than
$m_r+b_{j-r}=b_j+m_r-r$. Only $r=1$ attains $b_j$.
There, the linear binomial term gives $E_j(0)=-4E_{j-1}(0)$, as
$G_{j-1}(0)=2$ and $b_{j-1}>0$. This proves inductively that all $E_j$
are integral polynomials and the displayed constant survives reduction.
In particular we have proved the ternary specialization of C15.1 needed
to replace $\deg_t\Delta$ by $2(m_n-b_n)$, including the sign
$(-1)^{n-i}(w_i-v_i)$. The census and degree identity above do not
make that substitution.

### Sixteen coefficients suffice for a strict improvement

Work modulo $u^{16}$, reducing integral results modulo 3. For $j\ge4$
the first three digits determine $G_j$ to this precision. Indeed a change
in slot $k\ge4$ first affects exponent $m_k+j-k\ge40$. When $i\le3$,
even the first sixteen coefficients of $E_j$ depend only on the two
three-digit prefixes, since $(m_4-4)-(m_3-3)=26$. For these pairs
[the checker](obstruction.py) computes (1) by exact integer division
through $j=16$, retaining degrees 0 through
$b_{16}(i=3)+15=41$ inclusive or the entire shorter polynomial.
The first outputs at $j=4,5$ are checked against the full census method.

For $i\ge4$ and $j>i$, or for **any** $i$ and $j\ge17$ with $j>i$,
we get the linear recurrence
$$
E_j=-\sum_{r=1}^3 u^{m_r-r}G_{j-r}(v)^{3^r-1}E_{j-r}
\pmod{(3,u^{16})}, \tag{2}
$$
with $E_{j-r}=0$ before slot $i$. To see this, expand the power
differences in (1) over the rationals and divide by $u^{b_j}$.
The input exponent $m_j-b_j$ is at least $m_j-m_{j-1}-1=3^{j-1}-1$.
The first four age shifts $m_r-r$ are $0,2,10,36$ and increase
thereafter. Nonlinear terms incur at least another $b_{j-r}$ powers of
$u$. For $i\ge4$ this is at least 40 whenever the difference is nonzero.
For $j\ge17$ the total shift is at least $m_r-r+j-r\ge16$ for the
three retained ages. Truncate first. The surviving linear terms have
integral coefficients because the binomial multiplier cancels $3^r$.

### Why the coefficients of (2) stabilize

The checker verifies for all 27 prefixes, $13\le j\le16$, that
$G_j\equiv G_*\pmod{(3,u^j)}$, where
$$
G_*=2+u+u^7+2u^8+u^{15}.
$$
For $j\ge17$ compare (1) at $j$ and $j-1$. For $\ell\le15$ use
$\binom{q_j-1}{2\ell}=\prod_{k=1}^{2\ell}(1-q_j/k)$.
Each factor is 3-integral and differs from 1 by a multiple of
$3^{j-3}$ even at the earlier index $j-1$, since $k\le30$.
Division by $2\ell+1$ loses at most three powers of 3. Consequently
the direct coefficient **difference** vanishes modulo 3.
The input terms are out of range. The power terms need only ages
$r=1,2,3$. The preceding $G_{j-r}$ and $G_{j-1-r}$ agree modulo 3
through degree $15-m_r$ by the initial checks and induction.
Cubing gains one power of 3 in this truncated integral ring, so their
$3^r$-th powers agree modulo $3^{r+1}$ before dividing by $3^r$.
This proves stability through degree 15. For (2) at $j=17$ we need
the first 16, 14 and 6 coefficients of $G_{16},G_{15},G_{14}$
respectively. Thus one fixed transition works from that step onward.

### Exhaustion and exclusion

For $i\le3$ the 351 unordered pairs of prefixes give the early readings
$E_j$ for $5\le j\le16$ and triples $(E_{16},E_{15},E_{14})$.
For $4\le i\le16$ use each of the 27 common prefixes and start at
$(1,0,0)$ at step $i$, rescaling the nonzero initial trit. Apply (2)
through step 16, testing only $j>i$. The triple at $i=16$ also covers
every later first disagreement, since the transition is then fixed.
Repeatedly apply the fixed transition until every successor has already
been visited. The resulting set contains every possible later triple
up to scaling, by induction on the number of steps.

| Finite calculation | Distinct entries |
|---|---:|
| Early readings | 5,299 |
| Starting triples for the fixed transition | 484 |
| Triples after closure, including starts | 26,610 |
| Readings from successors | 25,811 |
| All readings normalized to constant 1 | 17,453 |

If $\deg S\le5$, reversal and normalization would give
$E_n/E_n(0)=(1-u)^a H(u)$ with $H(0)=1$, $H(1)\ne0$ and
$\deg H\le5$. Since $(1-u)^{27}=1$ modulo $u^{16}$ over $\mathbb F_3$,
it suffices to enumerate $0\le a<27$. The 4,374 distinct resulting
models are disjoint from the 17,453 normalized readings. This proves
$\deg S\ge6$ and $\deg_tR\ge12$, completing the equality classification.

**Limits.** An earlier eight-coefficient test admitted spurious equality
candidates. For example `01001` and `01002` pass that test with $a=2$
modulo 9. Even at sixteen coefficients there are eight matches allowing
$\deg H=6$. A match in this window does not exhibit a word pair with
that residual degree. The [independent review](../review/residual.md) extends the bound to 28
and the [complete census](../review/full.txt) through $n=6$. The first
unenumerated minimum is $(n,i)=(7,1)$. Determining exact minima at
arbitrary $(n,i)$ remains open.

## Reproduction

Run from the repository root with Python 3.9 or later, standard library
only, assertions enabled.

~~~sh
python3 -B research/chapter15/contact/contact.py
python3 -B research/chapter15/contact/obstruction.py
~~~

The first command compares [pairs.tsv](pairs.tsv) byte for byte. Pass
`--emit` to regenerate it. The second computes the finite proof independently
of the ledger. Neither command edits Lean or needs historical worktrees.
