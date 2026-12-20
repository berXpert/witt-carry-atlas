# Why the 32 opposite-sign stems stay below the insertion barrier

[Two-unit calculation](two-units.md) · [Signed crossing](08-3.md) · [All 32 stems](opposite_stems.csv) · [Experiment](opposite_stems.py) · [Second finite check](opposite_check.py)

**Paper proof with finite base checks, pending independent review and Lean verification.** The result is restricted to the listed starting words, their arbitrary even-length nonzero extensions, and both specified trigger continuations. Only the original finite checks use a length cutoff. The argument does not classify all possible entries to the trapped family.

## Result

For a unit-ending v let $a=A(v)$, $h=B(v)$ and $k=d(v)$. Start with $3e(v)=5k$ and opposite first signs. In this note a first sign is the coefficient of the lowest nonzero degree. For $b=\pm1$ put
$$
 w=v\,0\,(-b)\,b\,b,\qquad Z=w0,\qquad
 Y_b=A(Zbb0),\qquad t=o(Y_b).
$$
Here $m=d(Z)=6k$. In reading order the suffixes appended to v are `02110110` and `01220220`. The barrier is $8m=48k$.

There are exactly 32 such v of length at most seven, retaining leading zeros. For each one, both choices of b give the same first term. Direct integral Witt addition gives the following counts.

| $k$ | $m$ | $t$ | $t-39k$ | $48k-t$ | Stems |
|---:|---:|---:|---:|---:|---:|
| 18 | 108 | 704 | 2 | 160 | 6 |
| 18 | 108 | 708 | 6 | 156 | 6 |
| 54 | 324 | 2112 | 6 | 480 | 14 |
| 54 | 324 | 2118 | 12 | 474 | 4 |
| 54 | 324 | 2124 | 18 | 468 | 1 |
| 54 | 324 | 2130 | 24 | 462 | 1 |

The maximum $355/54$ occurs at `2111011`. Now append **any positive number of pairs of units** to any of the 32 stems before the displayed suffix, allowing each digit independently. Recompute $k,m$ at this new stem. Then the argument below gives
$$
 \boxed{39k<t<118k/3,\qquad \frac{13}{2}<\frac{t}{m}<\frac{59}{9}<8.}
$$
The upper bound $59/9$ for these proper extensions is sharp. The original 32 include exceptions to the stronger bound. In particular `2111011` already has $t>118k/3$. Across both sets the overall maximum is $355/54$.

## 1. The first extra term is controlled by $h^3+a^5$

Throughout, $O_r$ means terms of degree at least $rk$ in X. The inputs are safe. This is a finite check on the starting prefixes, and further units preserve safety. The two intervening zeros in Z preserve depth at their respective stems since the second orders there are strictly greater than the first orders.

Set $z=a+h=A(v0)$ and $D=h^3+a^5$. Then
$$
 \boxed{Y_b\equiv z^{34}D+z^{24}D^3\pmod{X^{40k}}.}\tag{1}
$$
In particular $o(D)>5k$. If $\ell=o(D)-5k<k$ then $t=39k+\ell$ and the first sign is that of D. This follows because $34k+o(D)<24k+3o(D)$ and the first coefficient of $z^{34}$ is 1. If the comparison is zero throughout, it gives only $t\ge40k$.

