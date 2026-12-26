# Eighteen digits · A new cutoff and a single repair sum

We tested the 65,536 words beginning in 120 or 210 followed entirely
by units. All results here concern this family. The test of the
eleven zero coefficients was proposed before this longer run. The
block classifier and repair schedule were fitted afterwards.

| Last degree | Opposite-flag collisions | Pairs at distances 1, 2, 3 | Vulnerable words including collisions |
|---:|---:|---|---:|
| 26676 | 48 | 396, 1226, 2955 | 5,838 |
| 26730 | 4 | 4, 98, 295 | 676 |
| 26784 | 0 | 4, 9, 14 | 42 |

**26784 is the first endpoint for the flag.** The pair
120111212211211212 and 120111212211221121 differs only there through
that degree. The exact gap is either zero or 4374 by the [seed
law](../ancestry/README.md). The direct scalar flag rank across the
middle cut remains three, since residues on each side still take all
three values. There are 62,788 distinct transcripts at 26784, and at
least one transcript has both delayed signs. Identity and sign can
still be lost.

## The repair

Read coefficients 2 through 26784. Form the single ternary sum

$$
C=a_{26568}+a_{26649}+a_{26784}.
$$

For r known erasures, append r copies of C for r = 1, 2 or 3. Any
position, including a copy, can be lost. Every one of the [27 vulnerable](pairs.txt)
pairs differs in **exactly one** of these three coordinates. Therefore
each copy adds one to its distance. All other opposite-flag pairs
already have distance at least four. A singleton pair forces at least
r extra symbols, even if arbitrary functions are allowed. This design
also has minimum support among single linear checks repeated three
times. Three disjoint supports occur, namely {26784}, {26244,26568}
and {26406,26649}. A repeated check must meet each.

The check map has rank one for all three budgets. At sixteen digits,
the earlier windows required four linear checks for three losses.
More digits have not forced a higher protection cost here. At the two
shorter eighteen-digit windows there is no repair using only functions
of those readings, since opposite flags already coincide.

## Testing the proposed filter

The [interior update](../interior/README.md) predicts simultaneous
vanishing for eleven centered coefficients once a particular
multiplier vanishes. Every one of the 42 endpoints passes this test,
but so do 55,454 other words. The [density calculation](../interior/density.md)
explains why this test becomes less selective with length. It already
misses 14 of the 80 endpoints at twelve digits.

The [finite block rule](blocks.py) identifies the 42 within this
family. Of these, 36 have equal fourth and fifth digits. Each of the
27 pairs shares its first twelve digits. No extension of this exact
classifier to other lengths is assumed.

## Verification

[Replay commands](../../../CHECKS.md#chapter-17). The [C++ run](test.cpp)
normalizes both polynomials by their leading powers and propagates
the [two-unit recurrence](../localization/README.md) from 1,024
length-twelve ghost seeds. Starting at d = 648 and h = 1296, three
updates give d = 17496 and h = 9720. The last available degree is
27215. The routine sorts rows to obtain the first separating cutoff,
then uses four interleaved groups and compares candidate rows exactly.
The output files list word pairs and differing degrees. An empty
support means identical readings. The same driver reproduces the two
earlier sixteen-digit pair lists from length-ten seeds.

A [second implementation](crosscheck.py) uses the existing sparse
Python transfer, groups positions by alternating blocks of seven
and checks every pair and support for all three eighteen-digit windows.
Both implementations share the seed data and mathematical recurrence.
See [primary output](results.txt) and [cross-check](crosscheck.txt).
