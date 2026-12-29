# RR27 · A sharp tripling law at offset 54

[Plan](plan.md) · [Witness](witness.txt) · [Ranks and equality proof](review/README.md) · [Displacements](bounds/README.md) · [Lean](formal/README.md) · [Replay](replay.sh)

**The minimum is 576 of 2,520 residual sites.** Every minimum is
a union of 192 complete lines parallel to the new grid direction.
There are **26,244** such sets preserving the full arithmetic defect.
No single offset-54 site belongs to every minimum.

Base `245636c3a609d2ac2d89170f5dfbf2c9ab10b749`. Keep the 56 RR5
silent histories under common ternary substitution, through absolute
degrees 6615 and 10989. Count distinct observations, with the full
depth-32808 grid fixed. Preservation means the restriction map on
the compatibility quotient is an isomorphism in every degree. It
need not preserve the space of residual readings.

## Why tripling is exact

Write p for the offset-51 parent. In [RR25 coordinates](../rr25/README.md)

$$
a=-U_{54}-V_{18}+V_6,\qquad b=U_{54}+V_{54}+V_{18}-V_6
$$

the grid has b zero and a free. The 192 parents of the
[RR26 witness](../rr26/witness.txt) carry all three values of a
at b zero. Lifting those parents gives the [576 raw keys](witness.txt),
each listing U then V at offsets $-2187,-729,-243,-81,-27,0,3,\ldots,54$.
The [direct ranks](review/expected.txt) on this lift and on the
entire residual set give identical costs from degree zero through twelve

```text
1 9 28 56 84 100 97 75 45 20 6 1 0
```

In both cases the readings vanishing on the grid fill all residual
functions at twelve. Thus all higher costs vanish.

For the converse take **any** preserving subset. Project its slice
$a=r$ to distinct parents, forgetting b. If a degree-at-most-d
polynomial f vanishes there, then $f(p)((a-r)^2-1)$ vanishes on
the selected set. By the [restriction criterion](../rr26/formal/README.md)
it agrees on the full residual set with a grid equation of degree
at most $d+2$. At b zero take the quadratic coefficient in a,
equivalently the negative sum over the three trits. This lowers the
degree bound by two, gives zero on the old grid, and recovers f on
the 192 witness parents. By RR26, f already vanishes in the full
parent quotient. So **each slice preserves the entire parent defect**.
Each needs at least 192 parents, proving $3\cdot192=576$ is sharp.

The same argument works with $a-L(p,b)$ for every linear form L.
At equality all such slices contain exactly 192 sites with distinct
parents. Fix one selected site and let m count sites with its same
$(p,b)$. Averaging the size of the slice through it over L gives
$192=1+(576-m)/3$, since each site with a different $(p,b)$ occurs
with probability one third. Hence $m=3$. Partial lines cannot occur
in a minimum. This reasoning applies whenever a minimum parent
certificate lifts horizontally in the stated ternary product model.

## Which lines can occur together?

1. The zero-a slice gives an RR26 minimum. The [census](census.py)
   and [comparison](compare.py) check all 3,888 parent minima.
   Exactly 2,916 admit complete lines over every parent.
2. On each of those sets 170 opposite-sign parents force b zero.
   The other 22 each admit three values before compatibility is imposed.
   The [supported rank tests](bounds/README.md) impose 11, 7 and 2
   successive independent constraints in degrees four, three and two.
   Exactly two free trits remain. With $x=U_{-2187}$ and $s=V_{-2187}$,
   the displacement over each parent is

$$
b(p)=\alpha(U_{51}+V_{51})+\beta(s+x),\qquad
\alpha,\beta\in\mathbf F_3.
$$

3. Both readings come from linear grid equations, so subtracting the
   displacement fixes the grid and reduces to the zero lift. The nine
   choices are distinct on each parent set. This gives
   $2,916\cdot9=26,244$ minima. The [enumeration](expected.txt)
   verifies availability and empty intersection. Even the twelve
   indispensable RR26 parents can occur at different heights.

## Evidence and scope

Run `bash research/chapter19/rr27/replay.sh` from the repository root.
The replay regenerates the integer ghost census, compares every fiber
with the RR25 chart model, repeats the RR26 lower bounds and
classification, checks both lifted rank sequences and the displacement
constraints, and runs [Astra Lean's proof](formal/README.md).
Lean proves the slicing implication and conditional injection of 576
indices into any preserving set. The carry model, parent bound,
attainment, tilted-slice argument and enumeration are external research
results. The proof uses a horizontal certificate. Whether a comparable
law holds at cuts with nonzero product correction remains open.
