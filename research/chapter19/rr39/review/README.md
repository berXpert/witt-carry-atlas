# RR39 · Independent joint census at offset 57

Base `8dbe651e0d8c6e6cc7f5a35f93fd3d0a8e28f4b1`.
[Audit code](check.py) prepared at `b748c6a`.
The first transformed census followed the [forecast](../forecast.txt)
freeze at `020ba91`. The audit uses the same integer ghosts and
[56 selected histories](../../rr5/ghost/README.md). The calculation
does not read the new carry charts or any forecast values.

## Counting the substitutions

Read U through absolute degree 6618 and V through 10992. Check each
raw nonzero term through these degrees lies at one of the retained
offsets $-2187,-729,-243,-81,-27,0,3,6,\ldots,57$. Apply a common
orientation $e=\pm1$, acting on the head label by $e^h$, followed
by common elementary changes $t\mapsto t(1+c_k t^k)$ for k from 1
through 18. All trits occur at each step. This parametrization is
triangular, since step k adds $c_k$ to the next coefficient after
normalizing orientation. Expand each term at absolute degree n by
the binomial theorem with multiplier $\binom nr c_k^r$ at degree
$n+kr$, checking every nonzero contribution lands on a retained
offset. Later steps are invisible. For $k\ge19$ the first possible
increment at positive offsets is at least 57 by Frobenius, at offset
zero it is at least $2187k$, and from a negative offset $-d$ it is
at least $dk$ with $d\ge27$.

Track complete labeled states, pooling multiplicities, for the first
five steps on all histories and the remaining steps on the residual.
On the depth-32808 grid keep the jet through 18 and the aligned sums
$U_j+V_j$ for $21\le j\le57$, setting the upper V entries to zero.
For steps 6 through 18 verify on each representative that each
elementary change preserves this compression. Also check that the
image of each discarded direction is zero after compression.
Linearity proves the same assertion on every tail. At step k, through
offset $3+3k$ of V the only change adds $c_kV_3$ at that last offset.
This is checked from the substitution matrix. Since $V_3$ is nonzero,
every compressed state represents a full $3^{13}$-point grid tail
with its recorded multiplicity at each point.

## Checks

Drop the final pair and keep the labels. Each compressed grid parent
must occur once, as one independent tail trit is dropped. For each
residual parent, divide the total child multiplicity by three because
step 18 has no effect through offset 54. Compare both labeled counters
to a fresh [RR25 census](../../rr25/review/README.md). For each cut
check that forgetting labels causes no collisions and that no grid
point coincides with a residual observation.

Use the [RR25 Newton test](../../rr25/review/check.py) separately at
both widths. It identifies the 972 compressed grid keys by the shifted
signs $x, U_0-V_6$ and the five trits $V_6,\ldots,V_{18}$, checks an
affine inverse at every key, then adds the free tail directions.
The lower set of keys of total sum at most four is unisolvent for
the reduced polynomials of degree at most four, by triangular Newton
interpolation. Thus restriction to this sample preserves the grid
kernel and its intersection with the residual kernel. Compute the
three ranks separately by [direct evaluation](../../rr23/review/check.py)
on the sample, the residual and their union. Subtract the union
rank from the sum of the two local ranks.


## Results

The [observations](expected.txt) agree with the frozen counts and
fiber spectrum. There are 43,391,094,768 trials on 1,549,684,476
sites with no conflicting joint labels. Each of 516,560,652 grid
parents has three children with appended sum zero. Each of 2,520
residual parents has one child. The 972 opposite-sign parents at
depth 32805 and 972 equal-sign parents at 32814 append $(0,0)$.
The other 216 at 32805 split evenly over $(t,-t)$. The remaining
360 split evenly over $(0,t)$ within each depth and sign type.

All three direct ranks match the prediction through degree four.
The change in defect switches sign at degree three even though the
number of residual sites stays fixed.

| Degree | 54 | 57 | Change |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 |
| 1 | 9 | 10 | +1 |
| 2 | 28 | 29 | +1 |
| 3 | 56 | 55 | −1 |
| 4 | 84 | 81 | −3 |

These direct checks leave higher degrees and the decomposition of
the transition into losses and gains to the other calculations.

## Replay

From this directory, set `ghost` to the compiled integer ghost
executable and `cuts` to a scratch directory for the full residual
trit strings `54.txt` and `57.txt`.

```sh
set -eo pipefail
python3 -B check.py "$ghost" "$cuts" | diff -u expected.txt -
```
