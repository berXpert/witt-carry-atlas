# RR5 · Recovering the missing trit

[Chapter 19](../README.md) · [Forecast](forecast.md) · [RR4 recovery](trit/README.md) ·
[Fifteen-unit census](ghost/README.md) · [Lean](formal/README.md) · [Replay](replay.sh)

Base `79abfffbaec5390c7d834cf4a229562c9e47e434`. Forecast `9da5f18`
preceded the census. [Budget](estimate.md) `4234910` preceded plane tests.

**At thirteen units one extra A coefficient recovers the missing trit.
At fifteen units even depth can disappear from the complete sparse
observation. Two extra A coefficients recover both depth and leading
trit on every tie in word coordinates.**

## 1. The four RR4 words

Write $L=[t^{10962}]H$ and supply $x=A_{1458}=B_{2916}$. In word
coordinates the first separating A and B degrees are 2214 and 3672
for both signs. Either reading suffices, with arithmetic in the ternary field.
$$
L=x(1+A_{2214})=x-1-xB_{3672}.
$$
The seventh word digit is $1+A_{2214}$. After any common invertible
substitution $U=A(f)$ and $V=B(f)$, the same trit is
$$
L=x(V_{3672}-U_{2214}-U_{2196}).
$$
The [parameter argument](trit/README.md) shows that three raw queries
are necessary even adaptively within these two jets. A designed linear
reading can combine them into one. The replay checks all 162 effective
substitutions per history. These bounds concern the four RR4 silent
histories only.

## 2. What changes at fifteen units

Take every word of length fifteen on digits 1 and 2, no zeros.
At a tie supply $x=A_{4374}$ and $s=B_{8748}$. Pair i reads A and B
at $6561-3^{7-i}$ and $10935-3^{7-i}$ for $1\le i\le7$.
We ask for the first nonzero degree h of the raw graph H and its
coefficient L. Silence means no term **below** 32805, so the boundary
itself is possible.

| Population | Count |
|---|---:|
| Integer parents checked through degree 13121 | 32,768 |
| Nonties | 11,008 |
| Ties with a sparse head | 21,704 |
| Silent ties | 56 |
| Ties censored at 34992 | 0 |

[Head counts by trit](all_words.txt) · [All tie rows](ghost/rows.txt) ·
[Sign sectors, multiplicities and first conflicts](ghost/expected.txt)

Four pairs suffice to read both outputs or declare silence in the
sparse model. Three fail even among nonsilent words in every sector.
[Lean](formal/README.md) proves these statements and a silent collision
under a fifth-digit flip. The next raw terms are separate calculations.

All seven pairs together still have one mixed fiber per sign sector.
Each such fiber contains depths 32805, 32832 and 32856. For instance
at $x=s=1$ the following histories share `02100111000000`.

| Word | h | L |
|---|---:|---:|
| `212112121111122` | 32856 | 2 |
| `212122121111122` | 32832 | 1 |
| `212111212222122` | 32832 | 1 |
| `212121212222122` | 32832 | 2 |

