# 10.2 handoff · Denominator descent without cycles

[Original construction](rational-witt.md) · [Unchanged certificate](exits.csv) · [Independent checks](descent.py)

**[Verified in Lean through 10.2](../../lean/STATUS.md#milestone-102-results).** The arithmetic theorem gives finite programs under the three closure rules. The [10.3 interpreter](../../lean/WittCarryAtlas/Ratios/Interpret.lean) realizes these programs by actual Witt words. The [bounded path proof](../../lean/WittCarryAtlas/Ratios/Termination.lean) gives the stronger odd-base allowance $10b+34$ at exponent zero. The allowance counts moves along a successful path, excluding the cost of finding it.

This arithmetic argument uses $x=3e/d$ and the block interface of 10.1. It avoids eventual periodicity, reduced fractions and stripping factors of three. The original exhaustive verifier remains available as a cross-check.

## 1. The predicate to prove

Let $P(x)$ say there is a finite legal block program from the specific seed 121 (value 6) to $x\in(4,6]$. For the arithmetic proof it suffices to take any predicate with three closure rules.

* $P(6)$.
* $P(y)$ implies $P(F_k(y))$ and $P(E_k(y))$ for $4<y\le6$, $k\ge1$, using the formulas in [section 2](rational-witt.md#2-the-block-operations-used-in-the-proof).
* For $9/2<x<6$, $P(27/x)$ implies $P(x)$.

For legal programs the last rule **replaces the final block**. The value is interior, so a program for $27/x$ has a last block. Toggle $F_k\leftrightarrow G_k$ or $E_k\leftrightarrow D_k$. Both values are in $(9/2,6)$, so the F member of an F/G pair meets the strict guard. This argument requires the program with its final block retained. It makes no assertion about arbitrary words of ratio two.

Call $x$ bad if $P(x)$ fails on the interval. Every legal backward step preserves badness. For $x\ne6,16/3$ set $c=16$ if $3x<16$ and $18$ otherwise. Pick $h$ with

$$
 2\le 2^h(c-3x)<4,\qquad y=8-2^h(c-3x).
$$

Take the first crossing of 2, using $0<c-3x<4$. The exponent is positive in the second branch. The backward step to $y$ inverts $F_{h+1}$ or $E_h$ respectively. If $h=0$, then $y=3x-8>x$. If $h>0$, then $x>14/3>9/2$.

At $16/3$ switch to $81/16$, then follow

$$
 81/16\ \xrightarrow{F_3^{-1}}\ 19/4\
 \xrightarrow{F_2^{-1}}\ 9/2\
 \xrightarrow{F_1^{-1}}\ 11/2\
 \xrightarrow{E_1^{-1}}\ 5\
 \xrightarrow{F_2^{-1}}\ 6.
$$

At $9/2$ use the indicated affine step. A reciprocal there would be illegal.

## 2. Keep only powers of two outside the induction variable

Prove by strong induction on positive $b$ that for **every** $i\ge0$ and positive $a$,

$$
 4<\frac{a}{b2^i}\le6\quad\Longrightarrow\quad P\left(\frac{a}{b2^i}\right).
$$

Keep the supplied denominator even when numerator and denominator share a factor. Even $b$ reduces to $(b/2,i+1)$ by the outer hypothesis. For odd $b$ use inner induction on $i$. If $i>0$ and there is a bad input, take the largest bad numerator at that fixed denominator. At $h=0$ its successor is larger at the same denominator. At $h>0$ the successor can be written with denominator $b2^{i-1}$, even when $h>i$. Both alternatives are impossible.

It remains to prove $i=0$ for odd $b$. Keep the denominator fixed on all affine steps by writing

$$
 a'=8b-2^h(cb-3a).
$$

No cancellation is performed. In particular $3\mid b$ causes no problem.

## 3. Four maxima replace orbit analysis

For $t=1,2,4,8$ let $S_t$ be the bad numerators at denominator $b$ divisible by $t$. If nonempty, its maximum cannot have $h=0$ because $3a-8b$ is larger and still divisible by $t$. In particular the maximum has $x>9/2$.

1. $S_8$ is empty. Otherwise switch at its maximum. The new value $27b/a$ has denominator $(a/8)2^3$ with $0<a/8<b$, so outer induction applies.
2. If $S_1$ is nonempty then so is $S_2$, by the positive-$h$ step from its maximum. If $S_2$ is nonempty so is $S_4$, since both $c$ and that maximum are even.
3. Every member of $S_4$ is $4\bmod8$. In branch 16, $h\ge1$ would give $8\mid a'$. In branch 18, $h\ge2$ would also give $8\mid a'$. Thus the only possible steps are $F:y=3x-8$ and $E:y=6x-28$. Both stay in $S_4$.
4. The maximum $m$ of the values in $S_4$ has letter E. Consequently $6m-28\le m$, giving $m\le28/5$. Every value in $S_4$ lies in $(4,28/5]$.

Start at this maximum and take 16 steps. The itinerary begins with E. The covering lemma supplies a pattern somewhere in it. Use the numerator at the **start of that occurrence**, which can be later than the initial maximum. The value at the end of the occurrence is still in the interval, so inverting the pattern bounds its start by the certificate endpoints.

## 4. The certificate closes the induction

Use the interval and route checks from [section 5](rational-witt.md#5-verifying-an-exit-from-every-remaining-cycle). Each intermediate inequality becomes affine after multiplication by the positive starting $x$. For the numerator $a$ at the pattern start, after the first switch and the listed inverse steps the value is $z=N/a$ where $N=Ab+Ba$. The checks certify $9/2<z<6$ and $0<N<Db$, with $D=32$ or $64$.

The modular condition for arbitrary $a\equiv4\bmod8$ and odd $b$ is exactly

$$
 \boxed{D\mid A+4B\qquad\text{and}\qquad D\mid 8B.}
$$

Necessity follows using $(a,b)=(4,1),(12,1)$ in the unrestricted residue test. Sufficiency follows because $8\mid a-4b$ and

$$
 Ab+Ba=(A+4B)b+B(a-4b).
$$

Use signed integers since $B$ can be negative. Convert only after proving positivity. The final switch gives $27a/N$ with supplied denominator

$$
 N=(N/D)2^j,\qquad j=5\text{ or }6,\qquad 0<N/D<b.
$$

The outer induction applies, contradicting badness. This proves the central interval claim. The argument proves existence of a finite program independently of any particular search loop.

## 5. Two small kernel checks

* **Rows.** Recompute $A,B$ and the endpoint inequalities, then use two integer divisibilities per row. There are 48 rows with $D=32$ and four with $D=64$. This changes 4,096 residue instances into 104 divisibilities.
* **Coverage.** Start with prefix E and 15 remaining letters. Accept if a certified pattern is a suffix of the current prefix. Otherwise reject at zero remaining depth, or require both child checks. Prove soundness by induction on remaining depth. A successful leaf supplies an occurrence in every completion. A successful split handles the next letter by cases. The current table yields 108 leaves and 215 nodes covering all 32,768 strings. All 52 rows are used. The length-15 prefix EFFFFEFEEFFEFFF has no hit, so 16 is sharp for this table on unrestricted E-start strings.

Keep row validity separate from tree coverage and connect each leaf to its row. A count of completions alone would not prove coverage.

## 6. Termination for a program-producing version

The maxima proof suffices for a proposition about finite programs. If an executable constructor is desired, the following alternative supplies bounded segments. At positive exponent $i$, take zero-exponent affine steps ($h=0$) while legal until an endpoint or $h>0$. There are fewer than $2b2^i$ such strictly increasing numerators. A positive step reduces $i$ by one using the supplied denominator as in Section 2. At even $b$ halve $b$ first.

At odd $b$ and $i=0$ the following search either reaches an endpoint or supplies a smaller base. Keep the recorded prefix so that a certificate can branch from an earlier point.

* Whenever $8\mid a$, take the first legal switch. While $x\le9/2$, only $h=0$ is possible, preserving divisibility by eight and strictly increasing the numerator.
* Otherwise reach $4\mid a$ with at most two positive-$h$ steps interspersed with increasing $h=0$ steps. Each positive step gains at least one factor of two until four divides the numerator. Handle endpoints and the eight case whenever encountered.
* From $a\equiv4\bmod8$, a step outside F and E immediately gives a multiple of eight. If $x>28/5$, then F is impossible and each E strictly increases $x$ while keeping it above $28/5$. This phase must end at an endpoint or the eight case.
* Within the interval, skip initial F steps, which strictly increase the numerator. From the first E inspect up to 16 letters. If a step leaves the interval, handle the high case above. Otherwise the covering tree supplies an occurrence, from whose start the exit uses at most 14 affine steps and two switches.

Every increasing phase uses at most $2b$ steps since $4b<a\le6b$. There are at most two such phases before gaining four, one initial F phase, one high phase and one eight phase. Allowing the two positive steps, 16 inspected letters, an out-of-class step, a switch and the exit, $12b+64$ is a conservative local budget to reach a smaller base or an endpoint. Inspecting a branch can cost more than the length of the returned program. Outer recursion decreases $b$ even if the next dyadic exponent grows. This is a termination argument for this proposed search. It makes no assertion about the running time of the existing Python constructor.

## Reproduction

Run both scripts from this directory with assertions enabled.

~~~sh
python3 verify_certificate.py
python3 descent.py
~~~

The new script checks the same 52 rows using exact rational endpoints, verifies the two congruences and prefix coverage, and checks the exceptional path. Its separate finite experiment tests one segment for each of the 65,792 unreduced inputs $4b<a\le6b$ with $1\le b\le256$. Of these, 33,024 halve the even base, 1,032 reach an endpoint, 31,431 take the eight exit and 305 use a certified pattern. This experiment does not run a complete constructor or verify the universal proof in Lean.
