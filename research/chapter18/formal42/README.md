# Cycle 42 · Signed path recognition

Base `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470` on
`codex/lean-18-reverse42`. The [Lean module](../../../lean/WittCarryAtlas/Binomial/Reverse42.lean)
formalizes the conditional image test in [Paper II §36](../synthetic2/README.md#36-which-shifted-ratios-are-arithmetic).

## Graph test

Fix the first sign, stable deficit and diagonal offset direction.
A signed state stores the second constant z, the actual nonzero midpoint
vector and the nonzero offset scalar. These are the $3\cdot8\cdot2$
states of the paper, using the vector directly. For an edge ending at
constant w the label is $p=z-w\ne0$ and $e=[w\ne0]$. The signed
coordinates obey the surviving midpoint and offset updates. The graph
is a relation, so coincident choices at a zero destination carry no
multiplicity.

`Accept start j t Y` reads a proposed polynomial Y at signed state t.
At length zero it checks membership in start and the prescribed head
$R=r(z)T\bmod T^2$. At edge $i+1$, counting i from zero, it tests

$$
 (T+p(1+e)+eR)Y=T(p+R)\pmod{T^{i+3}}
$$

against some accepted predecessor R. The head propagates by
`Accept.head`. Arbitrary representatives are allowed at every step.
At length j the comparison is through degree $j+1$, inclusive.

## Arithmetic interface

Time zero in `Model d` is the chosen base level. The relation
`pool i s A B` is intended to mean that an actual prefix at time i
has signed state s and sparse arrays A,B. Supply three facts.

1. Every time-zero prefix has [entry](../formal41/README.md) at d.
2. Every later prefix projects to a preceding prefix, a legal edge
   and the corresponding sparse update.
3. Every legal outgoing edge extends each realized prefix, with the
   indicated sparse update.

The two low affine corrections are existential in both directions.
No ability to prescribe them separately is assumed. The model gives
entry at $d+i$ and stability after one step. For $k>0$, $d+k\ge3$,
`recognition` proves that acceptance starting from the exact support
at k is equivalent to realization at $k+j$ with the specified terminal
state and ratio modulo $T^{j+2}$. The necessity direction projects
actual words. Sufficiency extends a realized prefix and uses the
[one-step reverse equivalence](../formal40/README.md) to transfer
congruence with the chosen ratio representative.

## Unrestricted starting support

Separately assume at least one time-zero prefix and a length-17 walk
between every ordered pair of signed states. Theorems `follow` and
`full_support` then give every signed state at every $k\ge17$.
For $d\ge2$, `universal` applies recognition with all states allowed.
Taking time zero at six pairs and $d=6-D$ for $D\in\{1,2,4\}$
gives the unrestricted test at $n=k+j+6\ge j+23$. The exact-support
version works for $k\ge1$, i.e. from seven pairs before appending
the j edges.

The Lean result assumes the word interface, nonempty seed and graph
reachability. The [signed graph replay](../synthetic2/signed38.py)
and [entrance calculation](../synthetic2/diagonal40.py) remain separate
finite evidence. The test prescribes a ratio, without requiring a
particular pair of sparse arrays.

## Replay

Run from the repository root with the pinned dependencies installed.

```sh
cd lean
lake build WittCarryAtlas.Binomial.Reverse42
lake env lean ../research/chapter18/formal42/Audit.lean
```

The targeted build passed. The [audit](Audit.lean) checked 20 declarations
with dependencies contained in `propext`, `Classical.choice` and `Quot.sound`.