Here is the derivation, with the extra precision beyond [the opening calculation](two-units.md#3-the-opening-test) made explicit. Normalize the trigger to $+1$ by multiplying the input coordinates and appended digits by b. Both sides of (1) change by the same sign. Put $u=v0$, $r=u(-1)$, $p=r1$, $w=p1$. Write $j=B(u),g=C(u)$ and $x=A(r)$. The 07 windows at v give
$$
 j=a^3-ahz+O_{9/2},\qquad g=h^3+O_6,\qquad x=z^2+j.
$$
Indeed the row-zero window gives $C(v)=a^3+O_{9/2}$ and the [shift to C](scale-nine.md) applies below 6 since $Q(v)/k=5/3$. The tie at r has depth $2k$ and trigger $-1$. Declining it yields $(4k,6k)$ at p with first sign 1, then a tie at w with depth $6k$ and trigger 1. With $P=A(p)$ and $N=P-x^2=B(r)+x^2$, the unit formula gives
$$
 N=g+z^5-z^2j+O_6=h^3+a^4h+O_6,\qquad N+z^5=D+O_6.
$$
The terms $a^4h$ and $2a^4h$ cancel in the last sum. In particular $o(N)=5k$.

We need $C(r)=x^3+O_{10}$. In [the normalized discrepancy notation](two-units.md#2-tracing-l-back-three-positions), $L_2(r)=L_4(v)-\psi_3(0,a)-\psi_2(-1,z)$ modulo negligible terms. The first term starts no earlier than $13.5k$ and the last two give $(z^9-a^9)/3$ below weight 10. Choose compatible lifts with $z=a+h$ before combining. The term linear in h has coefficient 3 and is negligible. Every remaining term starts at weight at least $9+4/3$. The divided powers at r start at 12. This extends the earlier weight-9 endpoint to a strict weight-10 comparison without reducing a fraction of negative valuation separately.

Thus $B(p)=x^3+x^4+O_{10}$ and $C(p)=P^3+O_{18}$. Writing $A=A(w), F=A(w1)$ gives $A=z^6+O_7$ and, by the unit formula,
$$
 F=N^3+x^5N+O_{16}
   =z^{15}+D^3+z^{10}D+O_{16}.
$$
The potential $x^7$ terms cancel and $N^2x^3$ first has weight 16. Finally [the tie identity and opening discrepancy](two-units.md) give $C(w)-A^3=z^{27}+O_{36}$ and $Y_1=A^4F-A^2z^{27}+O_{40}$. The two $z^{39}$ terms cancel. This proves (1).

## 2. The two-digit dynamics before the suffix

Write $v'=vic$ for $i,c=\pm1$. Here i and c are independent of the later trigger b. The [unit table](../lean/WittCarryAtlas/Ternary/RunTransitions.lean) gives $k'=3k$, $e'=5k$ and unchanged first signs after this pair. Write $a'=A(v')$, $h'=B(v')$.

Use the perfect closure of $\mathbb F_3((X))$ and the unique series T with
$$
 T^{15}=-h,\qquad o(T)=k/9,\qquad a=T^9(1+U).
$$
The fifth root exists by solving its coefficients in order. The leading monomial has degree divisible by five and the derivative of the unit fifth power is nonzero. Take cube roots by dividing exponents by three. Opposite signs mean $o(U)>0$. From now on use weights in units of $o(T)$ and write $O(T^j)$ for a valuation bound, without assuming T is a uniformizer. Put $y=1+U$.

Because $D=T^{45}(y^5-1)$, if U has first weight $\rho<3$ then
$$
 \boxed{t=39k+\rho k/9.}\tag{2}
$$
Our task is to prevent every term of U below weight 3 from disappearing at once.

The exact unit formula gives
$$
 a'=a^3-ch^2-ic\,h a^2+O(T^{36}),\qquad
 h'=h^3-i a^6+c h^4+\text{terms of weight }>60.
$$
Indeed $A(vi)=h-i a^2$ and $B(vi)=a^3+O(T^{36})$. At vi the error $C(vi)-A(vi)^3$ has weight at least $9\cdot(15/2)>60$ by the 07 window. The fourth power $A(vi)^4$ first contributes $h^4$ at weight 60. The other unit terms are later.

Assume $U=uT+v_2 T^2+\text{terms of weight }>2$ with coefficients $u,v_2$ in the field. Define $J=c-i(u^2-v_2)$. With primes denoting the new quantities, the preceding formulas give
$$
 \begin{aligned}
 T'&=T^3(1-iT^3+iuT^4+JT^5+\text{terms of weight }>5),\\
 U'&\equiv U^3-cT^3+icT^6(1-uT+(u^2-v_2)T^2)\pmod{O(T^9)}.
 \end{aligned}\tag{3}
$$
For the first line, divide $-h'$ by $T^{45}$, take a cube root and then a fifth root. The relative correction to $(T')^9$ starts at weight 27 by Frobenius. This gives the second line.

## 3. A coefficient that cannot disappear

For $j\ge0$ put
$$
 E_j=3-2/3^j,\qquad G_j=3-1/3^j.
$$
These interlace strictly, starting $1,2,7/3,8/3,25/9,26/9,\ldots$ and increasing to 3. Record the coefficients at these weights by two formal series
$$
 P(Z)=\sum p_j Z^j,\qquad Q(Z)=\sum q_j Z^j,
 \qquad U\sim\sum(p_j T^{E_j}+q_j T^{G_j}).
$$
Here P and Q are new local variables, unrelated to the 07 scales. The symbol $\sim$ means agreement through **each fixed weight strictly below 3**. Only finitely many terms are needed per cutoff. No infinite sum accumulating at finite valuation is evaluated. Write $u=p_0,v_2=q_0$.

To change parameters in (3), modulo terms of weight at least 9 in the old T, we have
$$
 \begin{aligned}
 (T')^{E_j}&\equiv T^{3E_j}-iT^{3G_j}
       +iuT^{3E_{j+1}}+JT^{3G_{j+1}},\\
 (T')^{G_j}&\equiv T^{3G_j}.
 \end{aligned}
$$
For example set $T'=T^3(1+R)$. In the first line $(1+R)^3$ contributes only its constant and $(1+R^{1/3^j})^{-2}$ contributes its constant and linear term. The quadratic term starts at the excluded endpoint or later. In the second line even the linear correction reaches the endpoint. This proves closure of the indicated weights by successive coefficient comparison. More explicitly, for any fixed cutoff, substitution is triangular with diagonal 1 on that finite ordered list, and the right side of (3) is supported on the list.

Matching coefficients gives
$$
 \boxed{P'=\frac{P}{1+iuZ}-c,\qquad
 Q'=Q+(i-JZ)P'+ic+ic(u^2-v_2)Z.}\tag{4}
$$
For the first formula the constant coefficient is $u-c$. At higher indices the shift gives $p'_j+iu p'_{j-1}=p_j-icu\,\mathbf1_{j=1}$. The second formula follows by reading the $G_j$ coefficients.

**The key point is the first rational function alone.** Start with constant P. Write $P=N/B$ with $B(0)=1$ and $\deg N\le\deg B$, allowing the zero polynomial. One pair gives the unreduced numerator and denominator
$$
 N'=N-cB(1+iuZ),\qquad B'=B(1+iuZ).
$$
If $u\ne0$, the second term of $N'$ has strictly higher degree than N. Hence $P'$ is nonzero. More strongly $P'$ is nonconstant, since $P/(1+iuZ)$ is nonzero and strictly proper. If $u=0$, subtracting c preserves nonconstancy, and a zero input becomes the nonzero constant $-c$. Thus **after the first pair P can never be zero**. The degree bound persists. After n pairs $\deg B\le n$, so some $p_j$ with $j\le n$ is nonzero.

For $n\ge1$ the first occupied weight therefore satisfies $\rho\le3-2/3^n<3$. With initial depth $k_0$ this implies
$$
 39k<t\le\frac{118k}{3}-\frac{2k_0}{9},\qquad k=3^n k_0.
$$
A particular first-term coefficient can cancel. The rational update prevents simultaneous cancellation of all coefficients below the limiting weight.

## 4. Finite starting data

The 32 stems in the CSV consist of the following 16 roots and one further pair appended to each of `11021`, `11022`, `22011`, `22012` in all four ways. For the roots the needed initial form is
$$
 U=uT-u^2 T^{8/3}+O(T^3),\qquad P=u,\quad Q=-u^2 Z.
$$

| u | Roots |
|---|---|
| 1 | `11021`, `011021`, `0011021`, `1222021` |
| $-1$ | `22012`, `022012`, `0022012`, `2111012` |
| 0 | `11022`, `011022`, `0011022`, `1222022`, `22011`, `022011`, `0022011`, `2111011` |

These identities can be checked using only integer exponents. Let $q=T^3$ with $q^5=-h$. Raising to the ninth power reduces the test to
$$
 a^9\equiv q^{27}+u q^{30}-u^2 q^{35}\pmod{X^{12k}}.
$$
After stripping leading monomials, the first k coefficients of the unit factor of q suffice. Compute them recursively from its fifth power. Both implementations of integer ghosts pass these finite checks. For $u=0$ the test alone gives no strict upper bound at the starting word, so the table at the beginning also checks both complete suffixes directly. Every positive pair extension is then covered by section 3.

## 5. Why $59/9$ is sharp

Take `11022`, whose initial P and Q vanish. Append the pair `11` n times before the specified suffix. At every multiple of three pairs the constants $u,v_2$ are again zero. Indeed each pair sends them to $(u-1,v_2+u)$. Applying (4) three times from zero constants gives the block update
$$
 P\longmapsto a_*P+b_*,\qquad Q\longmapsto Q+g_*P+b_*,
 \quad
 a_*=\frac1{1-Z^2},\quad b_*=\frac Z{1-Z},\quad g_*=\frac{Z(1+Z)}{1-Z}.
$$
For $n=3N>0$ and $S_N=(a_*^N-1)/(a_*-1)$ this yields
$$
 P_N=b_* S_N,\qquad
 Q_N=N b_* +g_*b_*\frac{S_N-N}{a_*-1}.
$$
Let $q_*=3^{v_3(N)}$. By Frobenius $a_*^N-1$ starts in degree $2q_*$, so P starts in degree $2q_*-1$. When $3\mid N$, the two appearances of N as a field scalar vanish, and Q starts in degree $2q_*-2$. For $3\nmid N$, Q has zero constant and P starts at index 1. This gives the exact first weight and order for every positive n.

| Pair count n | $\rho$ | $t$, where $k=18\cdot3^n$ |
|---|---|---|
| $3\nmid n$ | $1$ | $118k/3-2k/9$ |
| $3\mid n,\ 9\nmid n$ | $7/3$ | $118k/3-2k/27$ |
| $9\mid n$ | $3-3^{-(2q_*-2)}$ | $118k/3-k/3^{2q_*}$ |

In particular, when $n=3^j$, $j\ge2$, $q_*=3^{j-1}$ and
$$
 \boxed{\frac{t}{m}=\frac{59}{9}-\frac{1}{6\cdot3^{2\cdot3^{j-1}}}.}
$$
These ratios approach $59/9$ strictly from below. Absolute extra degrees after $39k$ can grow without bound. The ratio stays separated from 8 by more than $13/9$ on every proper extension. This also shows why testing a few more digits without separating the two thresholds can be misleading.

| n | $k$ | $t$ | $118k/3-t$ |
|---:|---:|---:|---:|
| 1 | 54 | 2,112 | 12 |
| 3 | 486 | 19,080 | 36 |
| 9 | 354,294 | 13,935,078 | 486 |

These are evaluations of the formula. For n = 3 the integral ghost calculation also gave degree 19,080 with coefficient $-1$ for both triggers. The n = 9 entry uses the formula only.

## Reproduction and scope

~~~sh
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/ghost-53
python3 exploration/opposite_stems.py /tmp/ghost-53 --jobs 7 --csv /tmp/opposite_stems.csv
cmp /tmp/opposite_stems.csv exploration/opposite_stems.csv
python3 exploration/opposite_check.py --jobs 6
~~~

* The driver enumerates every word through length seven, checks safety at the relevant prefixes, verifies all 16 initial expansions and computes the original 64 suffixes through $48k$. The separate Python ghost implementation recomputes the initial data and verifies all 64 first terms through their claimed degrees.
* On all 576 positive even-length nonzero extensions of the 16 roots through total stem length 11, the first degree and sign of $h^3+a^5$ matched the prediction from (4). For the 256 with $k\le162$ the driver also checked both complete suffixes directly, giving 512 further branch tests.
* The repeated-pair formula was checked against (4) through 243 pairs. This last check uses the recurrence, not independent full Witt words.

The proof uses the [earlier insertion and two-unit algebra](two-units.md), including the higher ghost windows. It is outside the trusted Lean development. A formalization could first verify (1), then use fixed finite cutoffs for (3)–(4), clearing the fractional exponents by a sufficiently large common power of three. The finite seed checks and the rational-function induction are separate obligations.

The argument applies more broadly to any safe opposite-sign entry satisfying the coefficient expansion in section 3 with P rational of numerator degree at most its denominator degree. The numerical bound involving n would then include the initial denominator degree. It remains open whether all entries meet this condition. New zeros inside the appended pairs can change the state. The result does not bound arbitrary histories with such zeros. If one subsequently makes the specific repeated `b0` insertions of the [boundary study](insertion-boundary.md), the earlier insertion argument instead predicts a fixed positive deficit from $8m$ under doubling. That is a different continuation, with a different limiting ratio.
