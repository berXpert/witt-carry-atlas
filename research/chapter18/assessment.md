# Chapter 18 after six cycles

[Results](README.md) · [Next questions](ROADMAP.md) · [Evidence register](../CONJECTURES.md)

**The clearest arithmetic recovery result is local.** At orders
$(54,108)$, four oriented coefficients predict a later cancellation.
Keeping the trigger sign as well recovers the last digit, even after
an invertible change of parameter. The strongest numerical result is separate. At slope
$8/7$, both signs attain $365/15309$. We still lack a uniform upper
bound or a family with unbounded normalized contact.

## 1. Contact — what arithmetic can the arc recover?

There are three distinct inputs to a recovery problem.

| Input supplied | What can be recovered | Scope |
|---|---|---|
| The full first polynomial A in the original parameter | Length from its degree, then every digit from selected high coefficients | [Chapter 15](../chapter15/README.md), using the top degree and formal reconstruction theorem |
| The two labeled local coordinates up to invertible reparametrization | At orders (54,108), the last digit and later signed contact from the trigger sign and four coefficients | [All-length calculation and invariance argument](clipped/windows.md) |
| A contact order with one prescribed binomial | Agreement to a specified depth and, for positive excess, the matching curve sign | [Chart identity](arcs/README.md). Generally insufficient for the last digit |

For the middle row, the starting orders suffice to select the domain.
The last digit belongs
to the starting word T, before the common continuation. With s the leading sign of B, the four
readings are the coefficients of $s(A+B)$ at 54, 72 and 78 and of
$sB-A^2$ at 126. The gaps in the support and Frobenius protect those
readings. This supplies information about the word without having
to identify its original parameter.

The limitation of contact alone is visible in two length-seven words. `2112212` and
`2122211` share the shorter g window, the longer E window and
signed contact $(234,-1)$ for the prescribed continuation. Their
last digits differ. Even fixing the length does not repair this loss.
No result here recovers an arbitrary word from the reduced image
curve after discarding its parametrization and multiplicity.

## 2. Comparison — when do measurements give the same information?

Fix the population of words, the curve and the quantity to recover.
A measurement determines another if each class of equal readings
for the first lies inside one class for the second. Test both
directions before claiming equivalence.

* **Exact change of coordinates.** At primitive slope $a/b$,
  $Y=B^b/A^a$ and $X=A^uB^v$ with $bu+av=1$ determine A and B
  by the inverse monomials. With d known, the three orders
  $I_\lambda$, $\operatorname{ord}(Y-\lambda)$ and
  $\operatorname{ord}(V^b-U^a)$ for the matching sign carry the
  same excess after subtracting $ad$ from the first. Recovering
  the residual coefficient also involves the leading factor
  $\alpha^a$. [Derivation](arcs/README.md).
* **Agreement on a target.** At vertex 397 the two minimal windows
  both determine signed contact. They distinguish 11 and 14 classes,
  respectively. The second determines the first and the last digit.
  The first loses that digit in two classes. The four selected
  coefficients and the full 14-class window are equivalent there.
  [Decoder and conflicting pairs](clipped/comparison.txt).
* **What orientation discards.** Across [all eleven vertices](clipped/windows.md#removing-the-vertex-assumption),
  the four oriented coefficients give 24 classes. Every class determines
  signed contact and every class contains both last digits. Restoring
  the trigger sign gives 48 classes, each determining the last digit.
  One still mixes graph vertices. This separates predicting contact,
  recovering a digit and identifying the graph state.
* **Agreement only within a precision range.** The [five terms](formal6/README.md)
  determine the strict cycle-five record test under the transfer
  hypotheses. For the new word they vanish throughout the proved
  interval. This proves improvement but does not determine 19710.
  The [precursor](record/README.md) and [final words](direct/README.md)
  supply the exact contact separately. They use the same integer
  ghost engine.

## 3. Normalization — what controls the extra cancellation?

Write $(d,e)=(bm,am)$. On the lifted chart the boundary coordinate
has order m and $Y$ is a unit. The dimensionless measurement is

$$
\rho=\frac{I_\lambda-ad}{d}
=\frac{\operatorname{ord}(Y-\lambda)}{b\operatorname{ord}X}.
$$

A parameter substitution of order k multiplies both orders by k.
The ratio survives. Individual coefficients need not survive a
ramified substitution. The [ordinary return](returns/README.md)
multiplies d by 18 and J by 9, halving the ratio. The [doubling
family](collision/family.md) preserves the ratio. Thus the same
increase in absolute contact can have very different explanations.

The ratio measures the result. Prediction needs information about
the higher coefficients of the entering arc. At the directed tie
the useful comparison is $H=E^3+g^7+g^5E$ with $g=A+B$ and
$E=B-A^2$ after orienting the trigger. Frobenius determines which
indices can interact. The [new witness](record/README.md) cancels
all terms through degree 32804 in H. The transfer gives
$J\ge19683$, and the true excess is 27 degrees higher. An estimate
uniform in D must use restrictions on attainable Witt arcs. The
[unconstrained chart](arcs/README.md) permits arbitrarily high
contact even at fixed orders.

## Where the next cycle should start

**Test the decoder at $(162,324)$.** Triple the four indices to
162, 216, 234 and 378. Keep the trigger separately. Test the last
digit and signed contact independently, then look for the first
collision and the cheapest extra coefficient that separates it.
Check invariance again. The order-level substitution law does
not imply a coefficient-level scaling law.

In parallel, extend the transfer far enough to explain the extra 27
degrees of the record. Keep the uniform-bound question and the
minimum for the older inequality as separate problems. The
[roadmap](ROADMAP.md) gives specific tests and stopping conditions.
