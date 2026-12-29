# RR26 · Exactly 192 residual observations suffice at offset 51

[Plan](plan.md) · [Opposite chart](bounds/README.md) · [Independent review](review/README.md) · [Lean](formal/README.md) · [Replay](replay.sh)

**There are 3,888 minimum subsets of the 720 distinct residual observations.**
They share exactly twelve sites. The [explicit witness](witness.txt) is
one of 2,916 minima contained in the 384 parents used in [RR25](../rr25/README.md).
If only whole charts may be taken, the minimum rises to 396.

Base `dc7583bde3d581fefaecb57b141a7fd8fa5a38fe`. Keep the depth-32808
grid G fixed, with the same 56 silent histories, common ternary
substitutions and absolute cutoffs 6612 and 10986. We minimize over
arbitrary subsets F of the residual observations R, forgetting history
labels and multiplicities. We preserve the arithmetic defect in every
degree. The dimension of all residual readings can decrease.

## What must survive

In degree d let C be the readings of polynomials of degree at most d on
R, and K the readings of those vanishing on G. Restriction gives a
surjection from C/K to its counterpart on F. Equality of dimensions
therefore preserves the actual quotient. Equivalently, in homogeneous
coordinates every equation on F must lie in $I_G+I_R$ in that degree.
This is the [Lean criterion](formal/README.md). The numerical bounds
and classification below are finite research results.

For a lower bound in one chart, grant every observation outside it.
Enlargement preserves success by the surjections. After subtracting
an element of K agreeing off the chart, any lost class has a
representative supported entirely inside the chart. We can therefore
work with the two spaces of supported readings and add the necessary
counts for disjoint charts.

| Chart | Description | Available | Required in every minimum |
|---|---|---:|---:|
| O | Opposite signs at 32805 | 324 | 170 |
| E | Equal signs at 32805 | 24 | 8 |
| M | Mixed at 32832 and 32856 | 48 | 14 |
| T | Special at 32814 | 324 | 0 |

## Why fewer fail

Use $x=U_{-2187}, s=V_{-2187}, w=V_0, u=U_{27}, v=V_{27}, t=V_{51}$
and $D=v-sxu$ in the ternary field. Each key lists U then V at offsets
$-2187,-729,-243,-81,-27,0,3,\ldots,51$.

* **O.** In degree nine the full ranks are 718 and 717. Any dual
  functional detecting the surviving class, extended by zero from F,
  has weights $a+b xw$ on O with $a\ne0$. Hence F contains a complete
  half $xw=\pm1$ of size 162. In the other half project onto
  $(x,U_{27},U_{45})$. The [supported equations](bounds/README.md)
  in degrees two through four rule out all 31,824 seven-point
  projections, hence every smaller one. Of 43,758 eight-point
  projections, 18 work. Their lifts have $U_{18}=Jx,U_{36}=K_0x$
  for fixed trits, with $U_{45}=Ax$ or
  $(u,U_{45})=(Bx,C_0x)$, where $A\ne C_0$. This gives 162 layouts
  for each choice of half.
* **E.** In degree three the supported ranks are 18 and 17.
  Among 729 normalized dual representatives, the three smallest
  supports each have eight sites, given by $u=D+cx$ for a trit c.
* **M.** In degree four the supported ranks are 45 and 44. Among
  27 normalized representatives the only support of size at most
  fourteen consists of twelve sites with $x=-s,D=-t$. These alone
  and all 36 one-site extensions fail. Of 630 two-site extensions
  exactly twelve pass, adding a pair $p,-p$ with $x=s$.
  The [independent check](review/check.py) verifies both small charts.

Thus every preserving set needs at least $162+8+8+14=192$ sites.

## Attainment and classification

Take $xw=1$ on O and the eight extra sites in the other half with
$U_{18}=U_{36}=0$ and either $U_{45}=0$ or $U_{45}=u=-x$.
Use $c=0$ on E and add the pair $x=s,D=0,u=t=-x$ to the twelve
required sites of M. Take nothing from T. Exploratory deletion guided
the search. The [coordinate rule](witness.py) reconstructs the set
directly. Its [verified ranks](review/expected.txt) are

```text
degree    0  1  2  3   4   5   6   7   8   9  10
C         1 12 38 73 111 146 172 186 191 192 192
K         0  4 19 44  75 111 146 172 186 191 192
defect    1  8 19 29  36  35  26  14   5   1   0
```

The last row agrees with R. Both K spaces fill their respective
ambient reading spaces at ten, so all later costs vanish.

Normalize the extra M pair by choosing its member with $x=s=1$.
**A minimum layout works exactly when $c=z$ with $z=2u-v-t$ on that member.**
The O choices are independent. To see necessity, the linear form

$$
u+v+t-U_9+2z(x+s)+(1-c+z)U_{51}
$$

vanishes on O and on the selected E and M sites. Its class on the
full set is $(z-c)U_{51}$. Indeed x and s vanish modulo K in degree
one by the residual and grid equations, and the grid relations give
$u+v=-V_9-x$, $U_9+V_9=x$ and $t=-U_{51}$. The checker verifies
$U_{51}$ is nonzero in this quotient. Thus a mismatch loses a class
already in degree one.

For sufficiency [classify.py](classify.py) tests all
$2\cdot162\cdot3\cdot12=11,664$ combinations. Constants survive on
every nonempty set and either forced half suffices from degree five
onward. Exact ranks in degrees one through four give [3,888 successes
and 7,776 mismatches](expected.txt). Keeping T and O whole would
hide the mismatch, as all 36 small-chart combinations then pass.
Among the 15 nonempty unions of whole charts only OEM and OEMT pass.

Run `bash research/chapter19/rr26/replay.sh` from the repository root.
It regenerates the keys from the integer ghosts, checks the witness,
bounds, classification and Lean module. The smaller certificate also
gives an upper bound of 576 at 54 by the RR25 product argument.
Sharpness there remains open.
