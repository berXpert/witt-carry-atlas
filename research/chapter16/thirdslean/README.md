# At most one high tied triple on the 4/3 boundary

Cycle 30, Astra Lean, branch `codex/lean-16-four-thirds` from
`00cc959a1a4ec78aa3c07050770d78cf041bdea3`. This continues the
[short-window entry comparison](../entrylean/README.md) for C16.115.

[Thirds.Case.unique](../../../lean/WittCarryAtlas/High16/ThirdsUnique.lean)
proves that for each safe unit-ending word $v$ with $3e(v)=4d(v)$,
**at most one** triple of units $(p,a,b)$ makes $v0pab$ a high tied
stem. This includes both choices of $p$ and all word lengths.
The proof uses the Witt polynomials over $\mathbf F_3$ with no
enumeration of prefixes. Whether a triple can exist remains open here.

## Prefix conditions

Write $d(v)=x=3r$, $e(v)=4r$, $\ell=\operatorname{secondSign}(v)$,
$X=A(v0)=A(v)+B(v)$, $V=B(v0)$ and $D=B(v)^3-\ell X^4$.
All cutoffs below are strict, so $O(k)$ denotes vanishing in degrees
less than $k$.

The [common test](../../../lean/WittCarryAtlas/High16/ThirdsGrid.lean)
for a high tied stem requires

* $D=O(14r)$,
* every nonzero exponent of $X$ below $5r$ divisible by three,
* $[t^{14r}]D=0$ if $b=a$, and $[t^{14r}]D=-\ell$ otherwise.

Here $t$ is the polynomial variable. Failure of either of the first
two conditions rules out every triple at that prefix. The support
test divides the comparison of $\ell X^4$ with a cube by $X^3$,
which has order $9r$.

## Proof and digit recovery

The opening $v0p$ need not be tied. Its [trigger](../../../lean/WittCarryAtlas/High16/ThirdsWords.lean)
is $p+\ell$, and a tie occurs exactly when $p=\ell$. At a tied final
stem the trigger is $c=p+\ell-a\ne0$ with $ca=p\ell$. Put
$M=A(v0p)=V-pX^2$ and $J=B(v0p)-(p+\ell)M^2$.
The [opening calculation](../../../lean/WittCarryAtlas/High16/Thirds.lean)
gives $J=D+X^5-(1+p\ell)X^2V+O(6x)$.
The [delayed comparison](../../../lean/WittCarryAtlas/High16/ThirdsModel.lean)
identifies the delayed child through the strict cutoff $16x$ with

$$
J^3+c(a-b)M^7+bM^5J-bcM^3J^2.
$$

Highness requires this expression to agree with $X^{15}$ below $16x$.
Keeping terms through degree $14x$ gives the common test above.

* [Equal digits](../../../lean/WittCarryAtlas/High16/ThirdsEqual.lean)
  force $J=O(5x)$. At degree $15x$, the cubic and linear terms in the
  leading coefficient of $J$ would cancel if $a=p$, leaving the nonzero
  contribution of $X^{15}$. Thus $a=-p$, and $c\ne0$ forces the triple
  $(-\ell,\ell,\ell)$.
* For [opposite digits](../../../lean/WittCarryAtlas/High16/ThirdsJet.lean)
  write $W=X^3-V$, $s=pa$, $u=p\ell$. The proof obtains
  $o(W)=10r$ from the leading product $A(v)B(v)X$. The comparison
  becomes
  $$
  D^3+\ell X^{14}-\ell X^6D^2+sX^{10}D+
  (u-us-1)X^{15}+(u+s(1+u))X^{12}W=O(47r).
  $$
  When two triples pass, subtract the equations. The three remaining
  polynomials $X^{10}D$, $X^{15}$ and $X^{12}W$ have distinct orders
  $44r,45r,46r$. Their coefficients determine $s$ and $u$, hence $p,a,b$.
  The split at degree $14r$ prevents overlap with the equal case.

The result assumes a safe unit-ending prefix at the stated ratio,
three nonzero digits and a tied high stem. It makes no claim that
passing the prefix tests suffices and leaves other ratios, zero endings
and the universal converse to separate arguments.

## Verification

Direct compilation used Lean 4.30.0, Mathlib
`c5ea00351c28e24afc9f0f84379aa41082b1188f`, temporary object files and
cached dependencies from cycle 29. Seven new modules and the changed
`EntryResponse` compiled. The earlier equality version of `next_response`
is retained and follows from `next_response_of_le`. All 35
[axiom reports](../../../lean/Audit16Thirds.lean) list only
`propext`, `Classical.choice` and `Quot.sound`. Replay from the repository
root with

```sh
cd lean
lake build WittCarryAtlas.High16.ThirdsUnique
lake env lean Audit16Thirds.lean
lake env lean Audit16Entry.lean
```
