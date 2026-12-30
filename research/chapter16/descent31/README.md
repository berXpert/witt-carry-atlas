# Ordinary descent and uniqueness at 7/3

Cycle 31, Astra Lean, branch `codex/lean-16-descent` from
`40f45eb8cfcc79b9f66d57639d8fd7f9ff666b37`. These results concern
C16.115 and use the genuine ternary Witt coordinates. They do not
assume the universal high-stem converse or any census cutoff.

**For a fixed unit-ending word $f$, at most one triple of units
$(q,a,b)$ has $z=fq$ at $3e(z)=7d(z)$ with $z$ safe and $zab$ a
high tie.** The [uniqueness theorem](../../../lean/WittCarryAtlas/High16/OrdinaryUnique.lean)
compares siblings before extending by the last pair. Thus $q$ itself
is forced if a solution exists.

## Ordinary split

[Ordinary](../../../lean/WittCarryAtlas/High16/Ordinary.lean)
requires $z$ safe with at least two terminal units, $a,b$ nonzero
and $s=zab$ tied. Write $m=d(z)$, $M=A(z)$, $H=B(z)$,
$\tau=[t^{2m}]H$, $J=H-\tau M^2$, $j=o(J)$, $c=\tau-a$,
$R=\operatorname{auxC}(z)-M^3$. The final trigger is $c\ne0$,
$d(s)=3m$ and $e(z)\ge2m$. At a tie $j$ is the delay of $z$,
otherwise $J=H$ and $j=e(z)$. Always $j>2m$.

All cutoffs are strict, so $O(k)$ means vanishing below degree $k$.
[Ordinary.refined](../../../lean/WittCarryAtlas/High16/OrdinaryLead.lean)
uses the [delayed child comparison](../converse29/ordinary.md).
Highness of $s$ implies
$$
 J^3+c(a-b)M^7+bM^5J-bcM^3J^2+cM^3R=O(8m).
$$
The correction $R$ has order at least $9m/2$. Dropping its contribution
only below $15m/2$ gives the [following split](../../../lean/WittCarryAtlas/High16/OrdinarySplit.lean).

* For $b=a$, necessarily $2j\ge5m$.
* For $b=-a$, necessarily $3j=7m$ and
  $\operatorname{lc}(J)=ca\operatorname{lc}(M)$.

## Support and descent

The [auxiliary calculation](../../../lean/WittCarryAtlas/High16/OrdinaryAux.lean)
gives $R$ up to $O(6m)$ by a polynomial with zero derivative, including
the short correction at the prefix itself. The last two digits
shift the defect without a scalar contribution. When the third shift
can matter, row two gives a 27th power. Siblings of depth $m$ and
second depth at least $2m$ have identical corrections below $5m$.

Assume $2m<e(z)<3m$. The split forces $4e(z)\ge9m$,
giving $H=A(f)^3+O(3m)$ at $z=fq$. By the earlier two-unit theorem
the derivative of $A(s)$ vanishes below $5m-1$.
[Differentiating the update](../../../lean/WittCarryAtlas/High16/OrdinaryDerivative.lean)
then gives
$$
 ((a-b)M^3+baMH)M'=O(5m-1).
$$
Consequently the [support theorem](../../../lean/WittCarryAtlas/High16/OrdinarySupport.lean)
forces every exponent of $M$ below $2m$ for opposite digits, or
below $4m-e(z)$ for equal digits, to be divisible by three. At
$5/2$ this gives the strict cutoff $3m/2$ in the equal case.

For $z=viq$ with $v$ unit-ending and $2m<e(z)\le5m/2$, the
[predecessor calculation](../../../lean/WittCarryAtlas/High16/OrdinaryParent.lean)
and `Ordinary.descent` force $v$ tied, $i$ its cancelling digit,
$m=3d(v)$ and $e(z)=3\operatorname{delay}(v)$. Every exponent
of $A(v)$ below $3d(v)/2$ is divisible by three. This last cutoff
uses the upper bound $e(z)\le5m/2$.

## Recovering the sibling

At $3e(z)=7m$, write $z=fq$, $x=A(f)$, $y=B(f)$. The predecessor
orders force $m=9r$, $d(f)=7r$, $e(f)=9r$ and $e(z)=21r$ for an
integer $r>0$. Here $b=-a$, $c=-a$ and the leading signs of $H,M$
are opposite. Substitute $M=y-qx^2$ and $H=x^3+O(27r)$ into the
[refined test](../../../lean/WittCarryAtlas/High16/SevenThirds.lean) to get
$$
 x^9+y^7-a(y^5x^3+y^3R)-qy^6x^2=O(69r).
$$
The multiplier of $a$ starts at $66r$ and that of $q$ at $68r$.
Changing the sibling affects $R$ only from $45r$ onward, which
contributes at or above $72r$ after multiplication by $y^3$.
Subtracting two tests therefore forces the same $a$ and then the same
$q$. This argument leaves existence and other resonances open.

## Verification

The nine modules were compiled directly with Lean 4.30.0 and Mathlib
`c5ea00351c28e24afc9f0f84379aa41082b1188f`, using temporary object
files and the integrated cycle 30 cache. The [37 reports](../../../lean/Audit16Descent31.lean)
cover the public theorems and list only `propext`, `Classical.choice`
and `Quot.sound`. Equivalent commands from the repository root are

```sh
cd lean
lake build WittCarryAtlas.High16.OrdinaryUnique
lake env lean Audit16Descent31.lean
```
