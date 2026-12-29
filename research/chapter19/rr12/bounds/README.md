# RR12 · Why two directions cost at least thirty

Base `4418171b19f03284e98757802b870412baf89a27`, forecast `abd3273`.
This research argument uses the [RR11 projection](../../rr11/review/README.md)
of the entire cubic test space. Run
`python3 -B research/chapter19/rr12/bounds/check.py` from the root for the
[thirteen lower bounds](expected.txt). The check reconstructs all 27
projected words, within the million-pattern budget. The inequalities
below are mathematical arguments outside Lean.

Use weighted sums throughout. Write $x=U_{-2187}$, $a=U_{-729}$,
$s=V_{-2187}$, $w=V_0$, $D=U_0-V_6$, $q=U_9$ and $u=U_{27}$.
Use $A,B,C$ for the residual sums of $qu^2,qu,Du$. On the grid
$x=s=-a$ and $D$ is a unit. On the residual set $a=V_6=0$.

## Residual cost

Each of the fourteen RR11 buckets has zero mass. The two exceptional
depth-32814 buckets have zero first moment of $u$. For the others,
indexed by $(x,s,w)$, the replay gives all first moments simultaneously
with one free trit $k$ per test.

| Bucket | First moment of $u$ |
|---|---|
| $s=x$ | $kx+Cw$ |
| $s=-x$ | $-Bx-Cw$ |

For $C\ne0$ exactly eight moments are nonzero. For $C=0$, $B\ne0$
at least six are nonzero. Each costs two sites because mass vanishes.

Suppose now $B=0$ and $A,C\ne0$. On the residual set $q=(x-s)w^2$.
Testing $(x-s)u^2$ gives zero, since it vanishes on the grid and
has degree three. Thus the two buckets with $s=-x,w=0$ together
contribute $-A$ to that sum. At least one has nonzero second moment.
Both have zero mass and zero first moment. Two sites cannot suffice
since on two values $i,j$ we have $u^2=(i+j)u-ij$. This costs **three
additional sites**, bringing the residual minimum to at least 19.

## Grid cost

For $B\ne0$ or $C\ne0$ the [RR11 grid argument](../../rr11/review/README.md#lower-bounds-for-arbitrary-cubic-tests)
gives at least eight sites. Assume $B=0$, $A,C\ne0$ and at most ten
grid sites. Split the grid into four blocks indexed by $(x,D)$.

1. Block masses vanish by testing $a$ times $1,x,D,xD$. Block first
   moments of $u$ are $tD$ with $t\ne0$, since testing $au$ times
   $1,x,D$ kills the $x,1,xD$ components and the grid sum of $Du$
   is $-C$. Each block therefore needs at least two sites.
2. Each block has zero $q$ moment by testing $q,xq,Dq,aDq$.
   Indeed $q,Dq$ are bucket constants on the residual set. Block
   $q^2$ moments are proportional to $xD$ by testing $q^2,xq^2,Dq^2$.
   At least one two-site block exists. Its opposite weights and
   equal $q$ values force its $q^2$ moment to vanish, hence all four
   vanish. Interpolating on ternary $q$ now gives zero mass for each
   $q$ value in each block.
3. Consequently every block of size two or three uses a single $q$.
   At most one block can split, into two pairs of distinct $q$ values.
   In each fixed $x$ half the $qu$ moment vanishes by testing $qu,xqu$.
   The residual sum is zero by $B=0$ and the residual $xqu$ sum
   vanishes by negation of the bucket keys, since $q$ and the first
   moments are odd. Thus in a half with no split, the two blocks
   have the same $q$ value, say $h_x$, because their $u$ moments
   are opposite and nonzero.
4. If a block splits, the opposite half has constant $q$ and zero
   $q^2u$ moment. The residual $q^2u$ sum vanishes by negation.
   Testing $q^2u$ gives zero in the split half too. Together with
   zero $u,qu$ moments there, interpolation gives zero $u$ moment
   for each $q$ value in this half. Take $h_x$ from the unsplit block.
   Each pair away from $h_x$ has zero $u$ moment and mass, so its
   two $u$ values coincide and its second moment vanishes too.
5. We can therefore replace $q$ by $h_x$ in the grid sums of $Dqu$
   and $qu^2$. The residual $Dqu$ sum vanishes by negation since
   $Dq$ is an even bucket constant. Testing $Dqu$ yields
   $2t(h_1+h_{-1})=0$. Testing $au^2$ shows the two grid halves
   have equal $u^2$ moments. Their $qu^2$ moments therefore cancel.
   Testing $qu^2$ forces $A=0$, a contradiction.

This proves the extra grid cost of three, giving $19+11=30$ for
both exceptional directions. For $A$ alone the combined lower bound
of 15 uses [RR11's exclusion of supports below fifteen](../../rr11/README.md#4-why-shorter-completions-cannot-work).
