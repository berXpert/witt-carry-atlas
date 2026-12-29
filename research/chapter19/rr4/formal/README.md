# RR4 · Sparse silence and sharp prefixes in Lean

Base `755a76d017f48bfde232b25d9d819ccfca2651fb`.
[Lean module](../../../../lean/WittCarryAtlas/RR4.lean) ·
[Sparse update](../../../chapter18/support/README.md)

**Four pairs at equal signs and three at opposite signs are sharp**
for the first surviving sparse graph row, with a separate outcome for
silence. The lower bounds still hold if silent histories are omitted.
No raw depth is assigned to a silent history in Lean.

In `WittCarryAtlas.RR4`, `slots` starts with one unit and performs
six pair steps, using false for 1 and true for 2. The state stores x,s
and interleaved A,B slots, padding by zeros and omitting the final
identically zero B slot. With $M=729$, the six pairs after x,s have
degrees $(3M-M/3^i,5M-M/3^i)$ for $1\le i\le6$.

The kernel checks `classification` on all 8,192 inputs. At ties the
decoder tests the first three rows (10206,10692,10854) directly. If
all three vanish the rules are as follows, with subscripts indexing
the pairs after x,s.

- **Opposite signs.** If $A_3=0$ and $B_2=x$ return 10932. If
  $A_3=B_2=0$ return 10926. Otherwise return 10908.
- **Equal signs.** Test the fourth row directly. If nonzero, return
  10908. Otherwise return silence when $A_4=B_4=x$ and 10926 in
  every other case.

The same theorem characterizes silence at a tie by equal signs and
the four pairs $x\cdot(0,2,1,0,0,1,1,1)$. Equivalently the thirteen
digits are
$$
a,\bar a,a,a,a,a,g,a,\bar a,a,\bar a,\bar a,\bar a
$$
where $a,g$ are free units and $\bar a$ is the other unit. This
gives exactly four histories.

The four `conflict` theorems rule out any decoder on one fewer pair
using the following nonsilent witnesses, matching the census.

| x,s | Shared prefix | First word and depth | Second word and depth |
|---|---|---|---|
| 1,1 | 110000 | 2121121111112 · 10926 | 2211211222121 · 10908 |
| 1,2 | 1001 | 2111111121111 · 10854 | 2122121121122 · 10908 |
| 2,1 | 1200 | 1111111212122 · 10854 | 1212121111112 · 10926 |
| 2,2 | 220000 | 1112122111112 · 10908 | 1211121212122 · 10926 |

The formal input consists of the sparse recurrence and seven row
expressions below degree 10935. The final row at 10934 is
$sA_6+xs(xA_6)$ because $B_6=0$. It can be nonzero on a formal
state, but never supplies the first surviving row on this census.
Witt identification, any later raw term and contact transfer remain
outside this proof.

Replay from the repository root with the pinned Lean and Std.

```sh
(cd lean && lean WittCarryAtlas/RR4.lean)
```
