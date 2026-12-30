# Chapter 15 · Cartier coefficients at a marked point

Astra Lean · `codex/lean-15-cartier` · fetched base
`00cc959a1a4ec78aa3c07050770d78cf041bdea3`.

[Proofs](Cartier.lean) · [Audit](Audit.lean) · [Recorded dependencies](audit.txt) ·
[Chapter definitions](../README.md#153-cartier-separation) ·
[Differentiated ghosts](../cartier/proof.md)

**Lean result.** In the local coefficient model, the first exponent of
$sA'(s)$ is $3j+1$ exactly when the two supersingular readings both start
at $j$ and have opposite leading trits. This provides a converse test for
the derivative law, valid for arbitrary coefficient sequences.

## Scope

Use $s=x-1$, $A(s)=A_w(1+s)=\sum u_i s^i$, $u_{-1}=0$.
With $f=s^3+\alpha s^2+\beta s$, the geometric input
$ds/y=f\,ds/y^3$ on $y^2=f(s)$ reduces the Cartier calculation to keeping
the coefficients of $fA$ at indices $3j+2$. See the
[original marked model](../../cyclotomic/continuation/cartier.md).
The proof file starts at this extraction rule. It models multiplication by
$s$ as a shift with zero constant, adds the three scaled shifts, and uses
the identity cube map on `Fin 3`. Its `First u n` requires vanishing at
**every** earlier index and a nonzero coefficient at $n$. Orders are in
$s$ throughout. At a simple root the geometric order in $y$ is twice this
order.

The elliptic-curve interpretation, the Witt recurrence, the word-specific
leading term and reflection, and the occurrence of residue one for the
two-run family are external inputs. These lemmas do not establish
injectivity in $h$. They use no census, cutoff or arithmetic hypothesis.

## Coefficient conclusions

* `extract`, `left_zero`, `left_pos` give
  $Q_{\alpha,\beta}(j)=u_{3j-1}+\alpha u_{3j}+\beta u_{3j+1}$, including
  the edge $j=0$.
* `ordinary` gives exact order $j$ and head $\alpha u_{3j}$ if
  $\alpha\ne0$, $A$ starts at $3j$ and $u_{3j+1}=0$.
  `ordinary_atlas` specializes this to even $A$ starting at $4\cdot3^{k+1}$
  for $k\ge0$. Thus the two ordinary controls with
  $(\alpha,\beta)=(\pm1,-1)$ have the same order $4\cdot3^k$ for every
  placement meeting the hypotheses.
* `euler_zero` identifies vanishing of the $n$th coefficient of $sA'(s)$
  with $3\mid n$ or $u_n=0$. Write $p$ for its first exponent.
  `residue_one` proves that $p=3j+1$ forces first index $j$ and head
  $\beta u_{3j+1}$ for $\alpha=0$ and $\beta\ne0$.
  Given finite orders $p,c$ for the derivative and this reading,
  `derivative_law` gives $p\equiv1\bmod3\iff p=3c+1$.

## The converse from two models

Set $Q_+=Q_{0,1}$ and $Q_-=Q_{0,-1}$. The Atlas curve uses $Q_-$.
At each index $j$, `recover_pair` recovers the two entries
$$
 u_{3j-1}=-(Q_+(j)+Q_-(j)),\qquad
 u_{3j+1}=Q_-(j)-Q_+(j).
$$
By `quiet_iff` both outputs vanish below $j$ exactly when the derivative
coefficients vanish at all $i$ with $i+1<3j$. Under that shared vanishing
condition the first nonzero pair has the following exact classification.

| Trit pair at $j$ | First derivative exponent | Lemma |
|---|---|---|
| Opposite nonzero trits | $3j+1$ | `opposite_heads` |
| Equal nonzero trits or precisely one zero | $3j-1$ for $j>0$ | `residue_two` |

Equal orders by themselves could therefore give the wrong residue. For
example, $A=s^2$ gives $p=2$ and both readings start with $1$ at $j=1$.
If just one trit vanishes, no later survivor for that model is required.

## Replay

From the repository root with [pinned Lean](../../../lean/lean-toolchain)
4.30.0 and its standard library, run

```sh
sh research/chapter15/cartierlean/check.sh
```

The script compiles in a temporary directory with warnings treated as
errors, imports the result, and compares the printed theorem dependencies
to the recorded audit. Only `propext` and `Quot.sound` occur.
