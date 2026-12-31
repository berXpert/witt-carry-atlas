# Repetition arithmetic and tensor geometry in the Witt Carry Atlas

[Chapter 20](../README.md) · [Current checks and coverage](../CHECKS.md) · Historical research note

31 December 2026 · Research arguments and reproducible finite checks. No Lean verification. The earlier notes supplied with this chapter give the residual and coefficient lemmas used here.

**Central result.** At a cut between 9 and 10 four-digit blocks the coefficient of index 9 has rank 18, while the test of vanishing through index 9 has rank 19,683. Both use the same arithmetic evolution. Sections 2–4 give the two-count laws, the prime criterion and the general ranks. Sections 5–8 cover the remaining gold, two exceptional primes, the factors of 35 and the three-zero search.

## 1. The experiment

Append digits low first, preserving zeros. Start with 00, append 1, any word in the four letters below, then 1 and two resetting zeros. The word over this four-letter alphabet is read left to right. The first two zeros can be replaced by three. Measure the order at any one of the three places $0,-1,1$ relative to its own seed order. A strict scale must agree simultaneously at all places and all specified seeds at each digit. The tensor calculations below use cuts between complete four-digit letters. They concern the response of the scaling experiment, a different tensor from that of all monomial coefficients of a fixed seed.

The earlier coefficient lemma in Witt-primes.md associates a column $P=(P_1,P_2)^T$ over $\mathbb F_3[z]$, initially $(1,0)^T$. At the beginning of a letter the sign state is 1. A pair $a,c$ changes it to $b=β-a$ and multiplies the column on the left by $I+z(1,b)^T(a-cb^2,cb)$. The four choices below have the same two successive states 2 and 1. No intermediate pair has an undecided first stop. Direct multiplication gives

$$
\begin{aligned}
A=2111 &: \begin{pmatrix}1+z-z^2&z^2\\-z-z^2&1-z+z^2\end{pmatrix}, &
B=2112 &: \begin{pmatrix}1&z\\z&1\end{pmatrix},\\
C=2211 &: \begin{pmatrix}1&-z-z^2\\0&1-z^2\end{pmatrix}, &
D=2212 &: \begin{pmatrix}1-z&0\\-z&1+z\end{pmatrix}.
\end{aligned}
$$

Letters in the written word act in reading order, so AB has matrix $M_BM_A$. All determinants are $1-z^2$. For $L$ letters the order just before the final sign is $2·9^L$ in seed units. If $j=\operatorname{ord}_z P_2$ is finite, the final sign gives
$$
\boxed{S=9^L(5-3^{-j})=3^{2L-j}(5·3^j-1).}
$$
This follows from the earlier relative order $2+(1-3^{-j})/2$. The length bound $j≤2L$ follows from matrix degrees. The reset proof in Witt-primes.md applies because the order in half-units is between $14/3$ and 5, with 5 excluded. If $P_2=0$ the final order is at least $5·9^L$, possibly different across places. We never assign an exact factor merely from this zero.

## 2. Two independent repetition counts

Let $Q(n)=3^{v_3(n)}$ for nonzero integers and $Q(0)=+∞$. Here $u,t$ are positive.

### A simple interaction

For $B^tD^u$ and $D^uB^t$ the exact index is
$$
j=\min\{Q(t-u), Q(t)+Q(u)\}.
$$
Indeed write each matrix as $I+zJ$, with $J^2=I$. Put $a_n=((1+z)^n+(1-z)^n)/2$ and $b_n=((1+z)^n-(1-z)^n)/2$. Then $a_n$ is a unit, $b_n$ has order $Q(n)$ by Frobenius, and the nth power is $a_nI+b_nJ$. The lower-left entry of the product is
$$
b_t a_u-a_t b_u\;\pm b_t b_u.
$$
The difference has order $Q(t-u)$ by factoring $(1-z^2)^{\min(t,u)}$. The other order is even and the first is odd or infinite. Thus they cannot cancel. The same reasoning covers a single nonzero count.

### An order-sensitive interaction

