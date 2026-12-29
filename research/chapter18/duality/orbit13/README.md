# D13 · How much of the five-trit tail must change?

Base `02c0e2987b8cc39ab805d637f542d2e7919d08d1`,
`codex/vela-18-dual13`. [Forecast](prediction.md) `82ec218`.
Research arguments with finite checks.

**Any full five-trit solution must change D12's outputs somewhere
at or above z = 67**, even allowing translations within suffixes
and a common invertible change of output basis. When those final
outputs are fixed there is exactly one separated extension back to
37 and none to 36. This strengthens [D12](../orbit12/README.md),
which froze all outputs from 37. Unrestricted existence stays open.

We also reduce the number of keys needing the additional bit
from 82 to **25**. Retaining all four completed Gram conditions
gives a separate witness with **74** ambiguous keys.

## Domain and decoding

Keep D12's four thirteen-unit suffixes w and arbitrary initial zero
counts z. Supply the labeled parent (w, q₁₂(z)). Read E modulo
cubes in the original word parameter at exclusive relative cut 1305
from degree 2916. Predict (w, q₂₅₆(z)), equivalently every full
fifteen-unit child orbit or nontie by [D7](../review7/README.md).
No interior zeros or additional stops enter.

Each file contains one integer per input position. Its low-first
ternary digits are the weights for the five readings followed by a
sixth form. Include the labeled parent in the lookup key. Only for
a key admitting two answers ask whether the sixth form is nonzero.

| Weights | First keys | Ambiguous | Flag support | Nonzero reduced cubic moments by suffix |
|---|---:|---:|---:|---|
| [D12](../orbit12/weights.txt) | 946 | 82 | 56 | 25, 22, 17, 18 |
| [Gram constrained](gram.txt) | 954 | 74 | 71 | 21, 20, 20, 24 |
| [Relaxed](relaxed.txt) | 1,003 | 25 | 20 | 20, 19, 19, 20 |

Every map uses the same 324 positions in the first five forms.
Each binary refinement gives 1,028 keys because z = 251 and 252
remain separate for every suffix while 254 and 255 merge.
For example, on suffix 1211111121222 the relaxed five readings
give 00220 at both 30 and 78 zeros. The flag is zero at 30 and
one at 78. These counts measure distinct keys, with no distribution
assumed on histories.

Subtract row 257 in each suffix. On 14 through 257 delete row 255
and apply the [D11 completion](../orbit11/README.md). The Gram
witness makes the column sums and all four Gram matrices vanish.
The relaxed one has 12 nonzero sums and 63 nonzero matrix entries.
Both fail the necessary cubic conditions. Their collision counts
show why a small number of ties alone does not certify that a
candidate can be extended to a bijection.

## How many old readings can a full solution retain?

Center every reading by subtracting its value at 257 in each suffix,
and regard it as a function on z = 14 through 257 and all four
suffixes together. The five functions of each witness are independent
because one separated tail already has 220 codes, more than 3⁴.

**A full five-trit solution shares at most a line of this function
space with either Gram-constrained witness, and only zero with the
relaxed witness.** This covers all merger patterns. In particular a
correction to the five outputs must have rank at least four or five,
respectively, even after changing output basis. Indeed every linear
combination annihilating the correction is retained.

To prove the bound, enumerate one representative of each of the
121 projective directions in the five outputs. Distinct directions
give independent functions. If two are retained, complete the rows
of each suffix using the full solution's actual mergers as in D11.
The two old functions must agree across each merged pair. Drop
the later index of each such pair and if both pairs merged, append
the negative sum of the remaining values. This operation commutes
with taking linear combinations.

On the resulting 243 rows each ordered trit pair must occur 27
times, since the completed solution lists every five-vector once.
Thus for the two columns u and v, the sums of u, v, u², uv, v²,
u²v and uv² must all vanish in the ternary field. For one column
alone use the first and second moments. Allow any one of the three
merger patterns separately per suffix, requiring the same pattern
for both columns there. Intersect the passing pairs across suffixes.
The [checker](check.py) tests all 7,260 unordered pairs. None
survive for D12 or either D13 witness. For D12 and the new Gram
witness every single direction survives, as expected from their
Gram conditions. For the relaxed witness none survives even alone.
These are necessary tests. Passing does not establish extendibility.

## Exploring changes of the final readings

Order the 324 varying positions increasingly. For each z from 256
down to 36 collect the columns that first appear in the four
difference rows at z, after including every later row. The
[driver](check.py) verifies that these are contiguous blocks of
width one or two in that order, and that each block has full column
rank over the four suffixes. Thus the final differences at z ≥ 67
fix the weights on all but the first 71 positions. Conversely
changing any of those 71 leaves those differences unchanged.
Constant positions outside the 324 cannot affect this calculation.

The [exhaustive recursion](tree.cpp) starts with the occupied sets
at z ≥ 67, one per suffix. Take differences from D12's weights.
At each earlier z the new block allows 243 or 243² choices for the
five-trit weight changes. Form the trial codes including changes
already made at later rows. On a double step the first two suffixes
ignore the second column, so reject a collision there before
looping over that column. Keep exactly the choices avoiding every
occupied code within its own suffix. Recurse and restore the sets.
All permitted mergers are already in the fixed interval. Full
column rank makes the surviving assignments distinct as output
differences on the extended interval.

The [transcript](expected.txt) gives the full counts. There are
80,085 assignments through 53, five through 42, one through 39,
four through 38 and one through 37. At 37 the changes are all
zero on the assigned columns. None reaches 36. No moment test
prunes this tree. A common invertible change of basis can be
undone before branching, and centering at 257 removes translations.

## Finding the two witnesses

After the unique extension to 37 there are 31 earlier positions
left. For the Gram witness, solve the sum and cross equations
column by column as in D12. Sample the affine solutions, keep
those with zero self-pairings and score final columns by ambiguity,
breaking ties by cubic failures. For the relaxed map choose
changes backwards, allowing a second answer in a bucket but
rejecting a third. Prefer the smallest number of new ties at a
step and restart with ties ordered differently. Finally solve
linear equations assigning 0 and 1 to the answers of each
ambiguous key. These searches give upper bounds only.

Run `bash replay.sh` here with C++17, GMP, pkg-config, Python 3 and
NumPy. Supply a D6 rows file by absolute path to skip generation.
The driver verifies the saved weights and the entire extension tree
without randomized search. It reconstructs z = 0 through 257,
using [D12's stationarity check](../orbit12/proof.py) for later
rows and D6's fixed zero child for the infinite tail.
