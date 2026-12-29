# RR12 · Why six directions cost at least thirty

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

Suppose now $A,C\ne0$ and put $\alpha=B/C$. The two buckets
$s=-x,w=-\alpha x$ have zero first moment. On the residual set
$q=(x-s)w^2$. Checking the three values of $w$ gives

$$
q=(1-\alpha^2)(x-s)-\alpha w\,1_{s=-x}
    +x\,1_{s=-x,\ w=-\alpha x}.
$$

Multiply by $u^2$ and sum. The first term contributes zero since
$(x-s)u^2$ vanishes on the grid and has degree three. The second
term contributes zero by the replay, which checks the weighted sum
of $w\,1_{s=-x}u^2$ on all 61 basis rows of the residual projection.
Thus the two specified buckets together contribute $A$ to the last
term. At least one has nonzero second moment.
Both have zero mass and zero first moment. Two sites cannot suffice
since on two values $i,j$ we have $u^2=(i+j)u-ij$. This costs **three
additional sites**, bringing the residual minimum to at least 19.

## Grid cost

For $B\ne0$ or $C\ne0$ the [RR11 grid argument](../../rr11/review/README.md#lower-bounds-for-arbitrary-cubic-tests)
gives at least eight sites. Assume $A,C\ne0$ and at most ten
grid sites. Set $Q=q-\alpha D$. Its residual $Qu$ sum is
$B-\alpha C=0$. Its residual $Qu^2$ sum is still $A$ since the
replay checks that $Du^2$ has zero residual sum. The replay also
checks zero residual sums for each of the following on the full
61-dimensional projection for every $\alpha$.

$$
Q,\ xQ,\ DQ,\ Q^2,\ xQ^2,\ DQ^2,\ xQu,\ Q^2u,\ DQu.
$$

Split the grid into four blocks indexed by $(x,D)$.

1. Block masses vanish by testing $a$ times $1,x,D,xD$. Block first
   moments of $u$ are $tD$ with $t\ne0$, since testing $au$ times
   $1,x,D$ kills the $x,1,xD$ components and the grid sum of $Du$
   is $-C$. Each block therefore needs at least two sites.
2. Each block has zero $Q$ moment by testing $Q,xQ,DQ,aDQ$.
   Block $Q^2$ moments are proportional to $xD$ by testing $Q^2,xQ^2,DQ^2$.
   At least one two-site block exists. Its opposite weights and
   equal $Q$ values force its $Q^2$ moment to vanish, hence all four
   vanish. Interpolating on ternary $Q$ now gives zero mass for each
   $Q$ value in each block.
3. Consequently every block of size two or three uses a single $Q$.
   At most one block can split, into two pairs of distinct $Q$ values.
   In each fixed $x$ half the $Qu$ moment vanishes by testing $Qu,xQu$.
   Thus in a half with no split, the two blocks
   have the same $Q$ value, say $h_x$, because their $u$ moments
   are opposite and nonzero.
4. If a block splits, the opposite half has constant $Q$ and zero
   $Q^2u$ moment.
   Testing $Q^2u$ gives zero in the split half too. Together with
   zero $u,Qu$ moments there, interpolation gives zero $u$ moment
   for each $Q$ value in this half. Take $h_x$ from the unsplit block.
   Each pair away from $h_x$ has zero $u$ moment and mass, so its
   two $u$ values coincide and its second moment vanishes too.
5. We can therefore replace $Q$ by $h_x$ in the grid sums of $DQu$
   and $Qu^2$. Testing $DQu$ yields
   $2t(h_1+h_{-1})=0$. Testing $au^2$ shows the two grid halves
   have equal $u^2$ moments. Their $Qu^2$ moments therefore cancel.
   Testing $Qu^2$ forces $A=0$, a contradiction.

This proves the extra grid cost of three, giving $19+11=30$ for
all six exceptional directions. For $A$ alone the two zeros in the
output mean that we impose no separate cost in either piece. The combined lower bound
of 15 uses [RR11's exclusion of supports below fifteen](../../rr11/README.md#4-why-shorter-completions-cannot-work).
