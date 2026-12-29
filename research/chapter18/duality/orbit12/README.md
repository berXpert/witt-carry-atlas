# D12 · Five readings on a final interval and a binary refinement

Base `f8682965edac8ab642cac62745936e7a855e812f`,
`codex/vela-18-dual12`. [Forecast](prediction.md) `f07d364`.
Research arguments with finite checks.

**Five common linear trits separate every labeled case with z ≥ 37.**
They meet all four completed first and second moment conditions on
the full large classes. No linear map preserving these final outputs
up to translation within each suffix can include z = 36. Globally,
**five trits and one binary zero test suffice**. The existence of
a different five-trit solution on the whole domain remains open.

## What to read

Use [D11](../orbit11/README.md)'s original word parameter and E
modulo cubes below relative cut 1305 from degree 2916. Given
the labeled D6 class (w, q₁₂(z)), predict (w, q₂₅₆(z)), hence
the full fifteen-unit orbit or nontie for any supplied unit pair.
Here w indexes one of four thirteen-unit suffixes, z counts
initial zeros, and the two q functions are [D7's](../review7/child.py).
On the stated interval there are 219 distinct required answers per
suffix, so four trits cannot suffice.

[Weights](weights.txt) gives one integer per coefficient position.
Expand each in six ternary digits, low first. Use those digits as
the six weights at that position, taking dot products modulo three.
Read the first five trits. If the resulting key including the labeled
class is ambiguous, read whether the sixth dot product is zero.
This is a binary output of a linear measurement. It saves output
alphabet size while still using a sixth form.

The first five use 324 positions. The last uses 56 of those.
On all 3,872 histories the first key takes 946 values, of which
82 each have two possible answers. The other 864 are unambiguous.
The binary refinement gives 1,028 keys for 1,024 answers because
251 and 252 are distinguished in every suffix. As in D10, the
fixed zero child at 967 accounts for every later z.

## Construction and global moments

Subtract each suffix's row at 257. On z = 14 through 257 impose
[D11 pattern](../orbit11/README.md#completion-and-a-common-rank-bound)
(1,1,1,1). Merge 254 with 255 and keep 251 and 252 separate.
Remove row 255 to form the four completed 243-row input matrices Y.
The following describes the search. Replaying the certificate
requires only the saved weights.

1. On the last eight varying columns, sample five weights per
   column modulo the required merger equations. Keep distinct
   outputs on the six remaining final rows in each suffix.
2. Work backward from 250, branching on the one or two columns
   that become available at each row. Keep outputs unused in
   their respective suffixes. When two columns open, the two
   pairs of suffixes can be shifted independently. A bounded
   depth-first search with restarts reached 37.
3. The 31 earlier varying columns do not affect any of those
   differences. Fill their weights one measurement at a time.
   For a new column l solve the four sum equations and cross
   equations against earlier columns h by linear elimination.
   These equations are 1ᵀYl = 0 and (Yh)ᵀYl = 0 for every Y.
   Sample the resulting affine solution space for (Yl)ᵀYl = 0
   simultaneously. Repeat until no output has more than two
   required answers, including the small parent classes.
4. In each ambiguous key assign the two answers values 0 and 1
   in order of first appearance. Solve the resulting linear
   equations for the sixth form on the original rows.

The four completed images have sizes 224, 221, 224 and 221. All
four sums and Gram matrices vanish. Of the 30 reduced cubic
monomials, respectively 25, 22, 17 and 18 have nonzero sum.
Thus a large separated tail together with the Gram conditions
still admits failures detectable in degree three.

## Exact obstruction for these final outputs

For each z from 256 down to 36, consider the positions appearing
in its four difference rows that were absent from all later rows.
The [verifier](proof.py) checks that each new block of one or two
columns has full column rank across the four suffixes, and that
earlier rows introduce no extra varying positions inside its
interval. Induction from the last row now determines every
weight on these blocks uniquely from the prescribed output
differences. Constant offsets within each suffix cancel.

At z = 36 just one new column is available. Vary its five
weights over all 243 possibilities. After excluding collisions
against z ≥ 37 in suffix order, 23, 3, 0 and 0 possibilities
remain. No earlier column can change this row. Hence this tail
cannot extend even if the moment equations are dropped. The
same obstruction holds after a common invertible linear change
of output basis by applying its inverse. It gives no universal
cutoff for other final outputs.

## Replay

Run `bash replay.sh` here with C++17, GMP, pkg-config, Python 3
and NumPy. An optional absolute path to the D6 row file skips
generation. [Transcript](expected.txt) includes the global
lookup, moment counts and extension test. The fixed weights
and search are separate from the Lean window theorem.