For $A^uB^t$, define
$$
k=\max\{\min(Q(t),Q(u+t)),\min(Q(t-1),Q(u+t+1))\}.
$$
Then
$$
\boxed{j=k+\mathbf1_{3k\mid u+2t}.}
$$
For $B^tA^u$ use the formula at $(-u,-t)$.

To see this, the matrix for A is also $I+zJ$ with $J^2=I$, now with entries depending on $z$. Change variable to $w=(1+z)/(1-z)$, where $w-1$ has order one. Substituting the two power formulas, the lower-left entry up to a unit is $1+w-w^t-w^{1+u+t}$. Reversing gives the negative of the same expression evaluated at negated counts, times a unit. The integer $k$ is the largest power of 3 for which the exponents on the two sides can be matched as multisets modulo $k$. At $k≥3$ reorder the two negative terms as $w^{kr}$ and $w^{1+ks}$. At least one of $r,s$ is nonzero modulo 3. Expanding at $w=1$ gives order $k$ unless $r+s=0$ modulo 3, in which case order $k+1$ follows from the factor $w$ and $2k>k+1$. Since $k(r+s)=u+2t$, this is the formula. For $k=1$ the first derivative gives order one unless $3\mid u+2t$. In that exception the unmatched residues must both be 2, and the quadratic coefficient is nonzero. This proof also works for the negative exponents in the reversed word.

The formulas were compared with 12,100 exact polynomial products covering counts 1 through 55 and the four written orders. The direct ghost table p10 independently gives $S(AB)=402$, $S(BA)=396$, and $S(BD)=S(DB)=396$, using three initial zeros.

## 3. Every positive coefficient index occurs

Work modulo $z^{m+1}$ for finite $m$. The matrices are invertible in this finite ring, so each inverse can be replaced by a positive power. The degree-one coefficients of $M_A-I,M_B-I,M_C-I$ span all traceless two-by-two matrices over $\mathbb F_3$ (the diagonal direction and both off-diagonal units are obtained immediately). Products add leading coefficients. The commutator of $I+z^rX+O(z^{r+1})$ and $I+zY+O(z^2)$ has coefficient $[X,Y]$ in degree $r+1$ and no earlier positive terms. The traceless matrices are spanned by their brackets since $[E_{12},E_{21}]=\mathrm{diag}(1,-1)$ and 2 is a unit. Induction realizes any traceless leading coefficient at every degree through $m$. The argument concerns the finite truncation at hand. It needs no exact inverse word over the polynomial ring.

Taking $E_{21}$ in degree $j=m$ proves the claim. More generally the projective coordinate $P_2/P_1$ can be prescribed arbitrarily in $z\mathbb F_3[z]/(z^{m+1})$ by fixing successive coefficients with these corrections. The denominator has constant term 1. The same construction gives all slopes $-R_1/R_2$ of suffix rows $R=e_2^TM$ since matrices with bottom-left corrections can likewise adjust a row. Prefix words can be padded to a common length with initial C letters, which fix $e_1$. Suffix words can be padded with trailing C letters, which multiply $e_2^T$ by a unit.

**Prime spectrum within the finite-index family.** Apart from 3 the prime divisors are exactly those dividing $5·3^j-1$ for some positive integer $j$. For primes other than 3 and 5 this means that 5 belongs to the cyclic subgroup generated by 3 in the nonzero residues. For example 11 occurs at index 2, 67 at 3, and 101 at 4. The prime 13 is absent here because the powers of 3 modulo 13 cycle through 3,9,1. The prime 5 is absent here but is already achieved separately by block 1100. No exclusion from this family proves a global exclusion. The result concerns factors, not isolated prime multipliers.

## 4. Arithmetic Tensor Geometry

The tensor has one four-valued site per letter and a scalar output in $\mathbb F_3$. Its cut rank is the rank over this field of the matrix of outputs for all prefixes and suffixes of fixed lengths. The column state has two polynomial entries. This width over a polynomial ring need not equal the cut rank after reading a scalar.

