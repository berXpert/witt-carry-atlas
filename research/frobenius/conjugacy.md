# Recovering both Frobenius actions from one word correction

[All ones](next-coefficients.md) · [Adjacent 20](adjacent-sign.md) · [Limiting profiles](profiles.md) · [Checker](conjugacy.py) · [Results](conjugacy-results.txt) · [Forecast](conjugacy-forecast.txt)

**Research derivation, conditional on the two signed word comparisons.** Started from [e6fa20a](https://github.com/berXpert/witt-carry-atlas/commit/e6fa20a947da1c68bca9c00f78e3392194075f98). The formal series calculations below use the stated comparisons and two finite starting expansions. Independent review is pending. No Lean result is claimed.

**Follow-up.** The [Hahn study](hahn.md) resolves the substitution question left open in Section 5 and records the remaining coefficient-field question.

## The result in one example

At $k=5\to8$ the adjacent family has a positive ninth power before rescaling. Remove its linear prediction and divide the remainder by the input profile. Below relative degree $25/2$ the quotient is exactly

$$
-T^9-T^{12}.
$$

The missing constant and these two coefficients reconstruct $G_1=1+F+F^2$. Here $F(f)=f^3$. Over $\mathbb F_9$ write $\iota^2=-1$. On every generation the same extraction gives a polynomial $G_j$ with

$$
\boxed{G_j^2=(1-F)^{2(j+1)},\qquad
(\iota^{-1}G_j\iota)^2=(1+F)^{2(j+1)}.}
$$

Squares here mean **composition**. The measured correction to one family encodes the two evolution operators through generation $j+1$. We still need two starting profiles to compute their respective values. The extraction uses neither profile as calibration.

## 1. Two normalizations in one series space

Use $s=t-1$, $k=3j+2$, $j\ge1$, $L=3^j$, $D=9^j$, $q=9L^3$, $M=2L^3$ and $C=3D/2$. Write $R_w=(B_w-A_w^3)(1+s)$ for the centered word discrepancy and define

$$
U_j=s^{-81L^3}R_{1^{6j+4}2},\qquad V_j=s^{-30L^3}R_{20\,1^{6j+2}2},
\qquad P_j=U_j(T^{1/(9L)}),\quad Q_j=V_j(T^{1/(4L)}).
$$

The subscripts on $U$ now count generations. At $j=1$ direct centered ghosts give, through degree two,

$$
P_1=T+T^{5/3}+O(T^{>2}),\qquad Q_1=-T-T^2+O(T^{>2}).
$$

Here $O(T^{>2})$ excludes degree two. Everywhere else $O(T^h)$ includes degree $h$. The recurrence below preserves the displayed terms. The adjacent seed at $j=0$ has a different normalization.

Use locally finite series with nonnegative exponents in $\frac12\mathbb Z[1/3]$ and coefficients in $\mathbb F_9$. Locally finite means finitely many terms below any fixed bound. The centered discrepancy has even support in $s$, so this group covers both rescalings. Write $o$ for the least exponent, with $o(0)=\infty$. Let $F$ cube the entire series, tripling exponents and conjugating coefficients. In contrast, coefficient conjugation alone fixes all exponents. Put

$$
S=(1+F)^2=1-F+F^2,\qquad S_-=(1-F)^2=1+F+F^2.
$$

As $F\iota=-\iota F$, for series over $\mathbb F_3$ we have
$S(P+\iota Q)=SP+\iota S_-Q$. These maps are additive and $\mathbb F_3$-linear. Their inverses exist on positive orders by a geometric series since $F$ raises order there. Each map and inverse preserves the first term.

## 2. A joint equation with a strict cutoff

The two research inputs in the original variable are

$$
\begin{aligned}
U_{j+1}&=U_j^3-U_j^9+U_j^{27}+s^{3q}U_j^6+O(s^{5q}),\\
V_{j+1}&=K_j^6V_j^3+V_j^9+V_j^{27}+O(s^{9M}),\\
K_j&=\sum_{r=0}^{j+1}c_r\,s^{3M(1-3^{-r})},\qquad
\sum c_r z^r=(1-z)^{j+1}.
\end{aligned}
$$

Use the [first correction](next-coefficients.md) and the [adjacent comparison](adjacent-sign.md), the latter depending on Astra's pair estimates. Define the correction polynomial $b_j$ and the joint profile $Z_j$ by

$$
b_j=-\sum_{r=1}^{j+1} c_r\,T^{C(1-3^{-r})},\qquad Z_j=P_j+\iota Q_j.
$$

Then

$$
\boxed{Z_{j+1}=SZ_j+T^D P_j^2+\iota b_j Q_j+O(T^C).}
$$

Indeed the first substitution uses $s=T^{1/(27L)}$, so the extra term becomes $T^D P_j^2$ and the error begins no earlier than $5D/3>C$. The second uses $s=T^{1/(12L)}$, so $K_j^3$ becomes $1-b_j$ and $K_j^6$ becomes $1+b_j+b_j^2$. As $o(b_j)\ge D$, its square is outside the window. All output comparisons are strict. Each step to a larger window needs input at the corresponding precision.

There is a short update for both weights. With $a_j=T^D$ it is exactly

$$
a_{j+1}=a_j^9,\qquad b_{j+1}=b_j^9+a_j^9(1-b_j^3).
$$

Pascal's rule gives the unchanged index in $b_j^9$ and the incremented index in $a_j^9(1-b_j^3)$ since $9D+3C(1-3^{-r})=9C(1-3^{-r-1})$.

### First departures from the linear prediction

Let $n=3^{v_3(j+1)}$. For actual next profile minus linear prediction, the degrees and coefficients are

| Component | Degree | Coefficient |
|---|---:|---:|
| $P$ | $d_P=D+2$ | $+1$ |
| $Q$ | $d_Q=C(1-3^{-n})+1$ | $-(j+1)/n$ |

Integer division comes before reduction. The first positive index in $(1-z)^{j+1}$ is $n$, with coefficient $-(j+1)/n$, by factoring according to the ternary digits of $j+1$. The leading term of $Q_j$ is negative. Also $n\le j+1\le 2j$, so $C3^{-n}\ge3/2$. Both degrees lie strictly between $D$ and $C$, grow strictly with $j$, and differ since $d_P\equiv2$ and $d_Q\equiv1\pmod3$. In particular neither is a power of three.

## 3. Recover the operator from the adjacent words

From two successive adjacent profiles one can extract the **whole** polynomial

$$
b_j=\left[\frac{Q_{j+1}-S_-Q_j}{Q_j}\right]_{<C-1}.
$$

Division loses one degree because $o(Q_j)=1$. Even the last possible term has distance $C3^{-(j+1)}\ge3/2$ from the original cutoff. Thus truncation loses no coefficient of $b_j$. This also gives an independent way of reading the nonzero digits of $j+1$ at the indices $r=3^a$.

For an indeterminate $X$ admitting iterated cube roots, form the additive polynomial with fractional powers

$$
L_j(X)=X+\sum_{r=1}^{j+1}c_r X^{3^{-r}}.
$$

Equivalently $L_j(T^{-1})=T^{-1}(1-b_j(T^{1/C}))$. This is just a relabeling of the finite coefficient list. No substitution into an infinite series of negative order is required. Since $L_j=(1-F^{-1})^{j+1}$ on a perfect field, clearing the roots gives an ordinary additive polynomial

$$
G_j=F^{j+1}L_j=(F-1)^{j+1}.
$$

This proves both composition identities at the start of the note, including the sign under $\iota$-conjugation. For $j=2$ the measured quotient is $T^{117}$ alone, so $G_2=F^3-1$. The missing intermediate terms are the ternary carry in $j+1=3$.

This construction turns a correction of genuine words into an operator valid on arbitrary inputs. The two seeds in the next section determine which inputs give the observed profiles.

## 4. A common limiting orbit and an exact conjugacy

The space is complete in order precision because every bounded part of a Cauchy sequence stabilizes. The unique seed whose iterates approximate $Z_j$ to growing precision is

$$
\Omega=\lim_{j\to\infty}S^{-j}Z_j=W+\iota Y.
$$

Indeed successive differences are $S^{-j-1}(Z_{j+1}-SZ_j)$. In each component the first omitted contribution has strictly smaller degree than every later one. Hence, exactly,

$$
o(P_j-S^j W)=d_P,\qquad o(Q_j-S_-^j Y)=d_Q.
$$

The first coefficients of these two errors are the negatives of those in Section 2. Uniqueness follows by the isometry. In particular $(\iota^{-1}G_j\iota)^2\Omega$ agrees with the **next** joint profile strictly below $C$, since the next two errors occur above $9D$.

Both projections of $S^\alpha\Omega$ have the same separation law for distinct $\alpha,\beta\in\mathbb Z_3$,

$$
o\big((S^\alpha-S^\beta)\Omega\big)=3^{\,3^{v_3(\alpha-\beta)}}.
$$

For $h\ge0$, $S^{3^h}=1-F^{3^h}+F^{2\cdot3^h}$. The first change has a nonzero coefficient in both projections because the seed starts with $(1-\iota)T$. An integer power prime to three scales that coefficient by a unit. Extend from integers by completion as in [the original separation argument](profiles.md). The parameter for the two projections is the same.

### Matching profiles, including their seeds

On the $\mathbb F_3$ space of orders at least one, let $M_W$ replace each monomial $T^{3^r}$ by $F^rW$ for $r\ge0$ and fix all other monomials. Define $M_Y$ similarly. Both are invertible order isometries. Indeed, solve for the input coefficients on the powers of three in increasing order using the nonzero diagonal, then subtract their contributions everywhere else. Only finitely many replacements matter below any cutoff. Both maps commute with $F$ since no off-list exponent at least one triples onto the list.

Put $J(T^x)=(-1)^{v_3(x)}T^x$ and extend linearly. Then $JF=-FJ$. Consequently

$$
\boxed{\mathcal C=M_Y J M_W^{-1},\qquad
\mathcal C S=S_-\mathcal C,\qquad
\mathcal C(S^\alpha W)=S_-^\alpha Y.}
$$

This conjugacy uses both seeds. The construction works for any two order-one seeds. The word-specific information is the extraction in Section 3 and the **exact** finite error

$$
o(\mathcal C P_j-Q_j)=\min(d_P,d_Q).
$$

The two errors have different orders so they cannot cancel. The same argument applies to every intertwining isometry taking $W$ to $Y$. No intertwining isometry takes the entire finite sequence to its partner, since that would preserve the distances of successive words from their linear predictions.

### Reading the generation from either finite profile

Apply $M_W^{-1}$ to $P_j$, or $M_Y^{-1}$ to $Q_j$. Up to the corresponding first error the result is

$$
\sum_{r=0}^{2j}(\pm1)^r\binom{2j}{r}T^{3^r}
$$

with plus for the original family and minus for the adjacent one. The first nonzero exponent outside the powers of three is precisely the error degree. Since $3^{2j}=D$ lies below it, the full row is already visible. Undo the alternating sign. The coefficient with **index** $r=3^a$, at **degree** $3^{3^a}$, is digit $a$ of $2j$ by the ternary factorization of $(1+z)^{2j}$. For example, at $j=2$ the row is $1,1,0,1,1$ after sign correction. Indices one and three give $11_3=4$, hence $j=2$.

This decoder needs a calibrated seed through the first error. The finite test uses $j=3$ to calibrate both earlier generations. It does not infer a seed from one early word.

## 5. The obstruction to substitution also occurs in the correction

Could multiplication by $\iota$ and a single change of variable do the job? Suppose $\iota W(\phi(T))=Y(T)$ with $\phi$ locally finite of positive order. The leading terms force $\phi=\iota T(1+u)$ with $o(u)>0$. The same argument works with $-\iota$. The seed terms through degree two are exactly those in Section 1, since the operators and their inverses first modify degree three. Dividing by $-T$ and using $\iota^{2/3}=-1$ gives

$$
u=T^{2/3}(1+u^{1/3})^5+O(T).
$$

Thus $o(u)=2/3$. All terms quadratic or higher in $u^{1/3}$ start above degree one after the shift. It follows that

$$
u=T^{2/3}-T^{2/3}u^{1/3}+O(T).
$$

Each replacement forces the next nonzero term. The required part below one is

$$
\sum_{r\ge1}(-1)^{r-1}T^{1-3^{-r}}
=T^{2/3}-T^{8/9}+T^{26/27}-\cdots .
$$

This violates local finiteness. The obstruction holds for every pair of limiting phases since the first terms persist. It leaves open a substitution in a larger series space allowing well-ordered support with finite accumulation.

### Where the same series appears in real words

Take $j=3^m-2$ with $m\ge1$, starting at $1,7,25,79$. Write $N=j+1$. In characteristic three

$$
(1-z)^N=\frac{1-z^{3^m}}{1-z}=1+z+\cdots+z^N.
$$

By Section 3 the measured correction encodes exactly
$H_N(X)=L_j(X)-X=\sum_{r=1}^N X^{3^{-r}}$. Twist by $\iota$ on both sides and put $Y_N(X)=\iota H_N(\iota X)$. Then

$$
\boxed{T\,Y_N(T^{-1})=\sum_{r=1}^N(-1)^{r-1}T^{1-3^{-r}}.}
$$

These are precisely the first $N$ forced terms of the failed substitution. All $N$ terms fit in the word comparison, including the last one. For example $j=1$ recovers $T^{2/3}-T^{8/9}$ and $j=7$ predicts eight terms. The identity is finite at every $m$.

There is a compact explanation. Since $N$ is even, telescoping gives

$$
H_N^3-H_N=X-X^{3^{-N}},\qquad
Y_N^3+Y_N=X-X^{3^{-N}}.
$$

For $X=T^{-1}$ the remaining term approaches exponent zero from below. In the coefficientwise limit on strictly negative exponents, the two equations become $H^3-H=X$ and $Y_*^3+Y_*=X$. This is an Artin–Schreier equation and its $\mathbb F_9$ twist. In particular the obstruction uses the **first power** of $1+F$, whose square drives the original profile. This limit is coefficientwise only. It does not converge in the order topology of Section 4. Existence of the forced first part in a larger space leaves the higher terms of a full substitution unresolved.

At the next boundary there is already a restriction on any such extension. If $u$ has coefficient $c$ at degree one, comparing the relative degree-one terms gives $c+c^{1/3}=1$. The higher binomial terms begin at $10/9$ and the next term of $W$ also enters later. Over $\mathbb F_9$ there are three choices $c=-1+\lambda\iota$, $\lambda\in\mathbb F_3$. Which choices lift further is open here.

## 6. Checks and a prediction

Compile the integer-ghost driver and run from the repository root with Python assertions enabled. Omit the OpenMP flag for serial use.

~~~sh
g++ -O3 -std=c++17 -fopenmp research/frobenius/centered_audit.cpp -lgmp -o /tmp/centered
OMP_NUM_THREADS=6 python3 research/frobenius/conjugacy.py /tmp/centered
OMP_NUM_THREADS=6 python3 research/frobenius/conjugacy.py /tmp/centered --forecast
~~~

Use the option --last 2 for a quick first transition. The full [comparison log](conjugacy-results.txt) uses actual centered rows for $k=5,8,11$ and measures both components on a common grid of spacing $1/972$.

| Transition | Strict cutoff | First real error | First imaginary error | Grid positions | Corrected mismatches |
|---|---:|---:|---:|---:|---:|
| $5\to8$ | $27/2$ | $11$ (+) | $10$ (+) | 13,122 | 0 |
| $8\to11$ | $243/2$ | $83$ (+) | $118$ (−) | 118,098 | 0 |

The direct comparisons include structural zeros. The measured divisions returned the two operators in Section 3. Checking their squares on seeds calibrated at $k=11$ is an algebraic consistency test. The checker also transferred 27 generated phases both ways (nine distinct at this cutoff), tested 40 polynomial updates and checked the telescoping tails for $m=1,\dots,6$. The latter are algebra tests. Only $m=1$ in that special subsequence was tested on words.

### Forecast made from longer direct inputs at k = 11

The input caps in absolute $s$ degree were 1,860,043 and 708,588. At $k=14$ the common strict cutoff becomes $2187/2$. The first disagreements of the predicted corrected output with the plain linear rule are

| Family | Rescaled degree | Absolute degree | Linear coefficient | Corrected coefficient |
|---|---:|---:|---:|---:|
| $P$ | 731 | 43,579,620 | $-1$ | 0 |
| $Q$ | 730 | 16,179,750 | 0 | $-1$ |

The [forecast log](conjugacy-forecast.txt) hashes the predicted coefficient streams in order of increasing integer shift from the corresponding baseline, starting at zero. Include all shifts strictly below the scaled cutoff, including zeros. Use ASCII digits 0, 1, 2 without separators or newline. There are 797,162 and 354,294 shifts respectively. The $k=14$ outputs have **not** been calculated independently here.
