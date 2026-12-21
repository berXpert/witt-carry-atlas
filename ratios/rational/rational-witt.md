# Every rational ratio from ternary Witt words

**Constructive argument with a finite certificate · December 19, 2026**

**[Verified in Lean](../../lean/STATUS.md#milestone-103-results).** The proof combines the [block and finishing rules](../../lean/STATUS.md#milestone-101-results), [abstract central reachability](../../lean/STATUS.md#milestone-102-results) and [genuine word realization](../../lean/WittCarryAtlas/Ratios/Realization.lean). Lean uses [cycle-free descent](descent.md) in place of the historical orbit argument in sections 3–5. The implementation and its test results are independent of the formal theorem.

**Statement.** Use ordinary 3-typical Witt addition over $\mathbb F_3[t]$ with $t$ formal. Read an interior word $w$ from low to high coordinate index. Let $U(w)$ be the last coordinate of $(1,w,0)+[t]$, and set

$$
d(w)=\operatorname{ord}_t U(w),\quad
e(w)=\operatorname{ord}_t(U(w0)-U(w)),\quad r(w)=e(w)/d(w).
$$

For every rational $r\ge1$ there is a finite word $w$ over $\{0,1,2\}$ with $r(w)=r$. The statement allows trailing zeros in $w$. The construction for $1\le r<3$ ends in a nonzero digit. This statement concerns oriented ratios of orders. It makes no claim that all integers occur as first orders or that every ratio is a persistent family.

## 1. Small examples and the role of 3

| Target | Interior | $d$ | $e$ |
|---|---|---:|---:|
| $4/3$ | 12011 | 18 | 24 |
| $5/3$ | 11011 | 18 | 30 |
| $6/5$ | 11 | 5 | 6 |
| $9/5$ | 1101 | 10 | 18 |
| $8/7$ | 10220011 | 63 | 72 |
| $9/7$ | 1212 | 14 | 18 |

These pairs are computed directly from the Witt ghost equations in direct.cpp. The general algorithm can return longer words for the same ratios.

The useful coordinate is $x=3r$ in a central interval. This immediately clears the denominator for thirds. The inverse affine steps below multiply by 3 and a power of 2 before an integer translation. They remove powers of 3 and eventually powers of 2 from the denominator. A reduced factor of 5 or 7 survives those steps. The reciprocal operation exchanges the roles of numerator and denominator, and is the essential extra freedom.

For example, the target $7/5$ starts with $x=21/5$. Working backward gives $21/5\to23/5\to29/5\to28/5$. The affine inverse fixes $28/5$. A way out is

$$
\frac{28}{5}\xrightarrow{R}\frac{135}{28}
\to\frac{69}{14}\to\frac{39}{7}\to\frac{38}{7}\to\frac{32}{7}
\xrightarrow{R}\frac{189}{32}.
$$

Here $R(x)=27/x$. The denominator actually grows in the middle. What matters is that the last denominator is a power of two. The program solves this path and replays the blocks forward to produce an exact 115-digit example for $7/5$.

## 2. The block operations used in the proof

The carry calculations are supplied in dyadic-witt.md, sections 3, 5 and 6, with the two supporting notes witt-density.md and witt-647.md. I summarize the interface here to distinguish the arithmetic proof below from the carry part.

Begin with 121, $(d,e)=(6,12)$, so $x=3e/d=6$. For $k\ge1$ define $M=2^k d$, $\tau=8(M-d)+3e$, $\lambda=10M+\tau$. At this seed and the resulting certified interior states the following laws apply.

| Operation | Digits appended | New $(d,e)$ |
|---|---|---|
| $F_k$ | $0(10)^k1101011$ | $(54M,12\tau)$ |
| $G_k$ | $0(10)^k110101$ | $(4\tau,54M)$ |
| $E_k$ | $0(10)^k1222011$ | $(54M,6\lambda)$ |
| $D_k$ | $0(10)^k122201$ | $(2\lambda,54M)$ |

Use $G_k$ only when $4\tau>27M$. The operations preserve the row conditions of the carry proof and give $4<x<6$. Digits are concatenated, with no conversion between ordinary and balanced ternary.

The affine outputs on input $y=3e/d$ are
$$
F_k(y)=\frac{16}{3}+\frac{y-8}{3\cdot2^{k-1}},
\qquad
E_k(y)=6+\frac{y-8}{3\cdot2^k}.
$$
Changing the last block between $F_k,G_k$ or $E_k,D_k$ sends its output $x$ to $R(x)=27/x$. This is legal for $9/2<x<6$. Both outputs are then in that interval and the condition for $G_k$ holds whenever needed. Every such constructed state has a last block, since the seed has $x=6$. Applying $R$ twice just restores the original block.

## 3. Reducing a rational to the seed

We first prove reachability of every rational $x\in(4,6]$. Work backward from the requested $x$. Stop at 6. At $16/3$ use $R$ to reach $81/16$, which is dyadic and reduces to 6. Otherwise put

$$
c=\begin{cases}16&3x<16,\\18&3x>16,\end{cases}
\qquad \delta=c-3x .
$$

Choose the least $h\ge0$ such that $2^h\delta\ge2$, and let
$$
T(x)=8-2^h\delta.
$$
Then $2\le2^h\delta<4$ and $4<T(x)\le6$. This is the inverse of $F_{h+1}$ when $c=16$ and $E_h$ when $c=18$. In the latter case $h\ge1$.

For a positive integer $v$, let $C(v)$ denote the result of removing all factors 2 and 3. Use strong induction on $C(b)$ for reduced $x=a/b$. An affine inverse step replaces the denominator by $b/\gcd(b,3\cdot2^h)$. The value $C(b)$ is unchanged. The step $h=0$ can occur only in the first branch, where $T(x)-4=3(x-4)$. Thus it cannot repeat indefinitely. If no endpoint intervenes, after finitely many steps the denominator is coprime to 6. For $C(b)=1$ this leaves only 5 or 6, and $T(5)=6$.

For larger $C(b)$ the affine orbit with fixed denominator must eventually repeat. If a cycle contains a point $x=a/b>9/2$ with $C(a)<b$, the reciprocal step gives $27b/a$. Its denominator after removing factors of 2 and 3 is $C(a)<b$. This is a strict descent. The remaining question is whether every cycle without this immediate exit can be left.

## 4. What a remaining cycle must look like

In this section $b$ is coprime to 6, and the numerator update is exactly
$$
a'=8b-2^h(cb-3a).
$$
Every cycle contains a positive $h$. Once that happens the numerator is even. At the next positive $h$ it is divisible by 4, and both divisibility properties persist as appropriate. Thus every numerator on a cycle is divisible by 4.

If a numerator is divisible by 8 at a point with $x>9/2$, then $C(a)\le a/8< b$, giving an immediate exit. If $x\le9/2$, then $h=0$ and $a'=3a-8b$ is still divisible by 8. The expansion away from 4 eventually gives $x>9/2$. So every cycle lacking an immediate exit must have $a\equiv4\pmod8$ at every point.

In the first branch $h\ge1$ would make $a'$ divisible by 8. In the second branch $h\ge2$ would do the same. This leaves precisely two possible inverse steps, denoted by the letters $F,E$ in the certificate.

| Letter | Step to the next point | Recovering the current point from the next $y$ |
|---|---|---|
| $F$ | $3x-8$ | $(y+8)/3$ |
| $E$ | $6x-28$ | $(y+28)/6$ |

There must be an $E$. The maximum $m$ on the cycle cannot have letter $F$ since then the next point is larger. Hence $m\le(m+28)/6$, giving $m\le28/5$. Every point lies in $[4,28/5]$. These bounds reduce the remaining issue to a finite certificate.

## 5. Verifying an exit from every remaining cycle

Read a string of 16 letters from a cycle starting at any $E$, wrapping around when necessary. There are $2^{15}=32768$ possible strings even if we allow all choices at the other positions. Each contains at least one of 52 patterns in exits.csv, as checked exhaustively by verify_certificate.py. Here a pattern is a contiguous substring. The exit begins at the position of that substring.

For a pattern $w$, apply the right-hand column of the previous table, from the last letter of $w$ to the first, to the endpoints of $[4,28/5]$. The resulting closed interval contains every possible $x=a/b$ beginning that pattern. Its first letter is $E$, so $R$ is permitted. After this swap and the listed affine inverse steps, the current coordinate has the form
$$
z=(A+Bx)/x=(Ab+Ba)/a.
$$
Initially $(A,B)=(27,0)$. An inverse step with $t=2^h$ updates these to $(3tA,\,8-tc+3tB)$. The verifier checks at both endpoints the branch inequalities and $2\le t(c-3z)<4$ for each step. After multiplying by $x>0$ they are linear inequalities, so they hold throughout the interval.

The certificate gives a divisor $D$ equal to 32 or 64. The verifier checks three facts.

1. $9/2<z<6$, so another reciprocal is allowed.
2. $0<A+Bx<D$ on the interval.
3. $Ab+Ba$ is divisible by $D$ for all $a\equiv4\pmod8$ and odd $b$. This is checked over all allowed residues modulo $D$.

After the second reciprocal the result is $27a/(Ab+Ba)$. Removing factors of 2 and 3 from the reduced denominator leaves a number at most $(Ab+Ba)/D<b$. This is the required strict descent.

For example, pattern EEEEE uses inverse steps $F_2,F_2,E_1,E_1$ between swaps. It has $(A,B,D)=(34992,-6244,32)$. Indeed $34992b-6244a$ is divisible by 32 when $a\equiv4\pmod8$ and $b$ is odd. The endpoint checks put it strictly between 0 and $32b$.

This proves the induction. The 16-letter check is a bound on a local pattern that must occur inside any remaining cycle. It does not bound the cycle length, denominator, or requested word length. The certificate generator is optional for checking the proof. The separate verifier imports no search code and uses integer cross-products only.

## 6. Returning to all ratios $r\ge1$

The preceding argument supplies a certified word for every rational $q$ strictly between $4/3$ and 2, and the seed for 2. Use the finishing laws in dyadic-witt.md. All comparisons in those laws concern sizes of orders, with no assumption about the prime factors of their ratio.

* For 1 use 1011. For $1<r<4/3$ construct $q=2/r$ and append 011, which gives $2/q$. At $4/3$ use 12011.
* For $4/3<r\le2$ use $x=3r$ directly.
* For $2<r<3$ construct $q=2r/3$ and append 0111, which gives $3q/2$.
* For $r\ge3$ put $h=\lfloor(r-3)/2\rfloor$ and $s=r-2h$, so $3\le s<5$. At $s=3$ use 1 followed by $h+1$ zeros. At $s=4$ use 12011 followed by $h+2$ zeros. For $4<s<5$ construct $q=s/3$. For $3<s<4$ construct $q=6/s$ and append 011 to obtain $s/3$. In these last two cases append $h+2$ zeros. The first two row conditions hold and $1<s/3<5/3$, so the result is $3(s/3)+2h=r$.

The [formal proof](../../lean/WittCarryAtlas/Ratios/UpperRange.lean) also applies these endings to handle the upper range. In the implementation a reciprocal can equivalently be applied as a change of the last block, so some paths use the reciprocal of the intermediate $q$ before choosing the last block.

## 7. Reproducing the checks

The constructor and the certificate verifier need only Python 3.10 or later. Run with assertions on.

~~~sh
python witt.py 4/3 7/5 8/7 1016/647
python verify_certificate.py
python sample.py
~~~

The file examples.csv gives 48 examples with reduced denominator 3, 5 or 7 between 1 and 5. Read the word and order columns as text in spreadsheet software. The grid checks cover 12,177 distinct reduced rationals in $[1,5]$ with denominator at most 100, by exact block arithmetic. They illustrate the construction. The descent proof supplies the general argument.

For all checks install SymPy and use GNU C++17 with GMP, then run the following inside the extracted bundle.

~~~sh
sh run.sh
~~~

This also regenerates the certificate, runs the weighted carry checks and uses the direct ghost equations on the earlier 133 short cases plus the selected small examples. Some examples overlap. The full polynomials for large outputs are not expanded. The script checks the finite arithmetic steps, not every line of the mathematical proof. The supporting notes explain the earlier carry derivations. Their unrelated search and plotting programs are outside this bundle.
