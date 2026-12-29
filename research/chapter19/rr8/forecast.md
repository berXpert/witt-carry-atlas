# RR8 forecast and budget

Base `ecfaf9316319dca86c21c05302c0503b7379ed51`. Before generating
the full image I expect the RR6 witness set to miss observations.
Predict maximum indicator degree four with signs, six without,
and trit degrees three and four respectively. Expect plane sums
to miss some cubic constraints on these targets.

Take the 56 silent histories and both orientations. The first positive
offset 3 has stride at least three, allowing at most eight relevant
unit coefficients through offset 27. Budget 56 times 13,122 parameter
trials plus the RR6 comparisons. Use sparse evaluation, finite
witness subsets for lower bounds, then verify upper formulas on all
points. Limit each dense elimination to 50 million field entries.
Avoid all-pairs plane enumeration on large sectors. Seek explicit
planes first on small slices, use structural exclusions and compare
ranks on the six targets. Record any incomplete comparison.
