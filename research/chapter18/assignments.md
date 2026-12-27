# Chapter 18 · Cycle 1 assignments

[Notation](README.md) · [Roadmap](ROADMAP.md) · [Working agreements](../../AGENTS.md) · [Earlier research](../arithmetic/astra/normalized-excess/README.md)

**Historical brief.** Cycle 1 used the common base recorded in the [roadmap](ROADMAP.md). See the [results](README.md) before reusing these instructions.

## Start together

Vela records one fetched, integrated origin/main SHA for all three
workers. Check status, worktrees and branch names first. If this brief
is pending, read it from ../witt-vela-chapter18/research/chapter18/
and compare the integrated sources with the planning base. Resolve
divergence before starting. Create one new worktree per assignment.
No cycle 1 worker needs another worker's unmerged result.

| Owner | Branch | Sibling worktree | Exclusive output |
|---|---|---|---|
| Astra Researcher | `codex/astra-18-arcs` | `../witt-astra-18-arcs` | `research/chapter18/arcs/` |
| Vela | `codex/vela-18-returns` | `../witt-vela-18-returns` | `research/chapter18/returns/` and coordination |
| Astra Lean | `codex/lean-18-1` | `../witt-lean-18-1` | `lean/WittCarryAtlas/Binomial/Arc18.lean` and `research/chapter18/formal/` |

Each owner writes a README in the assigned research directory. Include
the base, reproduction commands, exact scope, failed guesses and open
assumptions. Commit locally and report branch, SHA and checks. Leave
shared indexes to Vela at integration. Keep publication and merge separate.

## Shared arithmetic controls

Read digits from low to high, retaining zeros. Put $w=$ `10220011`,
$S_c(x)=x0cc$ for $c=1,2$ with digit 2 representing $-1$. Test $w$,
$S_c(S_1(w))$ and $S_c(S_1(w)q)$ for all four two-unit strings $q$.
These are eleven words including the seed. Use $(a,b)=(8,7)$.

| Case | Predicted $(d,e,J)$ for matching sign | Inclusive input degrees for $A,B$ |
|---|---|---|
| Seed | $(63,72,1)$ | 64, 73 |
| No intervening units | $(1134,1296,9)$ | 1143, 1305 |
| Two intervening units | $(3402,3888,27)$ | 3429, 3915 |

Astra Researcher and Vela independently check these predictions. Save
word, $d,e,\alpha,\beta,\lambda$, first residual degree and coefficient,
$J$, reduced $J/d$, method and precision. Check both signs. Compute
through relative degree $J$ inclusive after stripping monomials.
Silence through $h$ gives $J\ge h+1$ only. Increase precision or record
an unresolved row. Do not count two wrappers of the same recurrence as
independent arithmetic. Astra Lean uses the seed and substitution as
controls, with no dependency on this census.

## 18.1 · Astra Researcher — Geometry of the arc

Derive the chart in the [overview](README.md) for every primitive ray.
Give its inverse and describe the point reached by the lifted arc.
Show how the original equation factors there. Track both signs,
the equal-order boundary, and exponents divisible by three. Explain
the distinction between parametrized contact and intersection with
a reduced image. Test whether the chart alone bounds normalized
contact by constructing comparison arcs outside the Witt constraints.

Implement a truncated unit-quotient calculation of $Y-\lambda$ using
fresh response coefficients. Compare against the direct residual on
the seed. Supply a deterministic script and expected rows for all
controls. State exactly how many coefficients division consumes.

## 18.2 · Vela — Independent review of the returns

Audit §3 of the earlier study against the
[Lean families](../../lean/WittCarryAtlas/Binomial/Families.lean)
and the underlying carry estimates. Freeze the predicted rows before
comparison with Astra. Use normalized polynomial powers without series
division. Identify any shared coefficient source.

For $T=S_1\circ S_1$, review the claim for $S_c(S_1(T^m(w))q)$
with arbitrary $2n$ units in $q$ and $m,n\ge0$. Check the sign
$\lambda=-c$, scale factor $18^{m+1}3^n$ and excess $9^{m+1}3^n$.
Track the strict precision inequality at each step, safety and both
endpoints $m=0,n=0$. Give a proof, a counterexample or the first
unsupported implication. Explain which claims survive without the
unreviewed general argument. Reconcile the two tables after both
commits, then propose the cycle 2 test based on the evidence.

## 18.3 · Astra Lean — Invariance under parameter substitution

Read [Normalize](../../lean/WittCarryAtlas/Binomial/Normalize.lean)
and [Order](../../lean/WittCarryAtlas/Binomial/Order.lean). Use
polynomials over $\mathbb F_3$ and substitution $t\mapsto t^k$ for
$k>0$, including $k=3$. Prove that substitution commutes with the
signed residual and multiplies finite first orders by $k$, preserving
their first coefficients. Handle the zero residual separately.

For $I=ad+J$ derive $I'=a(kd)+kJ$ and $J'd=Jd'$ with positive
depth. Specialize to the genuine Witt response pair before substitution.
The substituted pair need not come from a word. Include a seed corollary
or identify the missing bridge. Avoid division in natural numbers.
Keep the chapter independent of global safety and empirical tables.

From `lean/` run `lake build WittCarryAtlas.Binomial.Arc18`.
Check public results with `#print axioms` and record the output,
imports and theorem names. No proof placeholders. If blocked, report
the first unresolved lemma and the strongest compiling statement.
