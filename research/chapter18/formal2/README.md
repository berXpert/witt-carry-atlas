# 18.4 · When can excess exceed the scale?

[Lean module](../../../lean/WittCarryAtlas/Binomial/Bound18.lean) · [Audit](Audit.lean) · [Double-zero argument, §3](../../arithmetic/astra/normalized-excess/README.md)

Base `92ef1aaefcf28d789741f2bdb8f623becc19fad2`. Lean 4.30.0.
All six results are in `WittCarryAtlas.Binomial.Bound18`.
The inputs are polynomials over $\mathbb F_3$. The assignment of
polynomials to specific words is external to this module.

## Conditional criterion

Write $N$ for removal of the first monomial, including its coefficient.
For the proposed entrance $v=ui$, $w=v00cc$, the intended inputs are
$z=N(A(u))$, $y=N(A(v))$, $x=N(A(v00))$, $U=N(A(w))$, $V=N(B(w))$.
In Lean the first two arguments of `Windows` are the **output** units
$U,V$. The five hypotheses are

$$
x(0)=1,\quad z(0)=1,\quad \operatorname{ord}(x-z^3)=s,\quad
U\equiv x^2 y^3,\quad V\equiv x^6\pmod{t^{s+1}}.
$$

Both congruences include degree $s$. For matching sign on the $8/7$
ray the normalized excess is $J=\operatorname{ord}(V^7-U^8)$.
The theorem `Windows.exceeds_iff` gives the exact test, including infinite
excess. Put $F=z^{26}-y^8$ and $c_s=[t^s] (x-z^3)$. Then

$$
J>s\quad\Longleftrightarrow\quad
\exists n\ge0,\quad s=3n,\quad \operatorname{ord} F=n,\quad [t^n]F=c_s .
$$

In particular a coefficient match alone does not suffice if an earlier
coefficient of $F$ survives. For $3\nmid s$, `Windows.bound` proves
$63J\le d$ given finite $J$ and $d=63s$. The missing Witt step is to
establish the five hypotheses and depths from the digit conditions.

The output comparison equals $x^{16}(x^{26}-y^{24})$ through $s$.
The factor $x^{16}$ is a unit. In `correction`, the difference
$D=(z^3)^{26}-x^{26}$ has order $s$ and coefficient $c_s$ because
$-26=1$ in the field. Now $x^{26}-y^{24}=F^3-D$. Frobenius puts
the first term of $F^3$ at three times the original index, preserving
the coefficient. This proves `collision_iff` for the reduced comparison.

## Scale six

The [entrance investigation](../entrance/) reports words
`102110220011` and `102110220022` with respective leading signs
$c=-1,+1$ for $B$. The independent **conditional** calculation
`scale_six` assumes only

$$
A=t^{378}U,\qquad B=c\,t^{432}V,\qquad c\ne0,\qquad
U\equiv1-t^8,\quad V\equiv1\pmod{t^9}.
$$

The inclusive raw cutoffs are 386 and 440. The lemma
`scale_six_units` gives first term $-t^8$ in $V^7-U^8$.
Thus $B^7-cA^8$ starts with $-c\,t^{3032}$, giving $J=8$ and
$63J=504>378$. These inputs refute the proposed extension of the
constant $1/63$ to all scales once the word computations are supplied.
This calculation does not require the entrance windows and says
nothing about divergence of $J/d$.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Bound18
lake env lean ../research/chapter18/formal2/Audit.lean
```

The build passed. Each theorem reported exactly
`[propext, Classical.choice, Quot.sound]`. Imports are
`WittCarryAtlas.Algebra.Order`, `Mathlib.Algebra.Polynomial.Expand`,
`Mathlib.Algebra.Field.ZMod` and `Mathlib.Tactic.Ring`.
