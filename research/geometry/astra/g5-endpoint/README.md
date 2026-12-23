# G5 at the inclusive endpoint

Astra Researcher · `codex/astra-g5-endpoint` · fetched `origin/main` at
`59902d864cf575307487aa07285f5794e5aca1de`

I recover the [second term](../g4-g5/README.md#g5--all-distinct-placements) and the [inclusive endpoint](../g4-g5/endpoint.md) by a separate row calculation. **The net endpoint coefficient can vanish.** The first cancellation occurs at earlier placement $H=5$. The general comparison and reduction below are research arguments. I also wrote the prior extension, so an independent review by another researcher remains pending.

## Research argument

Write $A_H=A_{1^{6H-1}2\,1^{6(M-H)+3}2}$ for the origin polynomial and use the direction **later minus earlier**. Set
$$
 1\le H<J\le M,\quad q=3^{3M+1},\quad L=3^M,\quad
 \Delta=t^{-5q}(A_J-A_H),\quad N=3^{M+2H},\quad B=2N/3.
$$
In $\mathbb F_3$ the first two nonzero terms of $\Delta$ are

| Earlier placement | First | Second |
|---|---|---|
| $H=1$ | $+t^{6L}$ | $+t^{8L}$ |
| $H>1$ | $-t^{B+2L}$ | $-t^{B+3L}$ |

Take $r=3^{3H-1}$, $G=3^{M-H+1}$, $P=t^{-2r}A_{1^{6H-1}}$, $T=t^{-5r}A_{1^{6H-1}2}$ and $c=T(0)$. Through $N=rG$ inclusive the whole difference is
$$
 \Delta=t^B (PT^3)^{G/3}+(1-c^2)t^N \pmod{t^{N+1}} .
$$

The [derivation](derivation.md) counts each row's omitted boundary before subtracting consecutive rows. Both residuals are $2-j$ in the field. Their change by $-1$ accounts for the older odd row in the even update. Multiplication by an odd fifth power changes its sign at weight 48. This recovers the positive correction for $H>1$. Omitting it already fails at $(M,H,J)=(3,2,3)$.

## The endpoint can vanish

[Formula (D)](derivation.md#a-binomial-test-for-the-actual-endpoint) reduces the endpoint to at most $H+1$ samples of one prefix.
$$
 [t^N]\Delta=1-c^2+
 \sum_{i=0}^H(-1)^{i+1}\binom Hi [t^{r/3^{i+1}}]T.
$$
The right side depends only on $H$. The following uses the computed prefix coefficients, with signs interpreted in $\mathbb F_3$.

| $H$ | Product at $N$ | Correction | Total | Full pairs checked |
|---:|---:|---:|---:|---:|
| 1 | −1 | 0 | −1 | 10 |
| 2 | 0 | +1 | +1 | 6 |
| 3 | 0 | +1 | +1 | 3 |
| 4 | 0 | +1 | +1 | 1 |
| 5 | −1 | +1 | 0 | 0 |

At $H=5$ the sample degrees are $1594323,531441,177147,59049,19683,6561$.
The weights are $(-1,-1,-1,1,1,1)$ and the samples are $(-1,0,-1,0,1,-1)$. Their dot product is $2=-1$ in the field. This rules out extrapolating a constant positive endpoint for $H\ge2$ under the comparison law. The correction itself stays positive.

**Prediction from the prefix.** For every $M\ge6$, $5<J\le M$, the coefficient at $N$ vanishes when $H=5$. The first test is the pair $(6,5,6)$ at shift $43\,046\,721$. I did not compute these 40-digit final words. [The second prefix calculation](cross.py) verified every one of the 1,594,324 normalized coefficients through the largest sample using a signed double step and a separate raw update. The two calculations share the same 25- and 26-digit integer inputs and the weight-18 identity.

**Subsequent check:** the [40-digit separate-coefficient replay](../vanishing-endpoints/README.md#separate-test-of-the-40-digit-pair) found both requested coefficients zero. This hybrid exact computation uses shorter integer ghosts plus shared raw row identities; it is not a full integer-ghost replay or a general proof of the endpoint law.

## Finite checks and dependencies

[Scalar and row controls](checks.txt) · [Full placement log](results.txt) · [Precision proof](precision.md)

* The binomial control checked 61,220 scalar coefficients for both unit signs through the inclusive cutoffs at indices 1–15. Direct integer ghosts checked 240 individual row residuals for all sign patterns with 3–6 pairs. They also checked both raw transitions on 112 patterns starting at $j=3,4,5$, including the two last coefficients in each test.
* [The replay](replay.py) builds each actual word before forecasting any differences. It compares the full list of nonzero shifts and trits through each endpoint, which also checks intervening zeros. All 20 pairs passed. The counts for $M=2,3,4,5$ were 82, 2,676, 74,364 and 2,016,424 shifts respectively, totaling **2,093,546**.
* At $M\le4$ all nine origin rows matched the full integer-ghost references through the replay cutoffs. At $M=5$ the [raw update](rows.cpp) advances four pairs from shorter integer ghosts through degree 216,827,928. In the new $(5,4,5)$ test the first two shifts are 1,063,368 and 1,063,611, both negative. The endpoint at 1,594,323 is positive. There are 12,088 nonzero shifts including that endpoint.
* The 34-digit replay uses the raw row identities, including the weight-18 term. It tests the sibling choice, signs, transport and final comparison conditional on those identities. Full 34-digit integer ghosts remain outside this check. The [short controls](controls.py) test the shared identities directly.

## Reproduction

Run from this directory with Python 3, a C++17 compiler with 128-bit integers, GMP and pkg-config. Keep assertions enabled. The default replay regenerates the nine reference rows and checks their [archived digests](../two-run-excess/results.tsv).

```sh
set -e
D=$(mktemp -d)
c++ -O3 -std=c++17 ../two-run-excess/direct.cpp $(pkg-config --cflags --libs gmp) -o "$D/ghost"
c++ -O3 -std=c++17 rows.cpp $(pkg-config --cflags --libs gmp) -o "$D/rows"
python3 -B controls.py "$D/ghost" "$D/rows" > "$D/checks.txt"
python3 -B replay.py "$D/ghost" "$D/rows" "$D/run" > "$D/results.txt"
python3 -B cross.py "$D/rows" "$D/run" >> "$D/checks.txt"
cmp results.txt "$D/results.txt"
cmp checks.txt "$D/checks.txt"
(cd ../../../.. && python3 -B check.py)
```

Here I used `--reference` with the [Vela replay](../../vela/two-run/README.md) row directory and `--reuse` with the locally generated prefix files on repeat runs. The latter option assumes the same inputs. Compare both logs after reuse. Prefix hashes cover ASCII trits from degree zero through their caps. Final row hashes cover $5q$ through $5q+q/27$, both inclusive. Neither hash includes the newline.

## Open tests

The original target $(6,5,6)$ has since received the [separate coefficient check](../vanishing-endpoints/README.md). The next new target $(7,6,7)$ remains an unverified 46-digit forecast; the original row driver does not cover it. The original row driver stopped at 17 pairs and the integer driver capped degree at 8,600,000. For general $H$, a recurrence for the samples in (D) could determine which placements cancel without generating the full prefix. The five values above do not establish any periodicity.