### Reading one coefficient has rank exactly 2m

For $m≥1$, read $[z^m]P_2$. If each side of the cut has at least $m$ letters, the rank is **exactly $2m$**. With $R=e_2^TM_{\rm suffix}$, the pairing is $[z^m](R_1P_1+R_2P_2)$. Only the coefficients of $P_1$ at 0 through $m-1$ and of $P_2$ at 1 through $m$ enter. The dual row coefficients pair by reversal. This gives the upper bound.

For equality, take linear combinations of words with one or more sites replaced by a matrix difference. The leading matrices of $M_B-M_C$ and $M_D-M_C$ are
$$
U=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
V=\begin{pmatrix}-1&1\\-1&1\end{pmatrix}.
$$
The columns $Ue_1,Ve_1$ are independent, and so are the rows $e_2^TU,e_2^TV$. Since U is invertible, $j$ differences give two independent leading directions in degree $j$ by using the choice U or V next to the boundary vector and U elsewhere. Pad unused sites with a fixed letter, which has constant term I. Together with the constant direction these span the entire projected space by triangularity, with one surviving direction in degree $m$. Thus both sides span the required spaces and the pairing has full rank.

### Testing cancellation has rank exactly 3 to the power m

Read 1 if $P_2=0$ modulo $z^{m+1}$ and 0 otherwise. This is an actual order threshold at the final digit, namely an order strictly above $9^L(5-3^{-m})$ in seed units. It is measurable at a single place even when the exact scale is unresolved. It asks a different question from the infinite strict survival decision.

The output is equality of the prefix and suffix slopes in section 3. Only $3^m$ slopes are possible, and for sufficiently long fixed sides all occur. The cut matrix therefore contains a permutation of the identity of size $3^m$ and has no greater rank. Exactly $3^m$ distinguishable prefix states are also necessary at this cut for deterministic exact prediction. This is $m$ trits of state information. The linear bond dimension is $3^m$.

As a check, reach.py uses breadth-first search with the exact projective action and inverse action, truncated at the specified order. At $m=9$ all 19,683 slopes occur by length 9 on the left and 10 on the right. Thus the very same 19-site input tensor admits two readouts with cut ranks **18 and 19,683** across its 9|10 cut. These counts do not require materializing the full tensor. The searches through $m=9$ are finite results. The argument above gives existence at all $m$ without claiming these short lengths always suffice.

### A count-ordering experiment

Encode $t,u$ separately in $n$ ternary digits, including zero. Ask if the index for B and D is even, declaring the all-zero pair false. The formula shows that this happens exactly when the two counts have the same first nonzero digit in the same low-first position. Grouped by count, the cut matrix consists of $2n$ nonempty all-ones diagonal blocks and a zero row/column class. Its rank is $2n$. Reading the two digits together at each position needs only the states waiting, matched and failed. The linear cut rank between pairs is 2 at every interior cut, with the failed row zero. Interleaving individual digits gives rank at most 4 inside a pair. These ranks concern a different input encoding from the four-letter tensor.

## 5. Extending the arithmetic memory by one boundary layer

The earlier rule tracks relative exponents $r_i=(1-3^{-i})/2$, which approach $1/2$ from below. The endpoint $1/2$ is the next place an order can be decided. The correction at that endpoint varies with the Witt coordinate, even while the interior polynomial is common. This is why simply extending the previous two-entry series by an extra common coefficient is unreliable.

