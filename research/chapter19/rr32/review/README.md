# RR32 · Independent rank audit and a common quotient

Base `737af688d052bedaedd039b5a7ef1c442bf5616b`. Use the same
56 silent histories through absolute degrees $6561+c$ and $10935+c$
for $c=36,45$ and the [RR29 zero-shift control](../../rr29/README.md).
This calculation concerns the **full child** obstruction map.

## Independent rank audit

The [checker](check.py) regenerates the RR29 minimum supports from
the opposite-chart parameters and the two lists of equal and mixed
choices. It checks cardinalities and distinctness of all 2,484 sets.
For each model it computes full parent and child grid-reading bases
once with the [RR28 filtration](../../rr28/ops.py). It then masks
their columns onto the distinct projected parents in each slice
and onto each child minimum, respectively. This uses no elimination
on a compulsory subset.

Let $K_{r,d}$ be the local grid readings at slice $r$, and $K_d$
the joint grid readings. The selected sites have transverse
coordinate zero. Restricting any degree-d child grid equation to
$a=r$ gives a parent grid equation. Thus $K_d$ lies in the direct
sum of the local spaces. The obstruction dimension is

$$
o_d=\sum_{r=0}^2\dim K_{r,d}-\dim K_d.
$$

Subtract the [RR31 full kernel dimension](../../rr31/review/expected.txt)
in each degree. This works because a separately vanishing polynomial
class maps to zero in the obstruction quotient exactly when it is a
joint grid reading, hence already zero as a child class. The result
is the desired cokernel dimension. The image dimensions are inputs
from RR31. The rank calculation shares its trit primitives, census
and chart classification with the main calculation. All full grid
reading spaces are saturated by degree ten, so all subsequent
obstruction dimensions vanish.

From this directory run `python3 -B check.py /path/to/cuts | diff -u expected.txt -`
with pipefail enabled. The [output](expected.txt) gives dimensions
starting at degree zero. Each of the seven profiles gives just one
pair of obstruction and cokernel series.

## A common quotient with explicit classes

Restriction from a minimum to its compulsory opposite-sign half
surjects on the cokernel. Indeed a tuple of local grid readings on
the half extends by evaluating the same three grid equations on the
larger slices. Restriction also takes every realizable tuple to a
realizable tuple. This supplies a lower bound independent of the
additional sites.

On either half use the sign $x=U_{-2187}$ and k free parent trits
$U_{18},U_{27}$ with $U_{36}$ added at parent 42, so $k=2$ or 3.
The child adds $a=-U_c$. The checker verifies these product boxes
and that all coordinates are linear in the indicated variables.
Write $R_j$ for the reduced polynomials in the k trits of total
degree at most j, zero if j is negative. Reduction uses the ternary
field equations. The resulting monomials are independent on the box.

The parent grid readings on the half in degree d are

$$
R_{d-2}\oplus xR_{d-1}.
$$

Indeed the restricted linear grid equations are multiples of x,
including $V_3+x$ with value x, and the remaining higher generators
restrict to zero by the RR28 grid description. Multiply x by all
readings of degree at most $d-1$ and use $x^2=1$.

For independent local choices each of $1,a,a^2$ can carry this
whole space as coefficient. In the cokernel quotient out by tuples
realized by child polynomials of degree at most d. A term $a^i$
in such a polynomial allows coefficients in
$R_{d-i}\oplus xR_{d-i-1}$. The surviving terms therefore give

$$
xa\,(R_{d-1}/R_{d-2})\ \oplus\
xa^2\,(R_{d-1}/R_{d-3}).
$$

For instance $xa$ and $xa^2$ give the two degree-one obstructions
on the half. An explicit lift of a surviving monomial $xa^im$ uses
the local grid equations $r^i(V_3+x)m$ for $r=0,1,2$. Thus the
cokernel on every minimum has a quotient with series
$t(2+t)(1+t+t^2)^k$. The [computed dimensions](expected.txt)
exceed this series by the following polynomials, indexed by the
number of parents at zero.

| Zero-slice size | Excess |
|---|---|
| 38 or 74 | 0 |
| 32 or 68 | $t+t^2+t^3$ |
| 70 | $4t+3t^2$ |
| 64 or 66 | $4t+4t^2+t^3$ |

These excess terms are the dimensions of the kernel of restriction
to the compulsory half, by the surjectivity above.
