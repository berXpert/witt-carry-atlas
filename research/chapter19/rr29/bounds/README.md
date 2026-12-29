# RR29 · Equality on the opposite-sign chart

Base `0476aa402d502eb52f3b0d93436b436b4162e525`. At cuts 36 and
45 use the [RR28 supported spaces](../../rr28/bounds/README.md) and
the same zero-shift control. Grant every site outside O. The counts
here are local. Joint preservation requires testing the other charts
at the same time.

Write $x=U_{-2187},w=V_0,u=U_{18},v=U_{27},c=U_{36}$ and, when
present, $h=U_{45}$. RR28 forces one complete half $xw=\pm1$.
It occupies 18 sites per slice at 36 and 54 per slice at 45.
In the remaining half the only possible extras are as follows,
with all parameters ternary and $x=\pm1$.

* At 36 take $u=Jx,c=Kx$ for all six pairs $(x,v)$.
* At control 45 also require $h=Ax$ on those six.
* At actual 45 use those same six and add two points
  $v=Bx,h=Cx$ with $C\ne A$ and the same $u=Jx,c=Kx$.

Including both signs, the counts are $2\cdot9=18$,
$2\cdot27=54$ and $2\cdot27\cdot3\cdot2=324$ respectively.
The [check](check.py) verifies every layout through degree ten,
where the full grid-vanishing readings already span all functions.

## Why the coefficients force these layouts

Use the RR28 bases after multiplication by x. The degree-four
quotient reads the coefficient of $v^2$ among reduced polynomials
of degree at most three. Hence some weights on a successful selection
extract that coefficient. For each pair $(x,v)$ the weights sum to
one, by interpolation on the six pairs. For any other coordinate z,
the weighted sums of z in the six buckets annihilate
$1,x,v,xv,v^2$, since products of z with these monomials have zero
$v^2$ coefficient. The annihilator is spanned by x. With six points,
each bucket contains a singleton of weight one, proving the first
two cases.

Now take eight extras at actual 45. The weighted sums of h are $Ax$
for some A. Put $r=h-Ax$. Every singleton has $r=0$. In the
degree-three test a second functional extracts the h coefficient
on polynomials of degree at most two. It evaluates r to one and
xr to zero, so each sign contributes a nonzero amount to its
evaluation of r. Each sign therefore has a bucket with more than
one point. Exactly one bucket per sign is doubled.

Return to the degree-four weights. In each doubled bucket the
weighted first moment of r is zero. The weighted second moment
also vanishes there, by testing $r^2$ and $xr^2$ and using the
opposite signs of the double buckets. If the two values are i and j,
taking the weighted sum of $(r-i)(r-j)$ gives $ij=0$.
At least one value is nonzero. Hence the zero value has weight one
and the other weight zero. This forces six base points with
$r=0,u=Jx,c=Kx$ by the first-moment argument.

The degree-three h functional, unlike the degree-four weights,
is nonzero on both remaining points. Indeed its weights times r
sum to one and have zero x moment, so the two products are equal
and nonzero. Testing $vr$ and $r^2$ therefore gives opposite
values of v and of r at the two points. This gives the stated B
and C. Finally the functional kills both $u-Jx$ and $x(u-Jx)$.
These vanish on the six base points, so they must vanish at each
remaining point as well. The argument for $c-Kx$ is identical.

## Finite checks

For a second check at actual 45, project onto $(x,v,h)$ as in
[RR26](../../rr26/bounds/README.md). No seven projected points
pass and exactly 18 eight-point projections pass. On the template
$A=B=0,C=1$ the checker tests all $3^8$ lifts in one additional
coordinate and finds three. The coefficient proof above covers all
templates. See the [output](expected.txt) for the distribution of
extra points by slice $a=-U_{36}$ or $-U_{45}$.

Run `python3 -B check.py /path/to/cuts | diff -u expected.txt -`
with pipefail enabled after regenerating the RR28 cuts. The argument
and checks are external to Lean.