Here is the refinement used in boundary.py. The signs are identified with $±1$ in $\mathbb F_3$. Write $Q=3^h$. In the notation of Witt-primes.md, the extra scalar terms are
$$
D_{s,2h}(X)=-sX^{2Q}+\epsilon_h X^{3Q}+o(3Q),\qquad
D_{s,2h+1}(X)=sX^{4Q}+X^{5Q}+o(5Q),
$$
where $\epsilon_0=\epsilon_1=0$ and $\epsilon_h=1$ for $h≥2$. Here $o(a)$ means terms strictly above order $a$ in X units. For the even endpoint use the normalized ghost product at $k=3Q$, $h≥2$. In the first product the factors indexed by $Q,2Q$ multiply to $1-3Q/2+Q^2/2$. Those of exact index valuation $h-1$ have a combined linear contribution zero modulo $3^{h+2}$ since the units among 1 through 8 have reciprocal sum zero modulo 3. The remaining factors are 1 at this precision, and the second product is 1 at this precision by the same pairing. Dividing the difference by $3Q$ leaves $-1/2=1$ in the field. At the odd endpoint $k=5Q$ with $h≥1$ only index $3Q$ contributes at valuation $h$ in the product difference, giving $-1/5=1$. Earlier lifted powers start later in both cases. The small indices follow by direct expansion (scalar.py and endpoint.py in the earlier study).

At the Z inputs used for the refinement, let $X$ be the first coordinate. The odd coordinates have leading expansion $j X^{3Q}+o(3Q)$ for $j=0,1,-1$ and the positive even coordinates have order strictly above $5Q$. In the old plus case a zero on Z has $j=0$. The other plus cases reached by G followed by zero have $j=0$ for $m<6$, or $j=-1$ for the non-late $m=6$ case. The latter receives its own label in the new code. A zero out of T has $j=1$. The initial 0 after each of the four seeds has $j=1$ as well. In fact the even leading terms of the four seeds are powers of the first leading term. For seeds produced from 110 or 220 at the places with a final dominant scalar sign this follows by strict dominance of the scalar even terms. For 1101 and 1102 at 1 use the two-step shift twice from the coherent even leading terms of the initial residual in Witt-memory.md. The bounds there give strict dominance at the shifted even positions. The positive even bounds after 0 are at least $5.4Q$. Other, weaker states keep the earlier transitions only.

After the first sign $s$, put $Y=-sX^2$, $T=X$, $ζ=-s$. At successive pairs replace $Y,T$ by $Y^3,T^3$, so $Y=ζT^2$. In a perfect closure take the $Q$-th root of each coordinate pair, writing them as $A_h, β A_h^2+E_h$. Through relative precision $1/2$ write
$$
A_h/Y=1+C+c_h T+o(1/2),\qquad E_h/Y^2=D+d_h T+o(1/2).
$$
Here the unit of order is Y, and $C,D$ are the common interior sums encoded by $P=(1+C,D)^T$ under the exponent convention in Witt-primes.md. The scalar expansion gives
$$
c_h=-s(j+\epsilon_h),\qquad d_h=1-j-\epsilon_h.
$$
The three slots $h=0,1,≥2$ suffice. The last slot is a constant tail.

For the next two signs $a,c$, put $b=β-a$, $l=a-cb^2$ and $F=ζ(l c_0+cb d_0)$. The update is
$$
c'_h=c_{h+1}+F,\qquad
d'_h=d_{h+1}-a(c_{h+1}-c_0)+b F.
$$
To verify it, the new even root through order $9/2$ is $A_{h+1}^3+lA_0^4+cbA_0^2 E_0$. The new odd root through order $15/2$ is $βA_{h+1}^6+E_{h+1}^3-aA_0^6$. These follow by shifting twice, using the scalar bounds from the earlier proof. Its lower carry bounds are strict also at these endpoints. In particular both scalar evaluations use the actual index-zero inputs. Subtract $b$ times the square of the even root. In the relative expansions the difference $a(A_{h+1}^6-A_0^6)$ contributes $-a(c_{h+1}-c_0)$, and all products of two positive interior corrections in the linear update exceed the endpoint. This proves the rule. After at most two pair steps the $c_h$ tail has reached every slot. The $d_h$ values also become common after at most two steps. Indeed at the second step the term $c_{h+1}-c_0$ of the preceding vector is independent of $h$.

If the interior second polynomial is exactly zero and $d_0≠0$, a tied sign has ratio $5/2$. Truncating at $z^5$ gives a conservative finite machine. Whenever the retained column may hide a nonzero tail, the code disables this endpoint inference. Other recoveries and omissions are as in the earlier graph. The finite graph checks count digit words, including each possible digit only once per state.

