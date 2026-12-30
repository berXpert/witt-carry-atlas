# Two labeled readings up to a common unit

Chapter 15.5 · Cycle 4 · Astra Lean · `codex/lean-15-units` ·
fetched base `dddff140bba64685f691a06e3f4489a0c937a0a3`.

[Roadmap](../elliptic/ROADMAP.md) · [Observation model](../projective3/README.md#observation-model)
· [One-point Cartier](../cartierlean/README.md)

**Lean theorem.** After aligning each pair at its first nonzero trit,
two labeled pairs agree through degree $N-1$ up to a common unit if
and only if their quotients agree modulo $s^N$. This holds at every
prefix length $N$, including the empty prefix. The denominator must
be a unit after alignment.

## Readings and precision

For a pair $(Q_-,Q_+)$ over $\mathbf F_3[[s]]$, put
$L=-(Q_++Q_-)$, $R=Q_--Q_+$ and $H=L/R$ after alignment.
`Rel N q t` asks for one series with nonzero head multiplying both
entries of $q$ to give $t$ modulo $s^N$. In the reverse direction of
`criterion`, the proof constructs the unit $R_t/R_q$.
`ratio_agree` shows that division needs only the available prefix.

In [Contact.lean](Contact.lean), the input $a$ is an even series
with $s a'(s)$ of exact order $3c+1$. The readings are the existing
Cartier series $Q(a,0,2),Q(a,0,1)$ in that order. The second input
$b$ has the analogous hypotheses with index $d$. Each pair is
multiplied by its own $s^m u$ with $m\ge0$ and $u(0)\ne0$.
The same factor acts on both labels within a pair. The unit can have
odd terms.

* `observed_orders` gives the first nonzero index $m+c$ of both
  readings for $a$. Dropping those initial zeros aligns the pair.
* `observed_quotient` identifies its quotient with
  $H_a(s^2)$, where $H_a(z)$ is `quotient a c`. Evenness is proved
  for the aligned original sections. The common factor cancels.
* `reading_criterion` reduces `Rel N` to equality of the first
  $\lceil N/2\rceil$ trits of $H_a,H_b$ in $z=s^2$.
* Given first difference $[z^j]\,(H_a-H_b)\ne0$ and equality in
  lower degrees, `sharp` gives `Rel N` exactly for $N\le 2j$.
  The first distinguishing prefix has **length $2j+1$** after
  alignment. `signed_contact` also proves that the difference
  of the observed quotients starts at $s^{2j}$ with the same trit.

These results assume a shared parameter and known labels.
They supply no word-specific value of $j$ or leading trit. Deriving
the input parity, Euler order and contact law from Witt ghosts for
a family of words remains external. For arbitrary series with unit
denominators, `criterion` and `shifted_criterion` work directly
in $s$ without the parity or Euler hypotheses.

## Replay

From the repository root run

```sh
sh research/chapter15/unitslean/check.sh
```

The script uses the [Lean 4.30.0 pin](../../../lean/lean-toolchain)
and builds the [Cartier module](../cartierlean/Cartier.lean) and six
new modules in a temporary directory with warnings as errors.
[Convolution](Convolution.lean) and [Division](Division.lean)
implement multiplication and recursive division on `Nat → Fin 3`.
[Models](Models.lean), [Alignment](Alignment.lean) and
[Even](Even.lean) handle label inversion, shifts and the substitution
$z=s^2$. [Audit.lean](Audit.lean) checks all 52 new theorems against
[the saved output](audit.txt). The only dependencies reported are
subsets of `propext`, `Classical.choice` and `Quot.sound`.
