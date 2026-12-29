# D12 · Forecast before the transition census

Base `f8682965edac8ab642cac62745936e7a855e812f`,
`codex/astra-18-dual12`. Retain D11's six actual histories and
378 coefficients per row. On each of its 1,068 maximal requests
test all positive one-slot reductions, then all positive reductions
from each failed request. Expect loss exactly at saturation of the
opposite row's maximum cross order, with same-history opposite
reduction always restoring. A different-history repair must admit
a diagonal fit in the failing row. Predict some such repairs and
some uniquely forced same-history repairs.

For independent input and output lengths predict exact solvability
by comparing maximal-minor valuations of the two input columns
augmented by the translation and truncation columns, before and
after adjoining the target. Verify against direct coefficient
systems including gaps requiring a nonunit diagonal coefficient.
Expect monotonicity in each independent direction separately.
