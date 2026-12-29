# RR35 · Three coordinate orbits at offset 45

[Plan](plan.md) · [Explicit substitutions](bounds/README.md) · [Independent invariant](review/README.md) · [Presentation check](check.py) · [Results](expected.txt) · [Lean](formal/README.md) · [Replay](replay.sh)

**Every pair of actual minima with the same zero-slice size gives
equivalent graded modules. Different sizes give inequivalent modules.**
The 486 fixed-coordinate classes of [RR33](../rr33/README.md) therefore
give exactly three orbits. They are already distinguished by the
multiplication map from degree one to degree two.

| Parents at zero | Minima | Fixed classes | Orbits | Representative slopes $(A,C)$ | RR33 table | Rank-three directions |
|---|---:|---:|---:|---|---:|---:|
| 64 | 324 | 54 | 1 | $(1,-1)$ | 22 | 6 |
| 66 | 324 | 108 | 1 | $(1,0)$ | 19 | 12 |
| 70 | 324 | 324 | 1 | $(0,1)$ | 1 | 27 |

Base aa4e54ddb8c085d00ba480fd78ec25f694aa4f33. We take all 972
[RR29 minima](../rr29/README.md) at actual 45, with the same 56
histories through absolute degrees 6606 and 10980. We allow an
invertible ternary linear substitution L on the 43 child variables
fixing Z, and graded linear bijections T satisfying
$T(ym)=L(y)T(m)$ for every variable y in every degree. This is a
classification of the modules. The substitution need not preserve
the ambient grid or the order of jet cutoffs.

## Why one representative suffices

Use [RR34 notation](../rr34/review/README.md). The canonical choice
has compulsory sign one and $J=K=B=i=0$. Let u be A if nonzero,
otherwise C. Then $u^2=1$ and the new slopes are $(uA,uC)$.
The key is to change the equal chart at the same time. Put
$o=-U_9$, $E=-s-x$. These are x restricted to the opposite and
equal charts respectively. The essential formulas are

$$
x'=x+(u-1)E,\quad s'=s+(u-1)E,\quad w'=\sigma w,\quad
v'=u(v-Bo+iE),\quad t'=ut .
$$

Subtract $Jo,Ko$ from $U_{18},U_{36}$. On the equal chart the
carry shift $t=\delta x$ survives because $x'=ux$ there. On the
opposite chart x stays fixed and the pair moves to $v'=0$.
The [full map and inverse](bounds/README.md) include every unused
coordinate. They fix Z and give bijections on the 184 selected sites.

Pullback preserves ordinary polynomial readings in every degree.
It also preserves the span of the six degree-one readings
$t^j(x,s,w)$ for $j=1,2$, since the change on $(x,s,w)$ is
invertible. Thus pullback descends to the quotients and intertwines
multiplication. [RR32 generation](../rr32/README.md) gives the
entire module. To map between any two supports in the same row,
compose the first normalization with the inverse of the second.

## Why the representatives cannot coincide

For each one-dimensional subspace $[m]\subset M_1$, measure
$\rho([m])=\dim(S_1m)$, where $S_1$ spans all linear forms.
An equivalence takes $S_1m$ onto $S_1T(m)$ and permutes the
$(3^6-1)/2=364$ directions. The [independent audit](review/README.md)
computes all 353,808 ranks directly from the readings. The last
column above counts directions with $\rho=3$. The three different
counts separate the orbits even if Z is allowed to move.

In particular the equal Hilbert series at 64 and 66 conceal
different multiplication already before the [RR34 cubic](../rr34/README.md).
As a second separation, 70 has a smaller degree-two dimension,
and only 64 has a minimal cubic.

## Independent verification from presentations

The [polynomial checker](check.py) uses the committed [catalog](../rr33/catalog.csv)
and [relations](../rr33/presentations.txt) without evaluating any
sites. For each representative it spans the degree-d relations
by all 43 variable multiples of the degree-$(d-1)$ basis and the
new relations, for $d=2,3,4$. Monomials are sorted before sparse
elimination. For every catalog entry it checks inverse substitutions
on variables and generators, then transports every source relation
into the representative and tests membership. In RR33 generator
order the pullback of the representative generators is

$$
(e',g',h')\mapsto u(e+(1-u)h,\ \sigma g+(u-1)h,\ uh),
$$
$$
(f',i',j')\mapsto(f+(1-u)j,\ \sigma i+(u-1)j,\ uj).
$$

The checker uses the inverse for relation transport. All 247,212
tests pass, counting repeated tables once per minimum. These relations
generate by RR33, so the map descends. Invertible generator change
gives surjectivity and the equal graded dimensions within each row
give injectivity.

[Lean](formal/README.md) proves the general implication from
reversible substitutions, site maps and generator compatibility
to graded quotient equivalence. The concrete maps, ranks and
classification use finite checks outside Lean. No other offset or
zero-shift control is included.
