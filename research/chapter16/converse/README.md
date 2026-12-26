# Three-digit tests for a first nonstandard descent

Use the [simultaneous induction](../../../exploration/growth.md) on paths
before a first exceptional zero. All statements below are paper results
on that domain. The three-unit conclusions in particular apply without
that restriction to entirely zero-free words. Write $x=d(z),h=e(z)$
and let $O(k)$ denote series of order at least $kx$. Digits a,b,c are
units in $\mathbb F_3$. A descent means $d>e$.

A descent must end with cancellation at a unit-ending tie. Indeed a zero
has second order above twice the first, as does a unit child of an R
parent with $h<3x/2$. A unit child of a zero-ending parent always has
second order above the first. For the remaining R parents the second
order becomes $3x$ and the first is at most $2x$ except at cancellation.
A single unit after a zero cannot produce descent, so we need only
three units or a zero followed by two units. For words shorter than
three digits the only possible delayed children of unit-ending ties
are 11 and 22, both of orders $(5,6)$.

## Three units

Suppose zabc descends. A unit step from an R word yields a tie exactly
when its input second order is $3/2$ times the first. Thus za must have
this ratio. By the growth transitions the possibilities are

* R with $h\ge 2x$, and $X=B(z)-aA(z)^2$ of order $2x$.
  Set $M=A(z)$.
* Z with $z=v0$, $e(v)=x\le d(v)$ and v in R. Set $M=B(v)$ and use
  the same X. Indeed $d(za)=2x$, so $e(za)=3x$ requires $P(z)=3x$,
  forcing the stated condition. The empty prefix has $P=4$.

In both cases za has orders $(2x,3x)$ and zab has $(3x,6x)$.
Write $c=[t^{2x}]X$ for the only possible cancelling sign, and
$J=X-cM^2$, $j=\mathrm{ord}(J)>2x$. Then $e(zabc)=9x$.
The following are the **only surviving tests** for descent.

| End signs | Required input |
|---|---|
| $b=-a$ | $3j=7x$ and $[t^j]J=ca[t^x]M$ |
| $b=a$ | $2j\ge5x$ |

In R, j is the delayed child order at a tie, or h if $h>2x$.
In Z put $N=A(z)$ and $\delta=\mathrm{ord}(N^2-M^2)-x$.
Here $N=A(v)+M$ has order x and its leading coefficient agrees
with that of M up to sign. Since $h\ge3x$ and $c=-a$,
$j=x+\delta$ if $\delta<2x$, otherwise $j\ge3x$.
For $d(v)>x$ we have $\delta=d(v)$, and at equality
$\delta=\mathrm{ord}(A(v)-B(v))$. In particular **a descent with
$d/e<4/3$ cannot give another descent by appending 0abc**.

### Proof

Write $N=A(z)$ also in R. In both cases $C(z)=M^3+O(9/2)$
by growth, using the zero comparison at v in Z. Thus
$Y=B(za)=M^3+aN^4+O(9/2)$, and $C(za)=X^3+O(9)$.
The [unit identity](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
gives $A(zab)=Y-bX^2$, $B(zab)=X^3+O(8)$.
This forces c by the leading term. Expanding gives
$$
A(zabc)=J^3+cM^3(aN^4-bX^2)+O(15/2).
$$
The two fourth-weight terms inside the parentheses have the same
leading monomial before their signs. When $b=-a$ the second summand
has order $7x$ and leading coefficient $-ca[t^x]M$, proving the
first test. When $b=a$, the difference $N^4-X^2$ has order at
least $2x+j$ in R by factoring with $X=cM^2+J$. In Z its order
is at least $5x$ since $X=B(z)-aN^2$. Thus for $j<5x/2$
the cube is alone at $3j$. This proves the second test.

## A zero followed by units

At z0bc the second order is always $6d(z0)$ by the unit transitions.
The [growth reduction, section 3](../../../exploration/growth.md#3-which-triples-still-need-work)
computes the actual first orders away from three boundaries.
Comparing those orders to $6d(z0)$ leaves the following list.
In particular the cases of first order exactly $6x$ give equality.

* R with $h=2x$ gives precisely the
  [known descent](../guard/descent.md), $b=c=-[t^{2x}]B(z)$.
* Z requires $z=v0$ with v in R and $3d(v)=4e(v)=4x$.
  Necessarily $b=c=[t^{d(v)}]A(v)$. Indeed the two terms at
  $6x$ in the repeated-sign formula are $A(z0)^2 A(v)^3$
  and $-b B(z0)^2$. This obstruction already needs a prior descent.
* R with $3h=4x$ requires $b=[t^h]B(z)$ and $c=-b$.
  Write $A=A(z),B=B(z),T=A+B$. It requires
  $$
  B^3-(b+B)T^4-T^5+B^2T^3=O(6).
  $$

For the last claim put $K=B(z0)=A^3-ABT+O(4)$ and use
$C(z0)=B^3+O(6)$. The coefficient at $4x$ is $[t^h]B+b-c$,
forcing the displayed signs. Now the response is
$B^3-bT^4+T^5+T^2 K+O(6)$, giving the stated condition.
Below $13x/3$ it simplifies further to $B^3-bA^4$.

If the parent of this R stem is itself R of depth r, it must be a
tie with raised child $x=9r/4$, since the second order is $3r$
and the unraised child would have depth at most $2r$.
Hence $B^3=A(\mathrm{parent})^9+O(13/3)$ by the unit formula.
In particular every exponent of A below $4x/3$ must be divisible
by nine. To see this, $9\mid x$ and the first offending exponent
$x+i$ would persist at $4x+i$ in $A^4=A^3 A$, contradicting the
ninth power. If the parent is Z of depth r, then $x=2r$ and its
P must be $8r/3$. This forces a preceding equal pair of depth
$8r/9$ rising to r on zero by the definition of P and the zero rule.

## Replay

Run `python3 research/chapter16/converse/check.py /tmp` with
[atlas1 through atlas12](../predict/README.md) in /tmp.
The [check](check.py) uses only orders, omitting the leading-sign
test on J and retaining all Z equal-pair cases. It checks the
predicted exact orders in excluded three-unit cases. Across stem
lengths 1–9 the filters discard 15,720 of 26,884 raised R children
and 472 of 696 raised Z children. All 492 R stems with $3h=4x$
fail the opposite-sign test already below $13x/3$, the largest
observed ratio being $38/9$. All 9,122 strict descents in the
endpoint tables come from the known sign rule. See [output](results.txt).

The filters are necessary conditions. Neither the remaining
three-unit tests nor the two exceptional zero configurations
are ruled out at arbitrary length.
