# RR32 · A common quotient forced by one half of O

Base `737af688d052bedaedd039b5a7ef1c442bf5616b`. Keep the [RR31
cuts](../../rr31/README.md) at 36 and 45, including the zero-shift
control at 45. At c the absolute degrees run through $6561+c,10935+c$.
Use the [RR29 minima](../../rr29/README.md) F with slices $a=-U_c$.

## Two obstruction maps

Work on the selected sites in filtered degree d. Let C be all child
polynomial readings and K those from child grid equations. Let L be the
sum of the three images of K masked onto individual slices. These are
the independent local grid readings, since all selected sites have
transverse coordinate zero and all three horizontal lifts of every
parent grid point occur on the child grid. Restricting a child grid
equation at fixed a therefore gives a parent grid equation, and every
parent grid equation lifts.

The obstruction space is $L/K$. The full child kernel is
$(C\cap L)/K$, mapping into it by inclusion. Hence the desired
cokernel on F is

$$
D(F) = L/(C\cap L) \simeq (C+L)/C.
$$

The [RR31 child calculation](../../rr31/review/README.md) gives its
dimension without forming the sum. Let h denote the series for the
parent intersection H, and use $k=2$ at 36 or $k=3$ at 45. Set

$$
P=t(2+t)(1+t+t^2)^k.
$$

Since the full kernel has series $h+tP$, and H injects by the
[parent embedding](../../rr31/bounds/README.md), the formulas in each
degree are

$$
\dim D(F)_d = \dim L_d - \dim K_d - [t^d]\bigl(h+tP\bigr),\qquad
\dim D_{\rm parent}(F)_d = \dim D(F)_d + [t^d]tP.
$$

Here the second map uses only H as its domain. These distinct
answers reflect the extra child classes involving a.

## Exact basis on the compulsory half

Fix the forced half $B\subset F$ of the opposite chart O at either
sign. On B, $x=U_{-2187}$ ranges through both signs, the tuple of k
old trits $(U_{18},U_{27})$ or $(U_{18},U_{27},U_{36})$ ranges freely,
and a is a further free trit. Every child coordinate is affine in these
parameters by the verified degree-one rank. Reducing $x^2=1$ and each
trit cube to the trit gives a unique polynomial with sign exponent at
most one and trit exponents at most two. Indeed this is interpolation
on a product of sets of sizes two and three. Reduction never raises
degree.

For a reduced monomial M in the k old trits, take the following
readings in degree d

$$
xM a^j,\qquad j\in\{1,2\},\qquad 1+\deg M\le d<1+\deg M+j .
$$

Each extends to L on F by using $(V_3+x)M r^j$ on slice $a=r$.
This vanishes on the parent grid and $V_3=0$ on the residual sites.
On B the reduced monomials all have degree greater than d, so they
are independent modulo C. Counting them gives series P. The
[checker](check.py) also verifies that on B they span by reducing
all masked grid readings against these monomials and the degree-d
readings through saturation. Thus $D(B)$ has series exactly P.
Restriction $D(F)\to D(B)$ is surjective since local grid readings
extend by the same three equations. The series P is a lower bound
on every minimum, with an explicit quotient realizing it.

For example at degree one use $V_3+x$ on the zero slice and zero
elsewhere. Its restriction to B is $x(1-a^2)$, which has reduced
degree three. In every degree from one through $2k+2$ at least one
basis element exists. Thus local obstructions outside the image occur
throughout that interval for every minimum.

## Checks

The [output](expected.txt) gives both formulas in degrees zero
through ten for one representative per sign and size profile, and
compares the child formula with direct elimination on $C+L$.
It includes the universal bound P. All later dimensions are zero
since K fills the readings by degree ten on each representative.
The [joint study](../README.md) addresses the entire population.
These checks use RR28 ternary operations and the RR31 dimensions.

After regenerating the RR28 cuts, run from this directory
`python3 -B check.py /path/to/cuts | diff -u expected.txt -` with
pipefail enabled.
