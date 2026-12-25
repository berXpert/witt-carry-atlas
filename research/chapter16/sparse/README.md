# 16.9 · Minimum sparse readings over complete tie fibers

Base `11f8d9a2551de60ef9da04c62a5df7d84e7db8a2`. All weights are
ternary. The [16.5](../readings/README.md) task recovers every joint
edge total from signed marginal totals plus coefficient readings.
We retain **all** words on each edge. One reading buys one common
degree on both signed children, either the numeric sums or the two
histograms of coefficient values. Degrees may be skipped. This is
nonadaptive linear recovery.

## Earliest windows

Among subsets of degrees 0 through the first sufficient degree K,
these minima are exact. Degrees below 10 give no information here.
Read every degree 10 through K except those in the last column.

| Length | Encoding | K | Minimum | Omit |
|---|---|---:|---:|---|
|5|numeric|20|4|10, 12, 13, 14, 16, 17, 18|
|5|indicators|19|4|12, 13, 14, 15, 16, 17|
|6|numeric|83|71|10, 12, 13|
|6|indicators|38|21|10, 11, 13, 15, 16, 24, 27, 37|
|7|numeric|313|302|13, 15|
|7|indicators|164|151|11, 12, 13, 15|

For lengths six and seven these counts are upper bounds if later degrees
are allowed. The dimension deficits 3 and 23 force at least 2 and 12
numeric readings, or 1 and 6 indicator readings, respectively. Each degree
contributes at most two numeric or four independent histogram columns.

## Global minima at length five

The complete child polynomial has degree 2186. Searching all degrees,
**two** indicator readings at 12 and 24 suffice. No single degree works.
The numeric minimum stays **four**. One solution is 11, 15, 19, 20.
Allowing degree 24 instead of stopping at 19 halves the histogram cost.

## Certificates

Quotient the measurement columns by the known marginal columns. Let D
be a basis of the joint columns in this quotient, C the remaining
coefficient matrix with a basis chosen independently per degree. A
schedule succeeds exactly if CX = D admits a solution with every
unselected block of X zero. Row reduce once with all right-hand sides,
express the unknowns in terms of the free variables, then impose those
zero blocks by descending degree. The search tests every potentially
improving omission set. An inconsistent system stays inconsistent when
further omissions are imposed. A subtree also closes if omitting even
every remaining degree cannot improve the incumbent. A pivot within
the right-hand side block detects inconsistency for at least one target.
The winning schedule is rechecked with the original rank deficit formula.

For the unrestricted numeric lower bound at length five, D consists of
one vector d. Let S be the union of the spans of the two columns of each
degree after quotienting, including zero. There are 12,843 vectors.
At most three degrees suffice exactly when S+S meets d−S. The C++ replay
tests every unordered pair with repetition, comparing full vectors after
hashing. The sets are disjoint. At most 86 coordinates are used, fitting
two 64-bit words for each nonzero residue mask.

Run from the repository root with assertions enabled. Python handles
the window minima and the full-degree single tests. C++17 accelerates
the final pair search.

```sh
D=research/chapter16/sparse
T=$(mktemp -d)
python3 "$D/check.py"
python3 "$D/global5.py" > "$T/sets"
c++ -O3 -std=c++17 "$D/triples.cpp" -o "$T/triples"
"$T/triples" < "$T/sets"
```

Expected final lines are `12843` and `no triple`. These are exhaustive
finite computations, with no Lean verification claimed.
