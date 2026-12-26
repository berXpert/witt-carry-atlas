# A projective plane of differences

**At twelve digits, three known erasures require four linear checks, yet only three nonlinear checks on the same four coefficients.** The gap between these costs comes from the geometry of the input differences. It occurs already at two erasures.

Keep the ternary parent window [2,990]. Each appended check is one ternary function of that window, computed before loss. Any position can be erased, including a check. The target is the cancellation flag or the absolute gap. The [twelve-digit census](../twelve/README.md) supplies all 78 pairs of unequal gap within distance three. Each changes the flag as well. Larger distances cannot matter for this experiment.

| Known losses | Minimum linear checks | Minimum linear rank | Minimum nonlinear or unrestricted checks | Minimum total coordinate dependencies |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 4 |
| 2 | 3 | 2 | 2 | 8 |
| 3 | 4 | 3 | 3 | 12 |

Here rank measures the linear map from readings to check symbols, not the tensor cut rank. Count each input to each check once, regardless of how the checks share intermediate computations. The last column is attained in both models.

## What forces the rank?

Write $(a,b,c,d)$ for degrees $(972,984,988,990)$. A distance-one witness occurs on each axis, so at least $r$ checks must depend on each for $r$ losses. Otherwise an adversary can delete the sole distinguishing reading and every check distinguishing the pair. This proves the $4r$ lower bound and forces at least $r$ checks of any kind.

Consider only witnesses differing **entirely within** three of these axes. Identify a difference with its negative. The four possible triples contain 6, 13, 7 and 7 directions respectively in lexicographic order. The triple $(a,b,d)$ realizes all $(3^3-1)/2=13$ points of the projective plane over the ternary field. These directions come from different word pairs. No affine plane of words is asserted.

For $r=1,2,3$, restrict a proposed linear map to the first $r$ axes of $(a,b,d)$. Every nonzero vector there, up to sign, occurs as a difference of weight at most $r$. A kernel vector would leave the checks identical and allow all original distinctions to be erased. Hence the map must have rank at least $r$, no matter how many checks it uses.

Two checks for two losses would send each of $a,b,d$ to a column with both entries nonzero. There are only two such directions. Two columns would coincide up to sign, contradicting the witnessed pair directions. Three checks for three losses would yield two checks for two losses by discarding one, also impossible.

## Sharp linear constructions

All arithmetic is modulo three. Choose a schedule separately for each row of the table.

- For one loss use $a+b+c+d$.
- For two use $a-b$, $b+c-d$ and $-a-c+d$.
- For three use the four sums that each omit a different variable, namely $b+c+d$, $a+c+d$, $a+b+d$ and $a+b+c$.

The last four checks sum to zero. Their matrix has kernel spanned on these four axes by $(1,1,1,1)$. Every relevant difference touches at least one of the axes and has weight at most three. Its projection therefore cannot vanish under this matrix. The replay checks the stronger distance requirement for every schedule. Each construction also minimizes the largest number of inputs to one check among linear schedules with the minimum number of checks, by averaging the $4r$ bound.

## A nonlinear escape

Use the first $r$ entries of this single schedule.

1. $a+b+c+d$
2. $a+b+c-d-b^2$
3. $a-b-c+d+d^2$, with the following overrides on the input string $abcd$. Return 1 on `0000`, 0 on `2001`, and 1 on `1102`.

These formulas were fitted to the finite census. The square term alone in the second formula already removes the two-check obstruction. A nonlinear check can distinguish two endpoints differently depending on where the difference starts. For that reason [projection.tsv](projection.tsv) includes the four values for all 80 endpoint words. The checks use no label oracle and no other degrees. Unrestricted repetition of a previously decoded flag would be a less informative control.

## Replay and next question

Run from this directory with Python 3 and assertions enabled.

```sh
python3 plane.py | diff -u plane.txt -
```

Pass the path to the full generated degree 2–1151 ASCII rows as the first argument to verify the 80 projections directly. Each line has 1,150 ternary digits followed by LF. Without that file the replay cross-checks each projected difference against the witness list. It relies on the twelve-digit census for completeness.

Does a full plane of differences recur at larger lengths? Count **supported** directions before projecting away other coefficients. A projection can manufacture apparent low-weight witnesses.
