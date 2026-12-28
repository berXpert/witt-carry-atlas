# Cycle 33 · Timing of the sign

Base `445e7f4cf333ab1286c11e6b4804d7e32dbb5f70`.
Keep the two mixed signatures and all raw slots through 1269 and 423.
Let the decoder depend freely on s and charge only observed trits.
Predict five fixed readings for a lookup, six for a cubic. Start
with g,q,p,h,c and add u for the cubic. If some readings can be
chosen after s, replace g,q by g−sq and p,h by sp−h, one pair
at a time. Predict exactly one saving per permitted replacement
up to two, requiring both sign dependence and access to both arcs.
Test even designs putting those two permissions on different rows.
Use the family a=b=0 and inspect the ranks on r,q,p,h before
the shear and label are varied.
