# RR18 · Simultaneous omission changes in Lean

Base `d7d4c69cf3b5b85a6b898c829702b8c7ad4ccece`,
[forecast](../forecast.md) `08788a8`. The [Lean module](../../../../lean/WittCarryAtlas/RR18.lean)
uses Std and the [RR17 conventions](../../rr17/formal/README.md).
Run with the pinned toolchain from the repository root.

```sh
(cd lean && lean WittCarryAtlas/RR18.lean)
```

## A single omission

For a scalar component of a test, extend its weights by zero to
all three parameters $u=0,1,2$ of the ambient ternary line. With
zero mass, first moment $m$ and omitted parameter $r$, the weights
are uniquely determined by $w(u)=(r-u)m$. Theorems `pair_data`
and `unique` in `WittCarryAtlas.RR18` prove both directions.
Theorem `shift` gives the uniform weight change $(s-r)m$ at every
site when the omission moves from $r$ to $s$.

For three affine readings restricted to the line, write their product as
$$
F(u)=(a+iu)(b+ju)(c+ku),\qquad Q=ijc+ibk+ajk.
$$
Theorem `full_line` proves $F(0)+F(1)+F(2)=-Q$. Consequently
`effect` gives the change in the weighted moment as $-(s-r)mQ$.
Constant factors cover products of degree below three.

## Several omissions

On parallel lines the slopes $i,j,k$ agree, while the intercepts
$a,b,c$ can vary. Theorem `difference` sums the changes over any
finite list of moves. Theorem `compatible` proves that the product
moment is unchanged exactly when
$$
\sum_{\ell}(s_\ell-r_\ell)m_\ell Q_\ell=0.
$$
This tests one product and one scalar component at a time. It assumes
fixed lines and first moments. If other weights also change, their
contributions must be included separately. Arithmetic membership,
the permissible grid completions and the enumeration of omission
tuples remain external to Lean.
