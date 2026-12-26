# 16.6 · Exact wire cost for the full response

Assume the [independence theorem](independence/README.md). Put each input
digit at a distinct point $x_i$ and the whole coefficient vector at a
single output point $y$ in the Euclidean plane. Use exact linear maps
at sites, one product of pairwise diagonal wires, and cost
$\ell\log_2 d$ for length $\ell$ and dimension $d$, as in the
[ATG preprint](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026).
Our exact-model argument needs no approximation theorem.

**Result.** The minimum cost is
$\log_2(p)\sum_i\|x_i-y\|$. It scales by $k$ for $k$ independent copies
with sites grouped. This holds over the prime field and for any integral
lift of the response matrix over the rationals or complex numbers, since
a minor nonzero modulo $p$ stays nonzero there.

**Upper bound and inverse.** Send one independent p-valued index from
each digit site to the output. Map the output basis vector indexed by
word w to its response vector. Independence gives a linear left inverse
on that site. Thus the response and the star of wires convert to one
another by local maps. The degree set of 16.3 suffices as the output.
For instance three ternary digits at unit distance from the output cost
$3\log_2 3$.

**Lower bound.** Across any line missing the sites, let s digits lie
opposite the output. The star has flattening rank $p^s$, since exactly
s independent wires cross. The inverse map proves the same rank for the
response. Local maps cannot increase cut rank, so the sum of log dimensions
of any realizing wires crossing the line is at least $s\log_2 p$.
For a fixed unit normal integrate this inequality over offsets. Each wire
contributes its absolute projected length times its log dimension.
Integrating normals over angles from zero to pi gives twice the Euclidean
length on both sides, proving the bound. Tensor powers multiply cut ranks.

This does not transfer a two-error approximation bound to the original
response. A tensor power of the inverse may amplify Euclidean error and
the inverse may introduce denominators. Separating coefficient positions
among multiple sites also changes the problem.

## 16.86 · A shorter output can have exactly the same planar cost

Keep one output point y. Select any coefficient window whose response
matrix still has full row rank. Projection produces the window from
the full tensor locally. Conversely the independent window rows admit
a linear map sending each one back to its original full row. Both
conversions act at y, so the sets of feasible wires coincide in the
exact model. In particular the [shortest windows](matched/README.md)
at lengths one through five have exactly the planar cost above.
At five ternary digits this replaces 729 output coordinates by 244.
The inverse argument applies over the prime field and to compatible
integral lifts as above. No conditioning or approximate-cost claim
follows.

A window that drops rank may still distinguish every input word.
For those windows the inverse argument needs a different hypothesis.
The [separating-line criterion](compress/README.md) can still certify
the minimum cost. For six ternary digits the center and a distant output
give different answers about the first deletion from [2,730].
