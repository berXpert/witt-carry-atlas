# Chapter 15.5 · From integer increments to one-point recovery

Astra Lean · Cycle three · `codex/lean-15-increments` · fetched base
`047be55ce10169cf1ab13f80f8565568ffd3112d`.

[Derivative recurrence](../derivative/README.md#formula) ·
[Range proof](../rangeslean/README.md) · [Cartier model](../cartierlean/README.md) ·
[Audit](audit.txt)

**Lean result.** For every $1\le h<k$, set $v=k-h$ and let $p(h,v)$
be the integer output of the [discrete recurrence](Increment.lean).
Lean proves
$$
 p(h,v)\equiv1\pmod3,\qquad
 \frac{p(h,v)}{3^k}-6=z(k,h),
$$
where $z$ is the [Cycle 2 normalized formula](../rangeslean/Ranges.lean).
At fixed $k$ the map $h\mapsto\lfloor p(h,k-h)/3\rfloor$ is injective.
These are numerical theorems without coefficient or ghost hypotheses.

## How the sum is obtained

The code uses $B=2\cdot3^h$. It writes $3B/2=3\cdot3^h$ in the
restart extra $E$. The internal order `u h n` has index $n+3$, starting
at $a_h+85B+E$. The internal extra occurs for $n\equiv1\pmod3$, at
step $j=n+3$. The terminal cases $v=1,2,3$ use the three short
formulas. At $v=n+4$ the terminal step suppresses its internal extra.
For $n\equiv2\pmod3$ it replaces the preceding extra by $2B3^{n+2}$.
In particular the natural subtraction is taken **after** including the
preceding step. The proof of `terminal6` cancels that extra exactly.

| File | Result |
|---|---|
| [Increment](Increment.lean) | `a_scaled` and `E_scaled` identify $a_h=3^h x(h)$ and $E=3^h y(h)$ with the normalized inputs. |
| [Blocks](Blocks.lean) | `u3` groups three internal increments. `terminal4`, `terminal5`, `terminal6` handle the three possible endings. |
| [Residue](Residue.lean) | `p_mod` proves residue one even for the short and compensated endings. |
| [Sum](Sum.lean) | `u_cast` proves the partial sum by induction on complete triples. |
| [Normalize](Normalize.lean) | `normalized` combines the three long endings with equation (1) in the [recovery argument](../elliptic/recovery.md#summing-the-increments) and checks the short cases separately. |
| [Placement](Placement.lean) | `numerical` proves injectivity. `exactOrder`, `predicted` and `common_order_iff` apply the integrated Cartier and range theorems. |

After $i$ complete triples the internal value divided by $3^h$ is
$6\cdot3^{3i+3}+R_i$, where
$$
 R_i=x-94/13-y/2+\tfrac{162}{26}3^{3i}+(9+3y/2)3^i .
$$
The base residual is $x+8+y$. The new extra divided by $3^h$ at each
triple is $162\cdot3^{3i}+(18+3y)3^i$. The compensated ending contributes
$4\cdot3^{3i+4}$ on this scale, giving the $4/9$ offset after normalization
at $v=6+3i$.

## What is still assumed

For a coefficient sequence $s$, the input from the Witt calculation
is now precisely `First (euler s) (p h (k-h))`. It asserts that the
first nonzero coefficient of the Euler derivative is at the predicted
integer. Lean derives the residue, the normalized equation and hence
the previous `ExactOrder` from this hypothesis.

For two such sequences at the same level, each with its own placement
and nonzero model coefficient $\beta$, `common_order_iff` proves that a
common first index of the two $Q_{0,\beta}$ readings exists exactly
when the placements agree. The forward implication uses
[one_point](../rangeslean/Recovery.lean). The reverse implication uses
[predicted](Placement.lean), which gives the first index and its
leading trit. Proving the derivative input from Witt ghosts and
identifying the coefficient model geometrically remain external.
No contact or second-exponent law enters this proof.

## Replay

From the worktree root with the pinned Lean 4.30.0 and Python 3, run

```sh
sh research/chapter15/incrementslean/check.sh
```

[The script](check.sh) builds the previous local and range sources
and all six proof files with warnings as errors. It compares
[34 axiom reports](Audit.lean) against the archive. Only `propext`,
`Classical.choice` and `Quot.sound` occur.

For a separate translation check, [Compare.lean](Compare.lean) computes
the integer recurrence on all 4,950 placements at $2\le k\le100$.
[The comparator](../rangeslean/compare.py) checks exact agreement
with the [Python recurrence](../derivative/check.py). This finite test
uses no new polynomial windows. It is independent of the kernel proofs.
