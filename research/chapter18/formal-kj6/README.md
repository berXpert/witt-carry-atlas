# KJ6 · Fixed linear readings over F₃

Base `f554ca67e66f7ef735916b2d9d37800f0129ecef`.
[General criterion](../../../lean/WittCarryAtlas/Binomial/LinearReadings.lean) ·
[Concrete clique](../../../lean/WittCarryAtlas/Binomial/ReadingClique.lean) ·
[Axiom audit](Audit.lean)

## What Lean proves

Each row has a supplied key, an answer and a feature vector. In KJ6
the vector is the padded normalized quotient. A single linear map
produces r trits and the decoder can use both these trits and the key.
For a nonempty answer type, `kernel` proves that such a decoder exists
exactly when every same-key difference of vectors with unequal
answers has nonzero image. The proof constructs a decoder by choosing
a representative of each realized observation and a default elsewhere.

* `capacity` proves that a family of vectors whose pairwise differences
  are all forbidden has size at most 3^r. The vectors can be synthetic
  and different pairs can use different keys. Thus `clique28` rules out
  three readings.
* `differences` checks the actual 28 vectors against the 64 directions
  from the [independent review](../knowledge-jet/kj6/review/expected.txt)
  by kernel reduction. Pad each decimal numeral to five digits in offset
  order 111,114,116,117,119. Either orientation is allowed because the
  realizing rows can be swapped. `reviewed_clique` lifts this computation
  to any linear inclusion of the five coordinates into the feature space.
* `sharp` concludes that a proposed four-row map decodes and every
  successful map needs at least four trits. Its two external hypotheses
  are that the listed directions are realized forbidden differences
  after inclusion and that the proposed map kills no forbidden difference.
  The normalization, ghost computations and population sweep supply
  the data outside Lean.
* Independently, `line_bound` assumes each projective line in the
  five-coordinate slice contains some forbidden direction. If a
  nonzero kernel vector survives, one of its nonzero coordinates
  separates every remaining kernel ambiguity by the line condition.
  Adding that trit gives an injection from 243 vectors into 3^(r+1)
  outputs. The concrete clique proof does not require this condition.

## Replay

From the repository root

```sh
cd lean
lake exe cache get Mathlib.Algebra.Module.LinearMap.Basic Mathlib.Data.Fintype.BigOperators Mathlib.Data.Fintype.Prod Mathlib.Data.ZMod.Basic
lake build WittCarryAtlas.Binomial.ReadingClique
lake env lean ../research/chapter18/formal-kj6/Audit.lean
```

The targeted build passed. All 19 declarations use at most
`propext`, `Classical.choice` and `Quot.sound`.
