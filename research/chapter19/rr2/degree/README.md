# RR2 · How much degree does contact need?

Base `dbd662114ccef16004c62f1a8eca14bbc39dd2f0` ·
[Forecast](../forecast.md) `3d0d5c2` · [Certificates](expected.txt)

**Four pairs still require quartics for two opposite-sign indicators.**
At equal signs two pairs already determine contact, but three indicators
need cubics there. This refutes both parts of the two-pair prediction.

## Domain and results

Use all 512 nine-unit words with no zeros. At ties fix $(x,s)=(A_{162},B_{324})$.
The first k pairs of word coordinates are
$$
(u,v,r,t,a,b,c,d)=(A_{216},B_{378},A_{234},B_{396},A_{240},B_{402},A_{242},B_{404}).
$$
Over $\mathbf F_3$ minimize total polynomial degree **on reachable points**
for each indicator $I_h$ of graph depth h. No rejection cost. The
[sparse rule](../../../chapter18/support/README.md) gives the first
nonzero degree below 1215 in all 352 ties. Depth 1214 never occurs,
so its indicator is identically zero. These are finite research checks
conditional on that rule. The calculation uses no integer ghosts or Lean.

Each row holds separately for both sign choices of its type. Ranks
start at degree zero and stop at the number of distinct points. A dash
means histories disagree within a fiber, ruling out a function of any
degree. Each equal-sign sector has 80 words and each opposite sector 96.

| signs | k | ranks | 1134 | 1188 | 1206 | 1212 |
|---|---:|---|---:|---:|---:|---:|
| equal | 1 | 1,3,6,8,9 | 2 | — | — | — |
| equal | 2 | 1,5,15,30 | 2 | 3 | 3 | 3 |
| equal | 3 | 1,7,28,30 | 2 | 3 | 3 | 2 |
| equal | 4 | 1,8,30 | 2 | 2 | 2 | 2 |
| opposite | 1 | 1,3,6,8,9 | 2 | — | — | — |
| opposite | 2 | 1,5,15,31,39 | 2 | 4 | — | — |
| opposite | 3 | 1,7,27,42,44 | 2 | 4 | 4 | 3 |
| opposite | 4 | 1,8,32,42,44 | 2 | 4 | 4 | 2 |

At $(1,2)$ the two-pair reading `0221` occurs for `212112222` at
1206 and `221211112` at 1212. At equal signs the projection from three
pairs to two is bijective, and **both** a and b cost degree three on
the two-pair image. In every sector the final projection is bijective,
d vanishes and c costs degree three on the three-pair image. For
$(1,1)$, $I_{1212}=c(1+c+t)$ on the four-pair image.

## Why the lower bounds appear

**Parallel lines.** In sector $(1,1)$ the following depth lists read
the free slot from 0 to 2. Summing a quadratic along a ternary line
keeps only the squared term, whose coefficient depends just on direction.
Subtracting the sums along two parallel lines therefore gives zero.

| first line | depths | parallel line | depths |
|---|---|---|---|
| `02r2` | 1188,1188,1206 | `22r2` | 1134,1134,1134 |
| `020t` | 1188,1206,1188 | `111t` | 1188,1188,1212 |

The first difference excludes quadratic readings of 1188 and 1206.
The second excludes one for 1212.

**An affine plane persisting through the last cut.** At $(1,2)$ all nine
points $(i,2-i,j,2-j,0,0,0,0)$ occur. For $i\ne0$ they have depth
1134. On $i=0$ the origin in $(i,j)$ has depth 1206 and the other two
points depth 1188. Summing on this plane kills every cubic since each
monomial in i,j of total degree below four has an exponent below two.
The 1188 and 1206 indicators sum to two and one. This proves the
quartic lower bounds, including on any earlier cut where the respective
indicator descends. Negating the word negates slots and preserves depth,
so both arguments transport to the other representative.

## Replay and certificate format

Run from this directory with Python 3.10+ and assertions enabled.

~~~sh
python3 -B check.py | diff -u expected.txt -
~~~

[The replay](check.py) saves the lexicographically first conflicting word
pair per indicator before interpolation. For consistent targets it scans
monomials with individual exponents at most two, in increasing degree.
Reduction by $z^3=z$ preserves values and never raises degree. Row
operations on the evaluation matrix carry an identity matrix along.
A surviving residual row detects failure, while pivot rows recover a
formula once the residual vanishes.

Each block lists Y in lexicographic order. In P, juxtaposition means
multiplication. The trits in w weight the listed points in the same
order. The script checks the displayed polynomial evaluates to the
target and the weights pair to one with the target and zero with every
monomial of smaller degree. Lines labeled a,b or c give the additional
slots in the next cut when projection is bijective. The final d is zero.
The short line and plane witnesses are checked separately.
