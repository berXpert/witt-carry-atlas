# RR31 · Parent classes embed in the child quotient

Base `05d4b38460ddf8556bffed4414b15704ed580d18`. Use the 56
histories and common substitutions through absolute degrees
$6561+c,10935+c$, with child cutoff $c=36$ or $45$. Include the
[RR24 control](../../rr24/README.md) resetting the final pair to
zero on the equal-sign chart at 45. The parent cutoff is $c-3$.

## The child presentation

Let A be the [RR30 parent compatibility algebra](../../rr30/README.md)
and B the corresponding child algebra. Keep the notation
$X=U_0,Y=U_9,v=U_{27}$, with homogenizer Z, and put $a=-U_c$.
Set $\delta=1$ at actual 45 and zero in the other two cases. Then

$$
B\simeq A[a]/(a^3,\ aY,\ aX+\delta Xv).
$$

Projection takes the child grid and residual to their respective
parents, so each old equation stays an equation on its own side.
Thus old coordinates induce a map $A\to B$. Adjoining a suffices
because the grid equation eliminates the final V coordinate by
[RR23](../../rr23/README.md) and [RR24](../../rr24/README.md).
The field equation gives $a^3=aZ^2=0$.

For the remaining relations put $x=U_{-2187},s=V_{-2187},t=V_0$
and $b=V_{27}$. These raw residual equations hold pointwise

$$
a(Y+s-x)=0,\qquad
a(X-t)+\delta\big(bt+(v+x)X-(x+s)t\big)=0.
$$

The second uses the RR24 displacement identity at actual 45.
On the grid $s-x,t,V_3+x$ vanish and on the residual $V_3$ vanishes.
Hence $x,s,t$ are zero in B and the displayed equations give the
claimed relations.

Let $N=(X,Y)$ in A. Any monomial with positive a power and a factor
in N reduces to lower a power. Thus a spanning list consists of the
RR30 basis of A and the standard monomials for $A/N$ multiplied by
a and by $a^2$. The [checker](check.py) verifies independence and
spanning of the list in every degree through ten, when grid readings
fill all residual functions and no standard monomials remain. In
particular the presentation is exact and $A\to B$ is injective.
The vector space decomposition does not assert an A-module splitting
by the three displayed blocks. For instance $aX=-Xv$ at actual 45.

## Degree needed to glue

Let F be any [RR29 minimum support](../../rr29/README.md).
Restriction to F preserves the child quotient. Thus **every nonzero
parent class survives jointly in its given degree**, including every
nonzero element of the three-way intersection.

For a homogeneous parent polynomial f of degree d, gluing at cost j
means finding a single polynomial of degree at most $d+j$ vanishing
on the child grid and matching the affine readings of f on F. The
criterion is $Z^j[f]=0$ in B, equivalently in A by injectivity.
Indeed homogenizing a match makes the difference from $Z^jf$ an
equation on F, and a decomposition into a grid and an F equation
gives a match on setting Z equal to one. This allows the local
representatives to change while keeping the same prescribed readings.

Since the RR30 monomial basis pairs each Z-free monomial with its
Z multiple, $\ker(Z:A\to A)=ZA$ and $Z^2=0$. Every nonzero
separately vanishing class therefore needs **one extra degree** if
it is Z-divisible in A, and **two** otherwise. Use divisibility in A
even if the quotient by Z of the intersection ideal itself differs.
For cost two, an explicit affine match is $(V_3+x)^2f$ since the
factor is zero on the grid and one on the full residual. For cost
one write $[f]=Z[g]$ with g of degree $d-1$ and use
$(V_3+x)^2g$ plus the grid-equation part of $f-Zg$.

The [output](expected.txt) records the parent image ranks before
and after multiplication by Z. From this directory with pipefail
enabled run `python3 -B check.py /path/to/cuts | diff -u expected.txt -`
using the [RR28 census](../../rr28/census.py). The calculation uses
the RR28 ternary filtration and is external to Lean.
