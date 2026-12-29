# C14.176 · A disjoint panel and a symmetric bound

We froze the [test](PLAN.md) at `0f054ca` from `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470`. Both [C14.172](../family24/README.md) margins fail on the pooled sample even though the exact mean is well below four.

## Frozen comparison

Use the [original scan](../family23/panel.gp) with $n\equiv5\bmod12$ in place of 1, disjoint from 1 and 7. For $X<n\le2X$, $13X<m\le14X$, retain coprime pairs with $6\mid m$, $m\equiv4n\bmod121$, $m\equiv5n\bmod23$ and the prescribed simple marks. Score positive even simple windows of prime divisors in $[37,997]$ with invertible marked restriction. At order four delete the least eligible prime on each side and use the [same A then B normalization](../family24/entries.gp).

| X | Eligible | Scored | Order four | Invertible | U margin | V margin |
|---:|---:|---:|---:|---:|---:|---:|
| 8000 | 239 | 45 | 9 | 8 | −23/5 | −1/10 |
| 16000 | 984 | 169 | 45 | 25 | −6/5 | −47/10 |
| 32000 | 3917 | 672 | 133 | 83 | 12/5 | 83/20 |
| Pooled | 5140 | 886 | 187 | 116 | −17/5 | −13/20 |

The [report](report.csv) includes all rejection counts, splits and window lengths. There are no unresolved cases, hence no worst-case adjustment even at 40 lines per missing order-four row. The counts with 0 through 3 active matchings are 37, 71, 62 and 17. All 71 singular matrices are nonzero, giving $284/187$ lines on average. With totals $(U,V,B)=(20,91/4,13/5)$ the bounds are $224/55$ and $3753/935$. Even the stronger pooled bound exceeds four. Restricting to the largest box would change the test.

## Exploratory results

[C14.174](../rank25/README.md) gives a [sharp bound](sharp.txt) of $524/187$ from the observed four-entry zero marginals, with at least 65 single-matching rows. Both optima hold for rational and integral tables. These tables allow arbitrary signs.

Here is a simpler universal certificate motivated by symmetrizing the earlier dual slacks. Let $s$ count nonzero entries among $a,b,c,d,e,f$ and let $h$ count nonzero products $af,be,cd$. The exact number of kernel lines is $4[af-be+cd=0]+36[s=0]$ over the ternary field. Its maximum at fixed support is $F=4-4[h=1]+36[s=0]$. Two active terms can cancel and three can have equal signed contributions. The products use disjoint pairs, so these choices are possible.

For each $0\le s\le6$ and $\max(0,s-3)\le h\le\lfloor s/2\rfloor$, substitution gives

$$
D=40-16s+4\binom{s}{2}-12h+8h(s-2)-4\binom{s}{4}
=F+20[s=1]+8[s=2,h=0].
$$

Thus $D$ majorizes the line count. Each binomial counts subsets of the support and $h(s-2)$ counts a complete matching with one extra entry. Only zero patterns on at most four positions are needed for the mean. The [three means](symmetric.txt) are $672/188$, $620/190$ and $656/187$, all below four.

For four-position zero marginals matching independent uniform trits, the worst mean is exactly **88/27**. In units of $1/729$, the uniform model assigns each specific support of size $j$ weight $2^j$. Instead assign weights $w=(9,0,0,18,0,54,36)$ by size. Every four-position pattern with $j$ nonzeros has the same mass since $w_j+2w_{j+1}+w_{j+2}=9\cdot2^j$. Only supports with $D=F$ receive mass. Choosing maximizing signs attains the common dual total 2376. The [exhaustive check](symmetric.py) tests all 729 tuples and all 15 projections. This extremizer is a distribution on matrices. Arithmetic realization and occurrence at growing weights remain open.

Run `sh research/chapter14/family25/check.sh "$(command -v gp)"` from the root with PARI/GP 2.19.1 and Python 3.9+ to regenerate the [panel](panel.txt), [entries](entries.txt) and comparisons.
