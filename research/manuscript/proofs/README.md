# Independent proof review · Chapters 13B–C

Astra Researcher · `codex/astra-13bc-proof` · fetched base `9fba8c5a6219760303123c3d2a2ce391f744de02`

**Finding.** The extraction, sharp uniform precision and trace reconstruction in the [earlier draft](https://github.com/berXpert/witt-carry-atlas/blob/56f43d51a3fef870c4527d7a32089facf4b54de9/research/manuscript/chapter-13.md) hold with the stated inputs. The new [primitive evaluation certificate](../../cyclotomic/interpolationformal/README.md) closes the formal evaluation step. Two distinctions matter in applying the results.

* A quotient retained modulo $TD_n$ contains an exact augmentation. Reducing it modulo $D_n$ discards that extra datum. The two precision problems have different sharp bounds.
* Trace supplies existence of a series matching the *rows*. Primitive values give uniqueness of integral candidates. For arbitrary rows, matching the primitive values need not imply reconstruction.

This is an independent mathematical derivation and finite replay for [C13.81, C13.87–88 and C13.90–91](../../CONJECTURES.md). The additional precision statements for individual columns and retained augmentation below are research consequences. They have no separate Lean claim. The proof takes the input symbol laws as given. It does not identify an elliptic curve's period, analytic series or vanishing order.

## 13B · A weight calculation

Write $A=\mathbf Z_3[[T]]$, $Y=1+T$, $\phi_i=1+Y^{3^{i-1}}+Y^{2\cdot3^{i-1}}$ for $i\ge1$. For a product $D$ of $m\ge1$ distinct such factors let $d=D(0)=3^m$ and $e$ be the minimum factor degree. Work temporarily over $\mathbf Q_3$ and write
$$
 Z=d/D=\sum_{j\ge0}z_jT^j,\qquad V=ZP.
$$
For a lift $F=P-Dq$ to have its first $r$ coefficients zero is equivalent to $V-dq$ having that property, since $Z(0)=1$. Consequently the first $r$ coefficients of $V$ must belong to $d\mathbf Z_3$, and this suffices by taking $q_j=V_j/d$ for $j<r$. On success $V_r$ is integral by the degree-$r$ coefficient of $DV=dP$. For $r=0$ the prefix condition is empty and $V_0=P(0)$. Then $F_r=V_r-dq_r$ ranges over the entire indicated coset. The same coefficient equations give the integer recurrence in [Universal](../../cyclotomic/universalformal/README.md). Replacing $P$ by $P+DS$ changes $V$ by $dS$.

Give a term $aT^i$ weight $e v_3(a)+i$, with zero of infinite weight. Each factor reduces modulo three to its top monomial. Its least weight is $e$, attained at the constant and also at the top term **only for the smallest factor**. In the product $D$ all weights are therefore at least $em$. Equality occurs precisely in degrees $0,e$, with $D_e/3^{m-1}\equiv1\bmod3$. Here $D_i=[T^i]D$.

From $z_0=1$ and
$$
 z_j=-\sum_{i=1}^{j}(D_i/d)z_{j-i}
$$
induction gives $e v_3(z_j)+j\ge0$. At $j=he$ with $h>0$, only $i=e$ can contribute weight zero. Multiplication by $3^h$ and reduction modulo three give
$$
 3^h z_{he}\equiv-3^{h-1}z_{(h-1)e}\equiv(-1)^h\pmod3.
$$
This proves both the denominator bound and its exact boundary without first constructing a vanishing lift.

### Which precision is sharp?

An input change at index $i\le r$ in $3^{m+\lfloor(r-i)/e\rfloor}\mathbf Z_3$ changes every $V_k$ for $k\le r$ by a multiple of $d$. Conversely fix $i$, set $h=\lfloor(r-i)/e\rfloor$ and compare $P=0$ with
$$
 P'=3^{m+h-1}T^i.
$$
In $ZP'$ all coefficients below $j=i+he$ belong to $d\mathbf Z_3$. At $j$ the residue is $(-1)^h3^{m-1}\bmod d$. This yields the following conclusions.

1. For the operation returning either failure or the residue, the weighted budget is minimal **in each coordinate** on unrestricted series inputs. If $j<r$ the success flag changes. If $j=r$ the output changes. The same argument through $r-1$ gives the budget for success alone, with no input required when $r=0$.
2. When success is promised, use $i=r\bmod e$. Both inputs succeed and the residue changes. Thus the least uniform precision is $m+\lfloor r/e\rfloor$ even on successful canonical remainders, since $i<e\le\deg D$. The case $j<r$ in part 1 cannot be used to claim coordinatewise necessity under that promise.
3. For a row given modulo $TD$ with $r\ge1$ and augmentation fixed at zero, write $P=T\widetilde P$. Dividing the lift congruence by $T$ reduces exactly to the problem modulo $D$ at degree $r-1$. Hence the least uniform precision on the remaining coefficients for successful inputs is $m+\lfloor(r-1)/e\rfloor$. Multiplying the previous witnesses by $T$ proves necessity within this algebraic input class. A particular arithmetic family may impose further restrictions. An approximate augmentation cannot be treated as an exact zero.

For the [archived layer three](../../cyclotomic/vela/theta.json) of $E_{34}$ the unreduced plus quotient begins $(0,54,668)$ in powers of $T$. Subtracting $2D$, where $D=\phi_1\phi_3$ starts $(9,90,651)$, gives the canonical triple $(-18,-126,-634)$. The augmented quotient reads $668\equiv2\bmod9$ directly because $9\mid D_1$. The canonical remainder has raw residue five and requires its constant correction. The respective uniform budgets for these two input classes are two and three trits.

Uniqueness of the smallest degree suffices in this argument. A repeated minimum can change the lower bound. For $D=\phi_1^3$ the first three coefficients are $(27,81,108)$ and $27/D=1-3T+5T^2+O(T^3)$. At $r=2$ three input trits suffice even though the formula for distinct factors would demand four.

## 13C · Existence from trace

Retain the manuscript notation $\omega_n=Y^{3^n}-1=TB_nD_n$, with $D_n$ the same-parity product through $n$ and $B_n$ the opposite product. Write $\epsilon_n=(-1)^{\lfloor n/2\rfloor+1}$. Suppose the lifts satisfy
$$
 \Theta_{n+2}+\phi_{n+1}\Theta_n\in(\omega_{n+1})\qquad(n\ge0).
$$
This condition survives changes by multiples of $\omega_n$ at any level, since $\phi_{n+1}\omega_n=\omega_{n+1}$. From $B_0=B_1=1$, $B_{n+2}=\phi_{n+1}B_n$ and $\omega_{n+1}=B_{n+2}TD_n$ we obtain $B_n\mid\Theta_n$ by induction. Put $P_n=\epsilon_n\Theta_n/B_n$. The sign flips every two steps. Cancellation therefore gives $P_{n+2}-P_n=TD_n U_n$ with $U_n\in A$.

For each $s=0,1$ form the telescoping sum
$$
 F_s=P_s+\sum_{j\ge0}TD_{s+2j}U_{s+2j}.
$$
Every factor is in $(3,T)$. Products of $j$ such factors have coefficients through degree $k$ divisible by $3^{\max(0,j-k)}$, uniformly after multiplication by any integral series. Thus this sum converges coefficientwise. For $n=s+2a$, factor $TD_n$ out of the tail beginning at $j=a$. The remaining series still converges, since its $j$th summand contains $j-a$ extra factors. This proves $F_s\equiv P_n\bmod TD_n$ including the augmentation. The same bound annihilates the difference of any two candidates. Here $F_1=F^+$ and $F_0=F^-$. Multiplication by $\epsilon_n B_n$ reconstructs every row. Conversely the exact lifts $\epsilon_nB_n F_s$ satisfy trace by cancellation, so every choice of lifts does.

For the Hecke input on $\mathbf Z[1/3]$, extending by zero to $\mathbf Q$ preserves periodicity and the Hecke identity because each of $x+1,3x,(x+j)/3$ belongs to this subgroup exactly when $x$ does. By successive cubing,
$4^{3^k}\equiv1+3^{k+1}\bmod3^{k+2}$. Taking $x=4^i/3^{n+2}$ and $M=3^{n+1}$, the three arguments $(x+j)/3$ coincide modulo one with $4^{i+jM}/3^{n+3}$ since $4^i\equiv1\bmod3$. Also $3x$ reduces to the argument at $i\bmod3^n$ in level $n$. Thus the zero-eigenvalue identity sums each column of three to the negative lower entry. Folding modulo $\omega_{n+1}$ repeats the lower block three times, which gives the displayed trace.

## Primitive evaluation by integral division

Take a complete Hausdorff linearly topologized domain $S$ with continuous coefficient map $\mathbf Z_3\to S$ and $\zeta\in S$ of exact order $3^n$, $n>0$. The element $t=\zeta-1$ satisfies $t^{3^n}\in3S$ by reduction modulo three. For each open ideal of $S$, continuity places a power of three inside it. Thus evaluation at $t$ converges and is a ring map, as is seen by truncating modulo each open ideal. The coefficient map is injective because any nonzero kernel would force $3=0$ in the domain, contradicting the root order.

Put $p=\phi_n=T^a+3U$ with $a=2\cdot3^{n-1}$ and $\deg U<a$. Then $p(t)=0$ by exact order. For $H_0=H\in A$, split
$$
 H_i=R_i+T^a C_i,\qquad \deg R_i<a,\qquad H_{i+1}=UC_i.
$$
Substituting $T^a=p-3U$ and iterating gives the convergent division identity
$$
 H=\sum_{i\ge0}(-3)^iR_i+p\sum_{i\ge0}(-3)^i C_i .
$$
The first sum is a polynomial of degree below $a$. Over $\mathbf Q_3$, $p$ is irreducible. Indeed in any monic factorization the minimum coefficient valuations add, by reduction modulo three after scaling each factor to minimum valuation zero. As both minima are nonpositive and sum to zero, both factors are integral. Reduction then makes each positive-degree factor a power of $T$ modulo three, contradicting $p(0)=3$. Since $\mathbf Q_3$ embeds into the fraction field of $S$, the remainder vanishes at $t$ only if it is zero. This proves $H(t)=0\iff p\mid H$. The argument is independent of the [Lean kernel recursion](../../cyclotomic/interpolationformal/Interpolation.lean).

At a primitive root $B_n(t)\ne0$, since every factor has lower root order. Apply the reconstruction to obtain
$$
 B_n(t)F_{n\bmod2}(t)=\epsilon_n\Theta_n(t).
$$
The expression uses $T$ as the variable in all three series. In a polynomial row written in $Y$, the argument is $\zeta$ instead. The cross product makes sense in $S$ without assuming that $B_n(t)$ is a unit.

For uniqueness, one root per level on **any unbounded subsequence of each parity** suffices. If the corresponding difference $H$ vanishes there, each such $\phi_n$ divides $H$. Modulo three the powers $T^{2\cdot3^{n-1}}$ then divide $\overline H$, so $H=3H_1$. The same vanishing holds for $H_1$ by cancellation of three in $S$. Iteration gives $H=0$. This argument requires neither a choice of compatible roots nor an integral Chinese remainder assertion.

**Two failed converses.** Without trace, take $\Theta_1=\phi_1$ and every other row zero. All primitive values agree with the zero pair, but at $n=1$ trace would require $\omega_2\mid\phi_2\phi_1$, impossible by the constant term. With trace, a finite cutoff still leaves freedom. The plus series $T\phi_1\phi_3$ and zero have identical odd rows through level three and different primitive values at level five. The minus series can stay zero throughout.

## Replay

From the repository root, using Python 3.10+ with assertions enabled, run

~~~sh
python3 -B research/manuscript/proofs/review.py | diff -u research/manuscript/proofs/replay.txt -
~~~

[review.py](review.py) uses the standard library and no project code. It checks [58,621 precision columns](replay.txt) for every nonempty subset of levels 1 through 5, degrees $0\le r\le60$ and $0\le i\le r$. It computes one integral scaled inverse column per product and tests every displacement at the claimed precision and one trit less. For $E_{34}$ it takes level zero as zero and the 9,840 archived entries at levels 1–8 as inputs. Sparse division in $Y$ of only the last two rows recovers all lower rows and their primitive projections. Separate moment calculations compare both quadratic representatives. Eighteen synthetic pairs through level six test both parities, including nonzero augmentations. The finite primitive checks use exact polynomial reduction, without evaluating any infinite sums. They share the archived row data with the manuscript.
