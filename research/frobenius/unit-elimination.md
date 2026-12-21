# How much of the nonlinear step can the index supply?

[Transport through the strict 15q window](nonlinear.md) · [Predictor](unit_free.py) · [Audit](unit_free_audit.py) · [Results](unit-free-results.txt)

**Research argument awaiting independent review.** Based on [16d935a](https://github.com/berXpert/witt-carry-atlas/commit/16d935a39e786cb22c72902163b2bfb566458902). This note assumes the preceding centered comparisons. All calculations concern the unperturbed words. No Lean result is claimed.

There are two different questions.

* **Inputs.** The whole comparison below $15q$ can use just the current $U$ below $5q$ and the digits of $j+1$. Section 5 gives a finite coefficient formula and an implementation. It needs no measured all-ones coordinate and no previous generations of $U$. The efficient way we tested to sum its terms still reconstructs the equivalent all-ones information.
* **Shortcut.** A Pascal polynomial plus $U$ gives a particularly cheap rule. Its first failure is predictable. A new series, with leading degree growing by **nine**, measures the missing information. A short digit formula captures its first terms. A comparably simple formula for the full window remains open.

## 1. Ask for the cube

Put $k=3j+2$, $q=3^k$, $E=3^{j+2}$, $b=3\cdot9^j$, $h=s^q$, $s=t-1$. All signs are in $\mathbb F_3$. Use the centered discrepancy $U=U_k=s^{-9q}(B-A^3)(1+s)$ on $1^{2k}2$ and the all-ones unit $\xi=-x_k/s^{2q}$ of the [previous proof](nonlinear.md). Primes denote a step from $j$ to $j+1$ throughout, so $q'=27q$. Write $O(N)$ for terms of degree at least $N$ in $s$.

Every exponent on the unit in the transport is divisible by three. Define

$$
\begin{aligned}
\mathcal P(U,C)={}& U^3-U^9+U^{27}
+h^3 C^{14}U^6-h^6 C^{19}U^3-h^9 U^{12}\\
&+h^{12}(C^{11}U^9-C^2U^{15}).
\end{aligned}
$$

Thus $U'=\mathcal P(U,\xi^3)+O(15q)$. Compute $\Pi=\sum_r c_r s^{q(1-3^{-r})}$ directly from the ternary expansion $j+1=\sum d_i3^i$ by

$$
\sum c_r z^r=\prod_i(1+z^{3^i})^{d_i}.
$$

The [Pascal law](nonlinear.md) gives $\xi=\Pi+hG$. Test the replacement $C_0=\Pi^3+h^3U$. Define the residual by

$$
H=G^3-U,\qquad \xi^3=C_0+h^3H .
$$

Here $H$ denotes a series local to this note. The three rates are

| Quantity | First degree | One step |
|---|---:|---:|
| Removed baseline | $9q$ | $\times27$ |
| Residual $H$ | $b=3\cdot9^j$ | $\times9$ |
| Input $U$ | $E=3^{j+2}$ | $\times3$ |

In particular $27b=E^2$. The first coefficient of $H$ is always $-1$.

## 2. The elementary rule and its exact failure

For $j\ge1$ the first term of $U'-\mathcal P(U,C_0)$ is

$$
\boxed{+s^{6q+6E+b}.}
$$

Indeed changing $C_0$ by $h^3H$ first affects the term with exponent 14. Its coefficient is $14(-1)=1$ in the field. The change to the next term starts at $9q+3E+b$, strictly later since $q>E$. The other terms are later still. The displayed degree is below $15q$. For $j=0$ the first two changes tie and give $-s^{111}$.

More generally, replacing $H$ by any approximation with actual-minus-approximation starting at $s^r$ with sign $c$ makes the first error occur at $6q+6E+r$ with sign $-c$ for $j\ge1$, provided the approximation has nonnegative order and the resulting degree is below $15q$. This is a sensitivity statement about this substitution.

The inexpensive refinement uses just

$$
H_{\rm short}=-s^b+(1-j)s^{3b}-s^{5b}.
$$

It is correct through degree $5b$ by Section 3. Substitute $C_0+h^3 H_{\rm short}$ to get agreement through $6q+6E+5b$ whenever that degree is inside the window.

| Transition | $b$ | First error using $C_0$ | First error with $H_{\rm short}$ | Full index weights |
|---|---:|---:|---:|---:|
| 2 to 5 | 3 | 111 (−) | 127 (−) | 135 shifts matched |
| 5 to 8 | 27 | 1,647 (+) | 1,791 (+) | 3,645 shifts matched |
| 8 to 11 | 243 | 40,095 (+) | 41,391 (+) | 98,415 shifts matched |
| 11 to 14 | 2,187 | 1,066,527 (+), predicted | agreement through 1,075,275, predicted | untested |

These are shifts from the new baseline, $243q$. The last row is a prediction. A failure of the elementary rule cannot disprove other possible formulas using the same inputs.

## 3. Proof of the third rate

The stronger comparison is

$$
\boxed{H'=H^9+H^{27}-h^9U^{18}+O(12q).}
$$

The first two powers explain the factor nine. The last term exactly accounts for the first discrepancy at $9q+18E$ for every $j\ge1$.

Use the notation $x,y,v,Z,P,Q,T,Y$ of [the extended expansion](nonlinear.md#4-substitution-and-return-to-the-word). In particular $x=-h^2\xi$, $v=y-x^2=h^5 Z$, $T=x_{k+2}$ and $Y=y_{k+2}$. For $k\ge5$ the same two polynomial steps, now retaining $T$ below weight 31, give

$$
T=x^9-x^{11}v+x^9v^2-x^{12}v-v^6-x^5v^4-x^{10}v^2-x^{15}+O(31q).
$$

This uses weights 2 and 5 on $x,v$. The previously bounded errors in $P,Q$ reach $T$ only at weight 32 or higher. Squaring $Y$ costs weight at least 90. Consequently $x_{k+3}=T^3-T^4+O(90q)$. The Pascal recursion gives $\Pi'=\Pi^{27}+h^{18}\Pi^9$ exactly. It follows that

$$
H'=\frac{-T^9+T^{12}}{h^{243}}-\frac{(\Pi')^3}{h^{81}}-U'+O(12q).
$$

Here the omitted term from the last odd update alone has relative weight at least 27. In the quotient the pure terms from $-x^{81}+x^{108}$, together with the Pascal subtraction, give $G^{81}+G^{27}$ below weight 12. Indeed $\xi^{108}-\xi^{27}$ has order at least $54q$, enough even after dividing by $h^{27}$.

The remaining terms from $T$ before subtracting $U'$ are

$$
\begin{aligned}
&-\xi^{99}Z^9-\xi^{114}Z^3+h^3\xi^{108}Z^6+h^6\xi^{117}Z^3\\
&\quad+h^9(-\xi^{81}Z^{18}-\xi^{96}Z^{12}+\xi^{111}Z^6-\xi^{126})+O(12q).
\end{aligned}
$$

For example the two copies of $-x^{81}v^{18}$ combine to $+x^{81}v^{18}$, which becomes negative after substituting $x=-h^2\xi$.

Put $U_0=-\xi^2Z$, $W=\xi Z^2-\xi^6$. We have $U=U_0+h^3W+O(5q)$. The first line becomes

$$
U^9+U^3-h^9W^3+h^3\xi^{42}U^6-h^6\xi^{57}U^3+O(12q).
$$

For the replacements use $\xi^{27}=1+O(18q)$ and $\xi^9=1+O(6q)$. In the second line the $Z^6$ and constant contributions cancel against $-W^3$ to the needed precision. Its combined coefficient at $h^9$ reduces to $-U^{18}-U^{12}$ modulo $O(3q)$. Subtracting $\mathcal P(U,\xi^3)$ leaves $G^{81}+G^{27}-U^9-U^{27}-h^9U^{18}$, as claimed.

The [direct check](unit_free_audit.py) supplies the step $k=2$ below 108 and the seeds through $5b$ at $k=2,5$. For $j\ge1$, $45b<9q$ and $9q+18E<12q$. Hence cubing twice propagates the terms through $5b'=45b$. The 27th power contributes just $-s^{27b}$ in this range, decrementing the middle coefficient by one. This proves $H_{\rm short}$ through its last displayed term for every $j$.

## 4. A second limiting profile

This part uses the same complete series space as the [first profile](profiles.md). Put $F(P)=P^3$, $A=1+F$ as additive operators and $L_j(t)=H_j(t^{1/b})$. For $j\ge1$,

$$
o(L_{j+1}-A L_j)=\frac{q+2E}{b}=3^{j+1}+6/3^j.
$$

This follows by dividing the exact defect degree by $9b$. These cutoffs increase strictly. The operator $A$ and its inverse preserve positive orders. Thus $A^{-j}L_j$ converges to a single series $V$ starting with $-t$. The first omitted increment is the only one at its order, giving

$$
o(H_j-(A^jV)(s^b))=q+2E
$$

with sign $+1$. In particular the substitution of this fixed profile for $H$ gives its first output error at $7q+8E$ with sign $-1$. This uses a fixed series whose required precision grows with $j$. It is not a finite seed formula for the whole window.

Writing $j=\sum a_i3^i$ now gives a second digit rule

$$
A^j=\prod_i(1+F^{3^i})^{a_i}.
$$

The rescaled $U$ profile advances by $A^2$, while the rescaled $H$ profile advances by $A$, up to the indicated errors. As for the original profile, $A^{3^r}=1+F^{3^r}$ gives exact separation $3^{3^{v_3(m-n)}}$ between $A^m V$ and $A^n V$ for distinct integers $m,n$. This extends the orbit map continuously and injectively to $\mathbb Z_3$. The two operators act on different profiles.

## 5. Full digit-indexed coefficient formula

Here is a finite sum that removes the auxiliary series as a supplied input. It is more expensive than the Pascal rule. Set $m=j+1=\sum d_i3^i$, $N=6m-1$, $q=3^{3m-1}$. Use $D_l$ from the [centered ghost calculation](../../geometry/three-points.md#center-an-all-ones-input).

A tree has an integer budget $n>0$ at its root. Its weight is a rational polynomial in $s$. Use either of these choices at every node.

1. A leaf of budget $n$ contributes $D_{n-1}(1,s)-D_{n-1}(-1,s)$.
2. Choose a cost $1\le c<n$ and $d\ge2$ ordered children, each of budget $n-c$. Multiply their weights by $-[z^d]D_{c-1}(-1,z)$. Only nonzero coefficients are used.

Let $\mathcal F(a,N)$ be ordered forests with $a$ roots, each of budget $N$. Multiply tree weights inside each forest. Define, for $(a,r)=(14,4),(19,3),(11,1),(2,1)$,

$$
M_a(s)=(-1)^a\sum_{0\le l<rq}
s^{3l}\left([s^{2aq+l}]\sum_{T\in\mathcal F(a,N)}\mathrm{wt}(T)\right)\bmod 3.
$$

Reduce only the complete coefficient sums. Every sum is finite by decreasing budgets and bounded degrees. The direct formula is

$$
\begin{aligned}
U'={}&U^3-U^9+U^{27}+h^3M_{14}U^6-h^6M_{19}U^3\\
 &-h^9U^{12}+h^{12}(M_{11}U^9-M_2U^{15})+O(15q).
\end{aligned}
$$

**Why the formula works.** Over $\mathbb Z[s]$, start with the Witt vector with all coordinates $-1$ and add
$[1+s]-[1]-[-1+s]+[-1]$ in Teichmüller notation. Coordinate zero stays $-1$. After reduction, its positive coordinates are those of the infinite all-ones input plus $[1+s]$. This follows from the all-ones input plus $[1]$ being the all-minus-ones vector over $\mathbb F_3$, then replacing the zeroth Teichmüller term. Subtracting constant ghosts and differencing normalized rows now gives the centered recurrence **exactly** over the rationals for the integral variations of the positive coordinates. The linear coefficients of $D_l$ vanish. Expanding that recurrence produces precisely the trees above. Thus each single-root sum is integral, and at $N$ it reduces to $x_k$. Ordered forests give its powers. After shifting the baseline and cubing, $M_a$ agrees with $\xi^{3a}$ below $3rq$. This suffices term by term.

The formula uses only $U$, integer arithmetic on the index digits, and fixed combinatorial weights. It is a compilation of the centered recurrence. The digits supply the budgets and scales, and there is **no claim of a bounded-state digit algorithm**. The Python implementation groups subtrees by budget and uses the equivalent undifferenced centered ghosts with modular cubing, which reconstructs the single-root information internally. Thus this removes an input, without demonstrating a computational saving over generating the all-ones row. In contrast Sections 1–3 need neither forest sums nor an independently measured unit for the elementary predictions.

Only $U$ below $5q$ is needed since its lowest power is the cube. One cannot iterate these fixed windows indefinitely from a small seed. The next step calls for $5(27q)$ input positions and this comparison supplies $15q$.

## Reproduction

From the repository root, use Python 3.9 or later, GMP and a C++17 compiler.

~~~sh
g++ -O3 -std=c++17 -fopenmp research/frobenius/centered_audit.cpp -lgmp -o /tmp/centered-audit
OMP_NUM_THREADS=6 python3 research/frobenius/unit_free_audit.py /tmp/centered-audit
~~~

Omit the OpenMP flag for serial execution. Use the option --through 8 to stop before the largest calculation. The standalone predictor takes digits least significant first and a sparse dictionary of nonzero residues. The caller must provide every nonzero coefficient within the requested input precision. The driver supplies the current and next genuine word and the independently measured all-ones unit for testing. The latter two are excluded from the predictor's inputs. The rational tree sum is separately checked at the seed through degree 53. The [log](unit-free-results.txt) records comparisons over whole windows, including zeros.
