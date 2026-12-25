# 16.10 · Nested optimal readings for one representative per edge

Base `11f8d9a2551de60ef9da04c62a5df7d84e7db8a2`.
Use the first word in lexicographic order on each distinct signed tie edge.
The unknowns are ternary weights on those words. The two signed order
histograms are already known. One extra degree observes both child signs.
This restriction to one representative is essential. See the
[complete fibers](../sparse/README.md) for arbitrary weights within an edge.

| Length | Edges | Deficit | Histogram minimum | Numeric minimum |
|---|---|---|---|---|
|5|40|1|1|1|
|6|54|3|1|2|
|7|134|23|6|12|
|8|180|39|10|20|

A numeric degree contributes at most two independent columns. A histogram
degree contributes at most four because each sign's three columns sum to
the known total. Dividing the deficit by two or four and rounding up gives
unrestricted lower bounds. Every bound is attained. Moreover, the degrees
chosen for histograms are a subset of those for numeric readings at each
length. At seven, use 46, 75, 131, 150, 194, 196 for the histograms.
For numeric readings add 45, 69, 181, 186, 190, 192.

[Certificates](nested.txt) give length, number of edges, deficit, histogram
degrees, then additional numeric degrees. A seeded search found the schedules.
The deterministic [replay](check.py) verifies full rank by elimination over
the ternary field, with 200 coefficients at lengths five to seven and 400
at eight. The count is optimal even if higher degrees are allowed. We did
not minimize the highest degree or optimize the choice of representatives.
