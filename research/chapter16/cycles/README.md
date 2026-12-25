# 16.4 · Why one triangle gives one dependency

Use the distinct signed child orders on ties from [16.2](../ties/README.md).
Remove each edge lacking a reverse. Forget orientation on the remaining
pairs to make a simple graph G. The signed graph of these pairs is its
bipartite double cover. Each vertex has a plus and minus copy and each
edge gives both cross-sign connections.

A connected component with v vertices and m edges lifts to two components
if bipartite, one otherwise. Indeed a walk changes sign at every step, so
an odd closed walk connects the two copies of its starting vertex.
By the incidence rank formula, its contribution to nullity over any field is

$$
2(m-v+1)-\mathbf 1_{\text{odd cycle present}}.
$$

A tree contributes zero. A single odd cycle contributes one, a single
even cycle two. In particular the triangle on 16, 24, 28 explains the
six-edge dependency. Trees attached to it add no relations.

| Length | Paired undirected edges | Vertices | Components | Nonbipartite | Unpaired directed | Full deficit |
|---|---|---|---|---|---|---|
| 5 |20|22|3|1|0|1|
| 6 |27|28|3|1|0|3|
| 7 |66|57|3|1|2|23|
| 8 |90|73|3|1|0|39|

The paired core has one cyclic component at each of these lengths.
Reversal symmetry fails at seven. The only unpaired edges are (108,141)
and (145,108). The new endpoints 141 and 145 are leaves, so these
edges add no dependencies. Symmetry returns at eight. This rules out
using the double cover on all edges without checking reversals.

The [replay](check.py) enumerates all 9,840 nonempty prefixes through
eight digits, using precision 160 through seven and 400 at eight.
All orders are witnessed. [Output](results.txt) gives unpaired edges,
then length, vertex count, undirected edge count, components, components
containing odd cycles, paired deficit and full deficit, followed by the
vertices, edge count and type of each cyclic component. No extrapolation
to larger lengths is assumed.
