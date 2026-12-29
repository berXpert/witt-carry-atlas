# C14.184 · Where the support test missed

Vela · cycle 27 task 3 · `codex/vela-14-cycle27` · fetched base `3bc6334a686215a8505cfefe8f3bcd5664e1ae1f`

All 75 missed successes and 81 of the 287 singular controls have ambiguous supports. **One comparison of two signed matching terms resolves each of these 156 cases.** The other 625 rows require no signs. This is a retrospective audit of the [C14.179](../comparison26/README.md) and [C14.180](../family26/README.md) panels. No new heights or fractions were scored.

## Population and decision

Join the four archived panels, four-entry forms and six-coordinate matrices by panel, height, numerator and denominator. Include every order-four row once. Before the section deletions, A and B primes are sorted separately in that order. No residual prime is repeated in any row. Both section vectors have all coefficients active on their sides. The [checker](check.py) verifies this by searching for the two radical relations, and checks each eligible deletion against the archived full-rank decision.

| A/B split | Forced success | Missed success | Ambiguous singular | Forced singular, nonzero | Zero matrix |
|---|---:|---:|---:|---:|---:|
| 1/5 | 10 | 0 | 0 | 10 | 0 |
| 2/4 | 101 | 18 | 13 | 60 | 0 |
| 3/3 | 193 | 38 | 56 | 64 | 2 |
| 4/2 | 101 | 19 | 12 | 62 | 0 |
| 5/1 | 14 | 0 | 0 | 8 | 0 |
| Total | 419 | 75 | 81 | 204 | 2 |

We independently enumerate the $3^6$ alternating quotient forms per split, eliminating the **last** basis vector on each side by the normalized section relation. Group by the 15 labeled edge bits. A graph is ambiguous if both outcomes occur among its lifts. We check the archived comparisons against those lifts, and forced success against the unique-matching or five-clique criterion. See [C14.182](../rank27/README.md) for the proof with inactive coefficients too.

| Split | Missing edges | Labeled graphs observed | Success | Singular | Three terms after first deletion |
|---|---|---:|---:|---:|---:|
| 2/4 | Small pair and two disjoint large pairs | 3 | 6 | 8 | 0 |
| 2/4 | Small pair and one large pair | 6 | 12 | 5 | 8 |
| 3/3 | Three disjoint cross pairs | 6 | 11 | 11 | 0 |
| 3/3 | Two disjoint cross pairs | 18 | 27 | 45 | 12 |
| 4/2 | Small pair and two disjoint large pairs | 3 | 2 | 7 | 0 |
| 4/2 | Small pair and one large pair | 6 | 17 | 5 | 11 |

All 42 possible ambiguous labeled graphs occur. Both outcomes occur in the arithmetic archive for 29 of them. The [report](report.txt) pairs actual fractions with identical labeled supports and opposite decisions for each of the six classes. Labels are lexicographic upper-triangle bits on vertices 0 through 5. The class code minimizes this string over permutations within each side.

Dropping the first prime on both sides leaves three active terms on 31 ambiguous rows. Instead choose the lexicographically first retained quartet with exactly two terms, omitting one vertex on each side. This choice uses only the graph. Compare the nonzero residues among $af,-be,cd$ in the quartet's upper-triangle order. Equal residues give success and unequal ones cancel. The checker verifies the rule on every compatible lift for each observed graph. In particular a support-only decision cannot be extended to all arithmetic rows.

## Fixed-window analogue of the arithmetic event

For the 353 rows with a 3/3 split, keep the first two primes per side. Require edges 01 and 34 present and 03 and 13 absent (zero-based original indices). The A section then forces 23 absent as well. The quartet 0134 has just one matching. Panels 23 through 26 give respectively 5, 6, 3 and 5 hits, all successful. This tests the edge pattern alone. The archive does not impose the growing prime intervals or tail conditions of C14.183. The 19 hits give no asymptotic estimate.

From the root with Python 3.9+ and assertions enabled run

~~~sh
python3 -B research/chapter14/family27/check.py | diff -u research/chapter14/family27/report.txt -
~~~

This audit takes the archived factorizations and matrices as inputs. For the underlying PARI replay see [cycle 26 checks](../../../CHECKS.md#chapter-14--cycle-26).