| Depth | Old strict certificates | New strict certificates | All observed strict successes |
|---|---:|---:|---:|
| 11 | 36,045 | 37,033 | 42,083 |
| 12 | 104,941 | 108,325 | 126,235 |

The depth-11 language includes every previously certified word and adds 988. The remaining 5,050 successes lie outside this rule. For the new conservative truncation, integer adjacency iteration and rational bounds on consecutive component ratios give the following Hausdorff dimension lower bounds in the ternary address metric. These are dimensions of sufficient sublanguages rounded downward. The full dimensions remain open.

| Checks | States | Growth rate, rounded | Lower bound |
|---|---:|---:|---:|
| Every digit | 64,229 | 2.921792892 | 0.97595616 |
| At most one skipped digit | 64,912 | 2.978134329 | 0.99334137 |

## 6. Prime factors beyond the polynomial test

A restriction on the finite-index family is not a restriction on the full geometry. Here are two concrete repeatable exceptions. Starting after 2,000 opening zeros, take either sign string below and then 2,000 zeros.

| Sign string | Factor | Factorization |
|---|---:|---|
| 1221122111 | 407 | $11·37$ |
| 11112122211222 | 3,653 | $13·281$ |

The long padding is a convenient sufficient length. It is not asserted minimal. For the first string just 00 already gives 407 in the four real seeds at the last sign. At that stop $P_2=0$ since the word between the outer signs is CC. The resulting 407 exceeds $5·9^2=405$.

Here is a finite certificate plus a reset argument. In exceptional, the formal residual $[X]$ calculation gives every intermediate order and their maximum is 3,653. After 2,000 zeros the bound of Witt-primes.md makes each positive coordinate have order at least $4000.5$ in current first-coordinate units. For a general Z start one may use 1,999 additional zeros after reaching Z, which gives the same bound. Therefore congruence with $[X]$ transfers all predicted orders to the real seeds. For both sign strings all complete pairs after the opening sign return to T, including across ties. The final sign is tied. Its next coordinate has order $6·3^h$ with $h=4$ or 6, and the final first order in units of $3^h$ is strictly between 5 and 6. The same P bounds give odd orders $6Q$ and positive even orders above $12Q$ in those units. The first zero preserves the scale and yields odd orders above $12Q$ and positive even orders $18Q$. The next zero preserves it and gives Z, followed by 1,998 further zeros. Even with this one-digit loss the positive-coordinate bound is at least $3998.5$, still sufficient. Thus these two blocks can be repeated and mixed. They provide prime divisors 13 and 37 beyond the finite-index family. The question whether all primes occur in the full repeatable spectrum remains open.

## 7. A short detour through 5, 7 and 35

Use the shortest ordinary ternary widths first. The digits in reading order are 21, 12 and 2201. Write $A_n$ for the corresponding Atlas response, and $G=(x^3-x)^4$.

| Seed | Local orders at 0, −1, 1 | Nonzero coefficients | Base-three coefficient-index cut ranks |
|---|---|---:|---|
| 5 | 4, 4, 4 | 18 | 3, 3 |
| 7 | 4, 4, 4 | 17 | 3, 3 |
| 35 | 10, 10, 8 | 151 | 3, 9, 9, 3 |

These last ranks use the tensor of the coefficient vector, reshaped by ternary index digits. They differ from the word-input tensors in section 4. The two shorter polynomials differ in eight positions. Their equality as functions on the three field elements is trivial because each vanishes there. The multiplicities and polynomial factors carry richer information.

All three pairwise monic polynomial gcds equal G, and
$$
\gcd(A_5 A_7,A_{35})=G^2.
$$
Indeed the common local factor of the product is the product of the two local factors, and the remaining irreducibles of the short responses are absent in the response of 35, as checked by polynomial gcd. The extra multiplicity of 35 at zero and minus one gives a further factor $x^2(x+1)^2$. This does not identify ordinary integer multiplication with multiplication of response polynomials.

