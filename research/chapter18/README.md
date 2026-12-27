# Chapter 18 · Witt arcs and normalized contact

[Roadmap](ROADMAP.md) · [First assignments](assignments.md) · [Previous study](../arithmetic/astra/normalized-excess/README.md) · [Chapter 17](../chapter17/README.md)

**How closely can a Witt arc follow one fixed binomial curve, relative
to its own order at the origin?** A long delay can come from changing
the parameter. We want to distinguish that effect from better agreement
with the curve.

## The measurement

Take a nonempty ternary word, including any padding digits. Use the
[Atlas response](../../README.md#the-experiment) to form the parametrized
arc $\gamma_w(t)=(A,B)=(U(w),U(w0)-U(w))$ over $\mathbb F_3$.
Write $A=\alpha t^d U$, $B=\beta t^e V$ with $U(0)=V(0)=1$.
Fix coprime $a\ge b>0$ and restrict to $(d,e)=(bg,ag)$, $g>0$.
For a fixed $\lambda\in\{1,-1\}$ pull back $y^b-\lambda x^a$.

$$
I_\lambda=\operatorname{ord}_t(B^b-\lambda A^a),\qquad
J=I_\lambda-ad,\qquad
\rho=J/d,\qquad I_\lambda/d=a+\rho.
$$

Here $d=\min(d,e)$ is the order of this parametrized arc. We measure
the pullback, without assuming that the parametrization is primitive.
Keep the curve fixed. Raising both exponents and the residual to a
third power would artificially triple the excess.

The matching sign $\lambda=\beta^b/\alpha^a$ gives
$J=\operatorname{ord}_t(V^b-U^a)$ by [normalization](../../lean/WittCarryAtlas/Binomial/Normalize.lean).
The other sign gives $J=0$. Keep identities separate from finite data.
The [identity theorem](../../lean/WittCarryAtlas/Binomial/Identity.lean)
excludes them here. The empty word at $(a,b,\lambda)=(4,1,-1)$
is a useful control with infinite contact.

## First geometric question

Choose integers $u,v$ with $bu+av=1$. Along the arc consider

$$
X=A^u B^v,\qquad Y=B^b/A^a.
$$

Negative powers are interpreted in the Laurent series field.
The orders predict that $X$ vanishes to order $g$ and $Y$ is a unit.
The curve now asks whether $Y$ approaches $\lambda$. Work out the
inverse monomials and justify the extension along the arc before
using the coordinates at the origin. The comparison to establish is

$$
\frac{\operatorname{ord}_t(Y-\lambda)}{\operatorname{ord}_t X}
=\frac{J}{g}=b\rho .
$$

At $8/7$ one can take $X=B/A$. Can the Witt recurrence force a bound
on this ratio? Arbitrary formal arcs need not satisfy that recurrence.

## What the examples establish

| Word or operation | $(d,e)$ | Matching $J$ | $\rho$ | Evidence |
|---|---|---|---|---|
| 10220011 | $(63,72)$ | 1 | $1/63$ | Lean seed |
| Append 011011 $m$ times to the seed | $18^m(63,72)$ | $9^m$ | $1/(63\cdot2^m)$ | [Lean family](../../lean/WittCarryAtlas/Binomial/Families.lean) |
| Insert $2n$ unit digits between 011 and 011 after the seed | $18\cdot3^n(63,72)$ | $9\cdot3^n$ | $1/126$ | [Proposed family, §3](../arithmetic/astra/normalized-excess/README.md) pending review |

The last two rows coincide at $m=1,n=0$. Increasing $m$ makes the
absolute excess grow while the normalized excess shrinks. Increasing
$n$ is predicted to preserve the normalized value.

[Prescribed cancellation](../../lean/WittCarryAtlas/Binomial/Prescribed.lean)
gives arbitrarily large finite $J$ at every such slope and either sign.
**Open** — for a fixed primitive slope and fixed sign, is there a
constant $C_{a,b,\lambda}$ such that $J\le C_{a,b,\lambda}d$ for every
nonempty word on that ray? Start with $8/7$, recording both signs
separately. Neither family settles the bound.
