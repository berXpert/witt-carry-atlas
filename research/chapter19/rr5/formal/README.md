# RR5 · Four pairs determine the sparse head

Base `79abfffbaec5390c7d834cf4a229562c9e47e434`.
[Lean module](../../../../lean/WittCarryAtlas/RR5.lean) ·
[Sparse update](../../../chapter18/support/README.md)

In each fixed sign sector, **four pairs are sharp both for depth and
for leading trit on nonsilent ties**. They also decide whether the
sparse graph is silent. On a silent history the decoder returns
`none`. It assigns neither a later depth nor a later leading trit.

In namespace `WittCarryAtlas.RR5`, use a Boolean for each unit (false
for 1 and true for 2). The seed and seven pair updates store x,s and
interleaved A,B slots, padding with zeros and omitting the final
identically zero B slot. The reference function `head` scans all
eight graph rows at $32805-3^{7-i}$ for $0\le i\le7$.

The kernel checks `sufficient` on all 32,768 inputs. At ties, `decode`
evaluates the first four rows directly. After four zeros let
$a=xA_1$, $c=xA_2$, $g=xA_4$ and $u=xs$, where subscripts count sparse
slots after the leading signs. Use the first applicable rule below.

| Condition | Sparse depth and trit |
|---|---|
| $a=1$ | $(32778,2)$ |
| $c=1$ | $(32778,u)$ if $g=2$, otherwise silent |
| $a=2$ | $(32796,2)$ if $u=1$, otherwise $(32778,1)$ |
| Remaining inputs | Silent |

Each `conflict` theorem supplies two nonsilent histories sharing the
first three pairs while disagreeing in both outputs. This rules out
any decoder of either reading on three or fewer initial pairs.

| x,s | Three pairs | First word / depth / trit | Second word / depth / trit |
|---|---|---|---|
| 1,1 | 201112 | 212221221121122 / 32778 / 1 | 221111222111122 / 32724 / 2 |
| 1,2 | 210000 | 211112122111112 / 32724 / 2 | 211211121212122 / 32778 / 1 |
| 2,1 | 122220 | 111222111222122 / 32724 / 1 | 121112112212122 / 32778 / 2 |
| 2,2 | 102221 | 111222111222111 / 32724 / 2 | 121112112212111 / 32778 / 1 |

The theorem `silent_flip` verifies a collision on all seven pairs in
every sector. Choose units a,b and vary the fifth unit e in
$$
a,\bar a,a,\bar a,e,a,\bar a,a,\bar a,\bar a,\bar a,\bar a,\bar a,b,b
$$
where the bar denotes the other unit. Both histories give the same
silent state with $x=-a$ and $s=-b$.

These are kernel results for the recurrence and graph expressions
below 32805. Identification with Witt addition, raw terms beyond the
sparse window, and contact transfer are outside the formal statement.
Replay from the root with the pinned Lean and Std. Allow a few minutes.

```sh
(cd lean && lean WittCarryAtlas/RR5.lean)
```
