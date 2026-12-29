# RR14 · Three realizable allocations on 37 sites

[Chapter 19](../README.md) · [Forecast](forecast.md) · [All decisions](allocations.txt) ·
[Grid proof](grid/README.md) · [Witnesses](rows.txt) · [Review](review/README.md) ·
[Lean](formal/README.md)

**Exactly three of the 31 RR13 allocations occur.** Each concentrates
four extra grid sites in a single direction and one each in two others.
All three can be realized with the same 23 residual sites and weights.

| ID | Four extra sites | One extra site each | Witness rows |
|---|---|---|---|
| 01 | 001 | 101, 102 | 1–3 |
| 18 | 011 | 111, 122 | 4–6 |
| 26 | 012 | 112, 121 | 7–9 |

All unlisted directions in each row attain their individual minima.
In particular every optimal union attains exactly ten of the thirteen
[RR12 costs](../rr12/README.md). The coordinates are fixed throughout.
Each label gives the residual pairings $(A,B,C)$ with
$(U_9u^2,U_9u,U_0u)$, where $u=U_{27}$.

Base `c4539d6c32496af15fc23b728f7596782e4f4574`. The [forecast](forecast.md)
at `e18f4ab` predicted the shape but left its realizations open.

## Recovering the grid columns

By [RR13](../rr13/README.md), three independent tests on 37 sites use
14 grid points. Normalize the basis to 100, 010, 001. Each occupied
grid site gives a nonzero column of three weights. Let $m_t$ count
columns proportional to t and let $g_d$ count grid sites used by
the linear combination with coefficients d. For each projective t,

$$
m_t=14-\frac13\sum_{d\perp t}g_d.
$$

On this four-direction line, a column of type t contributes zero.
Every other column vanishes once and contributes three. The
[Lean proof](formal/README.md) formalizes the count and inversion.

The thirteen grid minima sum to 120 and the actual incidence count
is 126. Distributing six additional incidences gives 18,564 possibilities.
Exactly 31 pass the line count. The [table](allocations.txt) numbers
them in lexicographic order of the sorted six labels with repetition.
Its final thirteen columns are the recovered multiplicities, in the
same normalized order as the directions. The [classifier](classify.py)
also checks that they give back the original supports.

## Excluding 28 cases

The [grid argument](grid/README.md) groups sites by
$(x,D,q)=(U_{-2187},U_0-V_6,U_9)$. It forces four pairs and two
triples. Each group has zero vector mass and nonzero first moment of u.
The A weights vanish on pairs and are constant and nonzero within
each triple. This gives three successive tests.

| First failed condition | Table label | Excluded |
|---|---|---:|
| The 100 grid support equals six | `A-size` | 11 |
| Each column type with first entry zero occurs evenly often | `odd-pair` | 15 |
| Each type with first entry nonzero occurs at most twice | `repeat-triple` | 2 |

Indeed a pair has opposite columns. Within a triple, proportional
columns must be equal because their first entries agree and are nonzero.
If two agree, zero mass forces all three equal. Then their first
moment vanishes because u runs over the full ternary field. This
contradicts the grid argument. Each triple therefore contributes
at most one copy of any type. This last condition eliminates IDs
16 and 17, each of which would require three columns of type 100.

## Realizing the survivors by moving along lines

Start with the [RR13 basis](../rr13/rows.txt). On the grid blocks
$D=x$, put $y=V_9/x$. Choose a value to omit, successively 0, 1, 2.
For every site p there with that value, replace its weight by its
negative at each of the two other points on the line through p with
direction $(-1,1,-1)$ in $(U_9,V_9,V_{27})$, zero elsewhere.
Combine coincident weights modulo three. This keeps u fixed and
preserves the grid equations. The [generator](construct.py) leaves
the other blocks and R unchanged. Omitting 2 reproduces RR13.

Why does this preserve cubic annihilation? For each removed weight
the change is its negative times the **whole** line sum. Summing a
cubic along a fixed ternary direction gives an affine function of
the base point, since only the quadratic parameter coefficient
contributes. In each starting test the weights selected for removal
annihilate affine functions. For 100 they form a constant full
u-line or are empty. For 010 and 001 each nonempty selection consists
of an opposite-weight pair and its pointwise negatives with unchanged
weights. The total mass and all first moments vanish. This proves
the cancellation, and the residual pairings are unchanged.

## Reproduction and scope

Run `bash research/chapter19/rr14/replay.sh` from the root.
The [independent audit](review/README.md) verifies all 39 combinations
on the RR8 image, including 212,784 moment checks. Only three complete
witness triples were needed. The exclusions apply to arbitrary optimal
unions by the RR12 moment equations and RR13 optimal split. These
arithmetic arguments and the certificates remain external to Lean.
The result classifies support allocations, leaving the geometry of
the individual unions open.
