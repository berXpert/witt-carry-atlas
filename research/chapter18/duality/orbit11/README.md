# D11 · Simultaneous moments for five fixed readings

Base `2df05d3f62a8d3ff262150fc21216918a0a78989`,
`codex/vela-18-dual11`. [Forecast](prediction.md) `36a3813`.
Research arguments with finite checks.

**Five common linear readings would require at least 14 positions.**
The unrestricted question stays open. There are five independent
forms satisfying all four completed moment systems through degree
four that fail prediction. Degree eight plus an image size test
gives an exact criterion on the large classes.

Use [D10](../orbit10/README.md)'s labeled parent, E modulo cubes
in the original word parameter and exclusive relative cut 1305
from degree 2916. Count the union of input positions. The target
is the full child orbit or nontie for any supplied pair. Restrict
to z = 14 through 257, subtract each suffix's last row and drop
constant positions. Each of the four resulting matrices X has
244 rows and the same 324 column indices. Each suffix has one
parent and 242 answers, so the map must have rank five.

## Completion and a common rank bound

For each suffix choose exactly which allowed pairs merge. Pattern
0 merges 251 with 252, pattern 1 merges 254 with 255 and pattern 2
merges both. At least one merger is necessary by counting. Build
the eight-row constraint matrix M and four 243-row matrices Y as
in [D10](../orbit10/README.md#completing-the-codes).

* Enter each merged difference in M and delete the later row
  of its pair. For a single merger also enter the sum of the
  remaining rows in M.
* For a double merger append the negative sum of the remaining
  rows to that suffix's Y. This must map to the one missing code.

Write L for the matrix of five measurement columns on a support
of size b. A solution has ML = 0 and each YL lists the ternary
five-vectors exactly once. Hence LᵀGL = 0 for **every** linear
combination G of the four matrices YᵀY, since the coordinate
products sum to zero on the full space. Restrict all inputs to
the proposed support. Then

    H = [ G  Mᵀ ]
        [ M   0 ]       has rank at most 2(b−5).

Indeed the five columns of L extended by zeros, together with
the last eight coordinate vectors, span a totally isotropic
13-space. In a basis beginning there the leading 13-square
block vanishes, leaving only b−5 other rows and columns.
The same rank bound applies to any principal submatrix. This
allows rejection before reaching the budget.

## Exhaustion through thirteen positions

[Driver](moments.py) · [Search](search.cpp) · [Transcript](expected.txt)

Enumerate all 81 patterns and all masks of the last eight
positions. The last seven rows of X vanish off these positions.
Project the masked tail modulo the span of the required merger
differences. Any forbidden identification among the seven rows
discards that case. This leaves 91 pattern and mask combinations.

For every pair requiring different answers within a suffix,
if its tail difference vanishes in that quotient the earlier
support must meet its earlier difference. Branch on an unmet
comparison, trying its available positions in descending order.
Exclude the already tried choices from later siblings. With
one position left intersect all outstanding requirements. If
comparisons run out first, allow every remaining extension.
Smaller supports can always be padded with earlier positions
of weight zero without changing the tail mask.

At budgets 12 and 13 start checking ranks two positions before
the budget. At 11 check only completed supports to compare to
D10. The four test counts include partial nodes and stop at
the first failed suffix.

| Budget | G₀ | G₁ | G₂ | G₃ | Completed survivors |
|---:|---:|---:|---:|---:|---:|
| 11 | 4,381 | 0 | 0 | 0 | 0 |
| 12 | 30,248 | 897 | 32 | 2 | 0 |
| 13 | 2,115,319 | 448,717 | 130,536 | 44,843 | 1 |

The remaining pattern is (0,0,1,1) on offsets

    1231 1238 1247 1273 1279 1280 1292 1294 1297 1298 1300 1303 1304

The four individual ranks are all 16. For G₀ + G₁ the rank is
**18**, exceeding the bound 16. The driver recomputes these
ranks by scalar elimination independently of the packed search.

## What higher moments can decide

For a completed suffix let N(a) count occurrences of output a.
A moment is the sum over the 243 rows of a monomial in the five
outputs, in the ternary field. Reduce exponents to at most two by
x³ = x. On the whole output space every moment of degree below
ten vanishes, by summing in a coordinate of exponent zero or one.

**Through degree four there are always false positives.** Fix any
pattern. Work in the kernel of M and set all eight tail weights
to zero, leaving dimension at least 308. This forces forbidden
collisions. Nevertheless one can choose five independent columns
there with every completed moment through degree four zero.

Suppose k ≤ 4 columns have been chosen. Seek the next in a
complement to their span, of dimension at least 304. Per suffix,
terms linear in the new output have at most 31 old monomials of
degree at most three (1+4+10+16). Terms quadratic in it have at
most 15 of degree at most two. The sum of equation degrees is
at most 4(31+2·15) = 244. These homogeneous equations have a
nonzero common zero. Indeed sum the product of (1−f²) over the
complement for all equations f. This counts common zeros modulo
three. Its degree is below twice the dimension so each monomial
sums to zero. The zero vector already contributes one solution.
This proves the induction. The construction imposes only merger
equalities and moments. It need not realize the specified
noncollisions.

**Through degree eight the remaining ambiguity is small.** The
reduced monomials form a basis of functions by interpolation in
each coordinate. Exactly six have degree above eight. Thus the
orthogonal complement of the monomials through degree eight has
dimension six and consists of the affine functions, since products
with them have degree at most nine. If all tested moments vanish,
N modulo three is affine. A nonconstant affine function takes
each value 81 times. Its least nonnegative lifts already sum to
243, giving exactly 162 distinct outputs. Constant zero allows
at most 81 outputs, constant two is impossible, and constant one
forces every count to be one. Therefore vanishing through eight
and **at least 163 distinct outputs** per completed suffix are
equivalent to bijectivity. Together with ML = 0 this decides a
given candidate on the large classes. The early parent classes
still require their own comparisons.

## Replay

Run `bash replay.sh` here with a little-endian host, C++17,
GMP, pkg-config, Python 3 and NumPy. An optional absolute path
to D6 rows skips generation. Only the 976 rows needed for the
lower bound are reconstructed. No new stopping rule or Lean
verification of the search is assumed.
