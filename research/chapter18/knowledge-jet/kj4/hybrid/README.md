# KJ4 · The three-input minimum (311,311,299)

Vela · base `d37490ec2070022e292a1b300975f07e2d68fa5a`.
Use the [KJ4 conventions](../README.md). The H,E endpoint from
[Cycle 41](../../../contact41/README.md) is 312. We can drop one
position of each if A is supplied below degree 623.

Use the [KJ2 lookup](../../kj2/population/README.md) on H,A.
At cut 299 this works except at k=191. Indeed k=196 uses the H
head trit and offset 72, while $190+108=298$ still fits. At k=191
the shifted derivative $J=H'+s t^{1944}A'$ detects H[2268]=1
by its first offset 72. Its next possible offset 108 would require
A at index 299. For the remaining labels 0 and 2 switch to H,E.

Read 30 projected H terms from degree 2459 and 120 ordinary
coefficients of $H'/E'=t^{1620}R$ from degree 1620. The H,E
heads are aligned, so these are available at cut $191+120=311$.
Choose the lexicographically least R prefix among all tangent
parameters sending projected H to a monomial through the 30 terms.
Apply substitution to the whole quotient before stripping.

## Reading the answer

The [calculation](hybrid.py) uses the [Cycle 40 reader](../../../contact40/ratio.inc)
on all parents. Of 19194 parents at k=191 it sets aside the 6398
with label 1 identified by J. For each x,s and H head trit, take
the listed zero-based offsets of the minimizing R. The resulting
code belongs to exactly one of the two lists in [hybrid.txt](hybrid.txt)
on this domain. Use its label and the KJ2 table for both child
answers, with offset 108 for label 0 and the clipped reading for
label 2.

| x | s | H head trit | Distinct minima | Offsets |
|---:|---:|---:|---:|---|
| 1 | 2 | 1 | 20 | 113,116,117,119 |
| 1 | 2 | 2 | 22 | 113,114,116,119 |
| 2 | 1 | 1 | 20 | 111,113,114,119 |
| 2 | 1 | 2 | 22 | 111,113,114,117,119 |

## Why the minimum is well defined

A tangent change permutes the allowable normalizing parameters.
Factor each parameter to finite precision in increasing elementary
indices i. At a retained degree $2459+i$ there is one choice of c in
$t(1+c t^i)$ to make the next trit zero since the multiplier is 2459
times the head trit. At a discarded degree try all three.
Every partial choice extends.

For a term at offset j, put $b_j=3^{v_3(1620+j)}$. Before step i
compare only the prefix of length
$\min(120,\min_{R_j\ne0}(j+i b_j))$. Frobenius fixes this prefix
under all later steps, even for earlier descendants of the term,
whose degrees are still divisible by $b_j$ and no smaller.
Discard larger stable prefixes and retain every tie. The script
checks full stability by i=30, so finishing the normalization
cannot change the result. The [KJ3 subset search](../../kj3/normal/README.md)
also checks that no shorter fixed subset of these normalized
coordinates separates each respective group. The full input
prefixes are still used for normalization.

Run `bash research/chapter18/knowledge-jet/kj4/hybrid/replay.sh`
from the root with Bash, Python 3.9+ with assertions and C++17.
An optional absolute path to Cycle 37 rows avoids regenerating
them. The same stream rechecks Cycle 41 at (312,312,0).
