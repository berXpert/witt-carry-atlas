# Cycle 15 · Transport along a list of unit pairs

[Module](../../../lean/WittCarryAtlas/Binomial/List18.lean) · [Audit](Audit.lean) · [Five-unit seed](../formal14/README.md) · [Regeneration](../formal13/README.md) · [Single step](../formal12/README.md)

Base `b4810d5ca3b3c35392f92867cccf99505c653878`. All precisions are
exclusive. Classes are taken modulo cubes and the indicated power
of $t$ over $\mathbf F_3$.

## Word theorem

Start at $w=0^z c a b d e$, where $z$ is any natural number and
all five trits are nonzero. Append a list of $r$ pairs $(a_i,b_i)$
of nonzero trits. Write $w_i$ for the word after $i$ pairs. Set
$x=-c$, $\beta_0=c-a-d$, and
$$
\beta_i=\beta_{i-1}-a_i,\qquad
E_i=\beta_i B(w_i)-A(w_i)^2,\qquad
\lambda_i=a_i x(1+b_i\beta_i).
$$
The case $\beta_i=0$ is allowed. The theorem `word_start`
regenerates the full starting hypotheses at $M=9\cdot3^r$ with
trits $x,\beta_r$. For every $N\le50$, `word_transport` gives
$$
[E_r]_{N+D}=\left(\prod_{i=1}^r\lambda_i\right)t^D[E_0]_N,
\qquad D=45(3^r-1).
$$
The theorem `word_vanishes` gives the exact test in that window.
The final class vanishes if and only if the starting class vanishes
or some $\beta_i=-b_i$. The latter condition is expressed by an
actual prefix, pair and suffix in `Hit`. No finite census enters.

## Precision and zero multipliers

The general induction begins at any `Start` with $M=3m$.
The input precision satisfies $N\le17m-1$. Each pair adds $30m$
to the precision and triples $m$. Thus $D=15m(3^r-1)$, written
as three times `gain` in the module. The theorem `precision`
bounds the propagated cutoff by $17m3^r-1$, so every prefix is
eligible for its next step.

If no multiplier vanishes, `first_visible` takes a first nonzero
coefficient at a degree prime to three inside the starting window
to the first such coefficient at the shifted index. Its value
is multiplied by the signed product.

If a multiplier vanishes after $k$ preceding pairs, restart just
before that pair. The regenerated input permits precision
$17m3^k-1$ without needing any measurement there. By `restart`
and `restart_precision` the final class is then zero below
$$
17m-1+D+2m(3^k-1).
$$
The latest such pair provides the largest of these lower bounds.
For the five-unit seed and three more pairs, the leading formula
alone reaches 1220. A zero multiplier on the third pair raises
the guaranteed zero cutoff to 1268. This is a bound, with no
claim that a nonzero coefficient must occur at the cutoff.

The word theorem allows arbitrary initial zeros and no interior
zeros. The general induction can also start from other histories
once their starting hypotheses are supplied. It does not transport
the wider square formula on classes alone.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.List18
lake env lean ../research/chapter18/formal15/Audit.lean
```

The targeted build passed. Each of the 20 audited declarations
uses a subset of `[propext, Classical.choice, Quot.sound]`.