In the first two rows digit five changes depth. In the last two it
changes only the coefficient. Under the [Paper III transfer](../../chapter18/papers/III.md#2-transfer-to-the-final-word)
these depths give different normalized contacts via $(h-13122)/826686$.
The census computes parents, leaving that transfer external.

## 3. Two extra coefficients resolve every silent tie

Use the signs and the first four pairs. If the sparse decoder reports
silence, multiply the eight trits by x and call the result P. In the
original parameter read $u=A_{6561}$ and $v=A_{6723}$. Use the first
applicable row below. The remaining prefix is `0210011` followed by xs.

| Condition | h | L |
|---|---:|---:|
| P = `02011100` | 32814 | 1 |
| P = `20110000` | 32808 | 1 |
| $u\ne0$ | 32805 | $-x$ |
| $xv=2$ | 32856 | $-xs$ |
| $xv=1$ | 32832 | $xs$ |
| $xv=0$ | 32832 | $-xs$ |

[Exhaustive test](extra.py) · [Lookup and lower bounds](extra.txt)

For each pair of silent histories with equal signs and the same four
pairs, mark a conflict if the requested outputs differ. A fixed extra
coefficient resolves some subset of those conflicts. The replay tests
all 4,374 positions in $A[6561,8748)$ and $B[10935,13122)$, with
exclusive upper endpoints. The two named positions together cover
every conflict. No single position covers all conflicts, even when
given seven pairs, and even for depth or trit separately. This lower
bound uses a fixed choice across all sectors and arbitrary decoding.
The test makes no claim for changed parameters or a designed linear
combination. With original digits instead of response coefficients,
[positions 4, 5, 6 suffice](ghost/README.md#adding-a-few-original-word-digits)
and three fixed positions are necessary.

## 4. Full integer verification

The [first calculation](ghost/README.md) enumerates the sparse states,
with separate integer checks on 56 silent inputs and 22 controls. The
initial benchmark took about 0.33 seconds per word. We extended that
coverage with [a shared-prefix traversal](tree.cpp), verifying **every**
integer parent and every tied head. It uses the same GMP product
primitive as the original ghost program.

The positive-degree part of coordinate i depends only on earlier
digits. Before visiting descendants, compute its integral powers for
each later ghost j by successive cubing modulo $3^{j-i+1}$, starting
with the full coordinate including its constant digit. These cached
rows are valid throughout that subtree. The next coordinate uses the
same exact division check as [fast_suffix](../../../exploration/fast_suffix.cpp).
The first two difference rows are the sixteenth coordinate and the
seventeenth minus the sixteenth, respectively. [The verifier](all_words.py)
partitions the binary tree by six-digit prefixes and checks lexical
order, signs, all fourteen slots, their support windows and the tied
heads against the first calculation.

For the head calculation put $D=4374$, $G=sA/t^D$, $U=sB/t^{2D}$
and $F=U-G^2$. Modulo $t^D$ the stripped graph is
$$
t^{-7D}H=G^5 U+t^{-D}F^3 .
$$
Indeed replacing $s(A+B)$ by $sA$ in H costs at least $8D$ in
absolute degree. The gap in F starts at $D/3$, which is checked before
the shift. Thus the retained coefficients suffice through absolute
degree 34991. The separately run silent replay uses the original graph
products in absolute degrees.

## 5. Plane sums suffice again for depth functions

Merge depth labels linked by a common observation at the chosen prefix,
taking transitive closure. Only functions constant within each class
are readable. Among these, **a cubic exists exactly when all values
after the initial depth 30618 agree**. The initial value is free since
the square of the first graph coefficient indicates depth 30618.

Normalize the slots by x. The replay first checks equality of the
two normalized sets of (point, depth) for each sign type. At every
cut the rank of the contained plane sums on readable depth functions
equals the rank of all cubic constraints there. Shared-line differences
cannot improve it. This refutes the plane prediction and differs from
[RR4](../rr4/planes/README.md).

| Sign type | Pairs | Points | Depth classes | Plane rank = cubic defect on depth functions |
|---|---:|---|---|---|
| Equal | 1–7 | 9, 81, 573, 978, 1010, 1016, 1016 | 2, 3, 4, 9, 9, 9, 9 | 0, 1, 2, 7, 7, 7, 7 |
| Opposite | 1–7 | 9, 81, 501, 803, 829, 831, 831 | 2, 3, 4, 6, 6, 6, 6 | 0, 1, 2, 4, 4, 4, 4 |

[Plane calculation](planes.py) · [Classes and constraint bases](planes.txt)

On the distinct points, evaluate monomials through degree three.
Restrict their annihilator to the class indicators and check its rank
again by adjoining the indicators to the evaluation span. With m
classes the rank is $m-2$, proving the stated criterion since the
constant and the initial indicator are independent cubics. For plane
tests group complete lines by direction and complete two lines by
their negative sum in the quotient. Each complete plane kills cubics
by summing in two variables. Stop as soon as the contained planes reach
the proved rank. This is a statement about depth functions only.
We have not tested spanning for arbitrary functions on the full image.

## Replay

Run `bash research/chapter19/rr5/replay.sh` from the root. See
[dependencies](../../../CHECKS.md#chapter-19-rr5). The direct integer
and interpolation results are finite checks. Lean concerns the sparse
model, not the raw terms past its cutoff.
