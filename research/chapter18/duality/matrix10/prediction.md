# D10 forecast

Base `e18d176a9795d5b173f2e6bf485c0738c338355a`,
`codex/astra-18-dual10`. Keep D9's six actual histories and the
same 378 available coefficients per residue row. Allow independent
output lengths. Predict 400 maximal feasible choices (20 per row)
and only 20 maxima admitting one common full triangle. The spread
across histories of the signed difference of row lengths should be
the relevant bound. Spread at most one should still suffice, even
for large absolute gaps. Expect a sharp failure at spread two.

On 0124 D7 gives primitive residual orders 84 and 83. For each
point subtract the order of its primitive coefficient from these
lengths, then add one everywhere except at a different point in
each row. Predict feasibility with no shared triangle and gaps
0,1,2. Check input truncation separately by testing the additional
divisibility required for a map on identically truncated inputs.
