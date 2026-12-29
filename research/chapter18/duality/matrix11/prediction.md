# D11 forecasts

Base `2df05d3f62a8d3ff262150fc21216918a0a78989`,
`codex/astra-18-dual11`. Keep D10's six histories and all 378
coefficients per row. Match output and input lengths at each point.

A D10 row solution with off-diagonal coefficient n should extend
under the required divisibility d if its order is at least d or
the row can be fitted using just its own input lane. Indeed a
solution divisible by a higher power than n should allow cancellation
all the way to zero. Expect 20 full triangle fits and 15 diagonal
pair fits per row to suffice, and no additional modes. Predict all
pair slopes integral. Combine the two row modes with the gap bounds
to enumerate the maximal feasible requests. Expect some new maxima
outside D10's 20 common corners, but fewer than 400 in total.

Compare the classification with direct affine coefficient systems
at and beyond the D10 gap limits, including an example where the
diagonal fallback is essential. Check whether feasibility can be
lost on shortening just one matched length.
