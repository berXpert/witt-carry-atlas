# What changes two digits later?

Restrict the domain at both lengths to 120 or 210 followed entirely by units.
This control keeps the [gap law](../ancestry/README.md) fixed. Run the
[family census](../../../CHECKS.md#chapter-17) and compare [output](results.txt).

| Length | Words | First flag endpoint | Positive gap | Pairs at distances 1, 2, 3 | Degrees carrying singleton differences |
|---|---:|---:|---:|---|---|
| 6 | 16 | 34 | 6 | 8, 6, 6 | 34 |
| 8 | 64 | 104 | 18 | 52, 72, 94 | 96, 102, 104 |
| 10 | 256 | 328 | 54 | 11, 31, 18 | 306, 326, 328 |
| 12 | 1,024 | 990 | 162 | 16, 21, 41 | 972, 984, 988, 990 |
| 14 | 4,096 | 2970 | 486 | 12, 31, 65 | 2916, 2970 |

The last step triples both the first flag endpoint and the gap.
The vulnerable coordinates do not simply triple. Only the outer two
survive as singletons. The twelve-digit family contains all 78 witnesses
of the unrestricted census, so the same linear lower bounds apply.
At fourteen digits the linear overhead drops from 1, 3, 4 to **1, 2, 3**.
There is no claim here about the other fourteen-digit words.

For a certificate let a,b,c,d,e be coefficients at 2916, 2970, 2952,
2961, 2964 respectively. Take all sums in the ternary field.

| Known losses | Extra checks |
|---|---|
| 1 | a+b |
| 2 | a+b, a−b+d+e |
| 3 | a+b+c, a−b−c+d+e, a−b−c+d−e |

Each row is a separate design. At least r checks are necessary because
an opposite-flag pair differs in just one old position. The script tests
the new distances on every opposite-flag pair at old distance at most
three. All other pairs already have sufficient distance.

## What stays fixed

On the Cartesian product of allowed prefixes and suffixes at the middle
cut, for lengths 12 and 14, the direct scalar flag has rank exactly three.
The left part of the residue b minus the odd-position tail digits and
the sum of the remaining odd-position digits each take all three values.
The flag says the residues differ. Deleting duplicate rows and columns
leaves the three by three all-ones matrix minus the identity, with
determinant 2. Thus even the same direct flag rank and the same arithmetic
rule coexist with different minimum linear overheads.

## Method

The C++ driver reuses Chapter 16's exact ghost computation, with exclusive
precision one above 20 times the scale 3^((n−4)/2). It computes both
signed orders directly. The Python scan sorts parent rows starting at
degree 2. A prefix class is contiguous, so the last first difference
between adjacent opposite labels gives the exact endpoint. Equal rows
of opposite label would stop the run. Four interleaved position groups
capture every pair at distance at most three. The script checks the
actual differences and deduplicates the pairs. The fourteen-digit
checks were fitted to this census, not held out for prediction.
