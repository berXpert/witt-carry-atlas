# Chapter 15.5 · Six ranges and recovery in Lean

Astra Lean · `codex/lean-15-ranges` · Cycle two · fetched `origin/main`
`d8274db691c6d17c6173d467377c583c0135b37d`.

[Recovery argument](../elliptic/recovery.md) · [Previous coefficient model](../cartierlean/README.md) · [Derivative recurrence](../derivative/README.md) · [Audit](audit.txt)

**Formal result.** For fixed $k$ the rational function $z(k,h)$ defined
by the normalized order formula is injective for all $1\le h<k$.
Consequently, **given the word-specific derivative formula and residue**,
equal first Cartier orders at the marked point imply equal placements.
The two readings may use different nonzero values of $\beta$ in
$y^2=s^3+\beta s$. The order is measured in $s=x-1$.

## What is proved

* [Bounds.lean](Bounds.lean) defines the two rational inputs $x(h)$
  and $y(h)$ by the normalized prefix recurrence and restart formula.
  The seeds for $x$ are $10/3,28/9,106/27,262/81$.
  For $h\ge4$, advancing from $h$ to $h+1$ divides $x(h)+6$ by
  three, with $1+3^{1+(h+1)/3-h}$ added to the numerator first
  when $h\equiv2\pmod3$. The integer exponents on reciprocals
  are nonnegative on the relevant branches. The induction
  `tight` strengthens $x<7/2$ to $x<19/6$ just before that extra
  increment. Thus `ratios` derives the ratio bounds internally.
* [Ranges.lean](Ranges.lean) and [Formula.lean](Formula.lean)
  define the score, split $v=k-h$ into the first three cases or
  $v=f+3J$ with $f\in\{4,5,6\}$, and verify equation (1) in the
  [recovery argument](../elliptic/recovery.md#summing-the-increments)
  for every such decomposition (`long`). For $k\ge9$,
  `in_band` locates the score and `separated` proves the six open
  ranges disjoint. The $J=0$, $h=3$ boundary uses $y(3)=0$.
  Within a long range the offset from its lower endpoint is
  $D/(3^f9^J)$ with $4<D<21$. Theorem `decay` compares any two
  indices $J<K$ even for different numerators. Hence equal scores
  imply equal widths and placements (`same_width`, `large`).
* [Recovery.lean](Recovery.lean) checks the smaller levels $2\le k\le8$
  directly on the formula by kernel decision over triples of elements
  of `Fin 9`. Theorem `injective` combines this with `large`, with no
  residue restriction on $k$. Theorem `one_point` composes the result
  with [derivative_law](../cartierlean/Cartier.lean).

## External inputs

For a coefficient sequence $u$, the hypothesis `ExactOrder k h u` is

$$
 \exists p,\quad \operatorname{First}(sA',p)\quad\land\quad
 p\equiv 1\pmod3\quad\land\quad p/3^k-6=z(k,h).
$$

Here $A=\sum_i u_i s^i$ and division in the last equality is rational.
The hypothesis is used for each of the two inputs. It contains no
assumption of distinct orders. The proof also assumes that both local
coefficient readings first survive at the specified common index.
The geometric interpretation, identification of $u$ with Witt carries,
derivation of the derivative recurrence from ghosts, and summation of
its increments to obtain `ExactOrder` are external to this module.
[Cycle three](../incrementslean/README.md) now formalizes that summation. The proof does
not rely on the second-exponent gap or its sign rule.

## Replay

From the worktree root with the pinned Lean 4.30.0 and Python 3, run

```sh
sh research/chapter15/rangeslean/check.sh
```

[The script](check.sh) compiles the previous coefficient source and the
four new proof files in a temporary directory with warnings as errors.
[Audit.lean](Audit.lean) checks dependencies of 19 theorems against
[the saved output](audit.txt). The only reported axioms are
`propext`, `Classical.choice` and `Quot.sound`. Only Lean's standard
library and the integrated coefficient model are needed.

As a separate finite check, [Compare.lean](Compare.lean) emits exact
numerators and denominators of $3^k(z(k,h)+6)$ and
[compare.py](compare.py) compares them with the integer
[predictor](../derivative/check.py). All 4,950 placements at
$2\le k\le100$ agree with denominator one. This checks translation
of formulas, with no new ghost computations. Neither proof imports
the comparison output.