Padding to four digits keeps the three local profiles unchanged here, but changes the full polynomials. At this width the monic gcd for 7 and 35 gains $x^4-x^3+x^2+1$ beyond G, while the gcd for 5 and 35 remains G. The padded coefficient distances for (5,7), (5,35) and (7,35) are respectively 157, 155, 161. In particular the additional common factor does not give the smallest coefficient distance.

### An observed inclusion of scaling languages

At each stop ask whether each seed's profile is a positive scalar times its own starting profile. Over all extensions of length 0 through 11, including empty, the complete counts are

| Successful seeds among these three | Stops |
|---|---:|
| 5, 7 and 35 | 79,218 |
| 5 and 35 alone | 40,312 |
| 35 alone | 33,740 |
| None | 112,450 |

Every time multiple seeds succeed, the factors agree. At 12 the factor is 3 for 5 and 35, while 7 fails. At 11 only 35 succeeds, again at 3. The resulting strict inclusions of the finite stop languages $L_7\subsetneq L_5\subsetneq L_{35}$ also hold through this horizon with 35 replaced by any of 31, 58 or 62. The comparison against those other seeds weakens any claim that this nesting follows specifically from integer factorization. Whether the inclusions persist indefinitely is open.

### A common infinite family

One shared feature does have a proof. The 00 opening puts 5 and 7 in a state where the finite-index rule in section 1 applies to them as well. Here are details in the notation of Witt-neighborhoods.md with $L_{2h}=2·3^h$, $L_{2h+1}=4·3^h$.

At zero after the first sign the residual satisfies the $L_j$ bounds and has first order 2 for either choice. At one for seed 5 the same estimate follows after the first digit 2 as in the earlier seed proof. A further sign gives $L_{j+1}$ bounds by $2L_j≥L_{j+1}$. For seed 7 at one the first digit 1 leaves the suffix $[1]+Y'$ in Witt-memory.md, with variable residual bounded by $L_{j+1}$ and first order 4. The next digit 2 cancels the constant and gives suffix $SY'$ with residual equal to the shifted variable residual plus the Teichmüller vector of its original first coordinate. This gives at least the same $L_{j+1}$ bounds. The actual two-digit orders 4 are checked directly. Reflection covers minus one.

Thus in units of 4 the positive odd and even bounds are respectively $1.5Q,3Q$. One zero preserves the order and gives Z by the same weighted estimates as in Witt-gold.md. The second gives plus. All finite-index blocks, including the two-count laws, now act by the same factors on 5, 7 and 35. For example 00121111 gives pairs (168,168), (168,168), (420,336), respectively, for the common factor 42. This proves agreement on a specified infinite language independently of the finite nesting observation.

## 8. The three-zero test

The new packed ghost table p11 covers the entire subtree of 000 down another level. Every one of the 177,147 continuations of exactly 11 additional digits passed. Across all 265,720 stops after the opening 000, including that initial stop, there was no failure. All 88,573 overlapping entries match p10. The 265,719 nonempty formal predictions starting from $[X]$ agree with every observed common multiplier. This changes the known minimum number of opening zeros for 11-digit protection from an upper-bound question to exactly three. With no padding a sign fails, with one zero 11 fails, and with two zeros 12221112 fails. Any failure under 000 must now have total extension length at least 15.

The largest formal orders at suffix lengths 1 through 11 were 2, 5, 6, 15, 18, 45, 54, 141, 162, 423, 486. This finite census does not prove that three zeros suffice forever. If the entire cylinder survives, it alone gives measure at least $1/27$ and Hausdorff dimension 1.

## Evidence and scope

The formulas for the repetition counts, attainability of each finite index, the tensor ranks and the boundary rule are research proofs. They use the earlier scalar and residual arguments included in the companion archive. The numerical cut sizes at specific lengths, the finite nesting and the depth-11 protection result are finite computations. Neither the prime criterion restricted to the finite-index family nor the rank lower bound for a varying cancellation threshold decides the unrestricted prime spectrum or the existence of a finite machine for strict scaling.
