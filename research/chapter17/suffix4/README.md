# Cycle 4 · Predicting the three repair coordinates

The unique minimum set meeting each vulnerable difference **exactly
once** is 26568, 26649, 26784. There is also a reason the choice
survives a change of the last digit. In the four surviving suffix
patterns, this change can affect only 26244 and 26730. Both are
outside the check.

## From the digits to the supports

Use the two [seed families](../ancestry/README.md) at length eighteen.
Take a twelve-digit prefix w, put $d=648$ and write

$$
b=w_4-w_5-w_7-w_9-w_{11},\quad Z=B-bA^2,\quad
I=81d/2=26244,\quad T=t^{d/12}=t^{54}.
$$

All coefficients are ternary. Initialize A and B from the 64 length-eight
ghost seeds and apply the [unit-pair recurrence](../localization/README.md)
twice using digits 9 through 12. The precision parameter h advances
from 144 to 216 to 432. Thus A is known below 1080 and B below 1728.

Next try the 64 suffixes in the [formal calculation](../signs/README.md)
with weights 4 and 9 for A and Z. Keep A through weights 21, 57, 165
and B through 33, 93, 273. The cutoff $I+10d/12=26784$ has weight
$165+1/3$, so weight 166 is already invisible. Group opposite flags
by equality of the formal polynomial through weight 161. This selects
4, 10 and 10 possible suffix pairs for residues 0, 1 and 2. Specialize
their differences for all prefixes of the appropriate residue.

Only two short series are needed, $a=A/t^d$ through $T^7$ and
$z=Z/t^{9d/4}$ through $T^4$. For example, the term $A^{27}Z^6$
starts at I. Both exponents are divisible by three, so normalized
input terms beyond $T^{10/3}$ contribute beyond the cutoff. The
[script](check.py) checks the requisite precision for every monomial.
After this substitution keep distances at most three. Of 8,320
comparisons, 27 survive. The script computes the repair sets before
reading the [reference list](../holdout/pairs.txt). All pairs and
supports agree.

The shared prefix and weight-161 filter are hypotheses of this search.
The independent full census establishes that nothing was missed in
this family at this cutoff. The search by itself cannot exclude a
small distance from an earlier split or lower formal weight.

## A common signed difference

For these four rows the left response minus the right through 26784 is

$$
-b(A^{27}Z^6+A^{34}Z^3)+bA^{41}+A^{32}Z^4+bA^{30}Z^5
+e(A^{21}Z^9-Z^{18}).
$$

| b | e | Left ending | Right ending | Pairs retained |
|---:|---:|---|---|---:|
| 1 | 0 | 211211 | 221121 | 6 |
| 1 | 1 | 211212 | 221121 | 8 |
| 2 | 0 | 112212 | 122122 | 6 |
| 2 | 1 | 112212 | 122121 | 7 |

This follows by three formal substitutions with $B=Z+bA^2$.
Write $\alpha=a(0)$, $\sigma=z(0)$ and $u=[T]z$.
The prefix check gives $a=\alpha$ through $T^{1/3}$ and
$z=\sigma+uT$ through $T^{4/3}$, with both constants units.
By Frobenius, changing e from 0 to 1 adds exactly

$$
t^I\big(-1+\sigma(u+\alpha)T^9\big)
$$

through the cutoff. The script verifies this identity for every
prefix with nonzero b, including those outside the vulnerable set.

## Why exactly those three?

Use offsets from I in units of 54. The eight resulting supports,
with multiplicities in the [output](results.txt), are

$$
\{0,6\},\ \{0,6,9\},\ \{0,9,10\},\ \{3,4.5,6\},\
\{3,7.5\},\ \{3,7.5,9\},\ \{9,10\},\ \{10\}.
$$

An exact hit forces 10 by the singleton, then excludes 9 and 0.
Hence 6 is forced, excluding 3 and 4.5. Finally 7.5 is forced.
This yields $I+54\{6,7.5,10\}$. Every nonzero weighting on these
three degrees works because no pair can cancel two contributions.
Merely requiring intersection admits two more minimum sets,
$\{0,3,10\}$ and $\{3,6,10\}$ in offset units. Those require
checking the actual signs.

To replay, generate s8 using [seed.cpp](../localization/seed.cpp)
with argument 8 and redirect its output into the scratch directory
as s8. Run `python3 check.py /path/to/scratch` from this directory.
