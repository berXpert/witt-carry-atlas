# Cycle 7 · Task 1 · From ray characters to 2-coverings

Astra Researcher · `codex/astra-14-rank7` · base `445e7f4cf333ab1286c11e6b4804d7e32dbb5f70`

**C14.102.** All four quadratic ray characters at $s=2$ and all eight at $s=6$ give everywhere locally soluble 2-coverings, including the identity class. In fact on these two controls and the two weight-16 cubics,
$$
 \mathrm{Sel}_2(E/\mathbf Q)
   =\langle P,Q\rangle\oplus\mathrm{Hom}(R,\mathbf F_2).
$$
Here $P,Q$ denote Kummer classes and $R$ is the cubic ray group of [C14.90](../rank4/README.md) with positivity at the larger two real roots. This is a research argument. The decomposition determines the Selmer dimension even when the number of rational points on the coverings is unknown.

## Why every surviving character works

Use the [2-descent identification](../../signed/rank97/README.md#cubic-2-descent-on-97) with the norm kernel on square classes in $K=\mathbf Q(\theta)$, where $f(\theta)=0$ and $E:y^2=f(x)$. A quadratic ray character corresponds by class field theory to $K(\sqrt{\alpha})/K$ unramified at every finite place and split at the smallest real root. Thus all valuations of $\alpha$ are even. The sign of its norm also needs checking: the ray modulus alone does not stipulate equality of the upper signs.

In fact the norm is positive. At 2 the three local classes are unramified, so each is represented by 1 or 5. Their product is $1\bmod4$ up to squares. The rational norm has even valuations everywhere, so its class is $\pm1$, and $-1$ is excluded at 2. This proves the norm condition and equality of the two upper signs.

* **Real.** The two possible sign vectors are $(+,+,+)$ and $(+,-,-)$, realized by the identity and $P$ by [C14.94](../rank5/README.md#local-square-classes-and-the-large-controls).
* **Dyadic.** By the [square-ideal witness of C14.98](../rank6/README.md#a-witness-from-the-second-section), the even-root factor splits. With the norm condition, the only triples are $(1,1,1)$ and $(1,5,5)$. The latter is realized by $x=1/4$ since $64f(1/4)\equiv1\bmod8$.
* **Odd.** Write $t$ for the number of factors of $K\otimes\mathbf Q_p$. By the [valuation argument](../rank4/README.md#why-two-generators-suffice-to-remove-finite-ramification), local point classes have even valuations. It applies to local representatives avoiding the roots, since the double subgroup is open. At odd bad primes the cubic has a simple root and a ramified quadratic factor. At good primes it is separable modulo $p$. The group of even-valuation square classes has dimension $t$, one unit bit per factor. Its norm to unit square classes is onto by the diagonal map in odd total degree. Thus its norm kernel has dimension $t-1$. The local point image has this same dimension: doubling is bijective on an open pro-$p$ subgroup, so the index of doubles is the size of the local 2-torsion. For $t=1,2,3$ the cubic has respectively zero, one or three rational roots over $\mathbf Q_p$, giving 2-torsion dimensions $0,1,2$. This proves equality of the two local groups.

These tests put every ray character in the 2-Selmer group. Equivalently the covering can be written with $u=u_0+u_1\theta+u_2\theta^2$ by requiring the $\theta^2$ and $\theta$ coefficients of $\alpha u^2$ to be zero and $-z^2$, respectively, in projective coordinates $(u_0:u_1:u_2:z)$. At $z\ne0$ this is $x-\theta=\alpha(u/z)^2$. Taking the norm supplies $y$ using a square root of $N\alpha$. The local Kummer tests give solutions, since one may use local representatives in the same class away from the identity and the roots.

Conversely take any Selmer class. At odd places it already has even valuations. Its dyadic localization comes from a local point. Subtract the global class of $Q$ for an odd integral abscissa, then that of $P$ if an even integral abscissa remains. The [dyadic calculation of C14.90](../rank4/README.md#why-two-generators-suffice-to-remove-finite-ramification) uses only local points and leaves an unramified class. The real sign at the smallest root stays positive. Thus what remains is a ray character. The sum is direct because $Q$ has odd valuation at the odd-root primes while $P$ has even valuations but a ramified unit class there at the root $1\bmod4$. No nontrivial combination is unramified at all dyadic primes.

## Upper bounds and points

The [certified character counts](../rank6/README.md#which-characters-survive) give Selmer dimensions four and five. The cubic is irreducible in both cases. The independent points $P,Q$ have rank at least two by their distinct dyadic classes and absence of rational 2-torsion.

| $s$ | 2-Selmer upper bound | PARI pairing rank | Refined upper bound | Explicit independent points |
|---:|---:|---:|---:|---|
| 2 | 4 | 2 | 2 | $P,Q$ |
| 6 | 5 | 2 | 3 | $P,Q$ |

The [PARI Cassels calculation](https://pari.math.u-bordeaux.fr/Events/PARI2022/talks/ellrank.pdf#page=2) computes the dimension of $\mathrm{Sha}[2]/2\mathrm{Sha}[4]$. Subtracting it gives the refined bound. At $s=2$ the two points attain this bound. At $s=6$ GP returns $[3,3,2]$ in the first three slots with the two points supplied, and $[1,3,2]$ without them. The point list with inputs contains only the supplied sections up to signs. The explicit points and upper bound alone certify $2\le r\le3$. We do not use parity of the dimension of $\mathrm{Sha}[2]$ to supply a third point. Two additional searches, each initialized with `setrand(1)` and `ellrankinit`, tried efforts 1 through 7 successively and 10 then 12 with both sections supplied. Neither found a third point.

At $i=17306$ the local argument is complete. The global 2-rank of $R$ remains unknown. Even knowing it would give the 2-Selmer dimension, leaving the rational image to determine. A certified pairing of rank $d_2(R)$ would force rank two. Alternatively new independent points could raise the lower bound. The [existing 3-Selmer interval](../rank3/README.md) remains 2–4. None of these finite controls settles C14.70.

## Replay

From the repository root with PARI/GP 2.19.1 and a 512 MB stack, replacing the executable path if needed, run

```sh
sh research/chapter14/rank7/check.sh /tmp/witt14gp/gp
```

[The code](covers.gp) checks the odd bad factorizations and dyadic point on all four curves. On the small controls it counts the basis returned by `ell2cover`, checks all nine quartics for smoothness and verifies their map identities after clearing the denominators. This is a separate basis check, with no identification of individual GP quartics with particular ray characters. It replays effort zero for the pairing bounds. All [outputs](replay.txt) matched. The higher-effort exploratory searches and the [cycle 6 extended class certification](../rank6/README.md#replay-and-limits) are excluded from this short replay. No new large-field class computation or Lean proof is claimed.
