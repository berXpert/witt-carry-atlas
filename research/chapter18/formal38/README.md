# Cycle 38 · Equal-length swaps with a common baseline

Base `9990d6755e25d3a8f6d28c0b1ebd6e8c8ecd2ef8` on
`codex/lean-18-swap38`. The [Lean module](../../../lean/WittCarryAtlas/Binomial/Swap38.lean)
checks the insertion and slot calculations of
[descending differences](../mid37/README.md#descending-differences).

## Reusable insertion

`At x k D Z` means $Z=x^k(D+xF)$ for some unrestricted higher term F.
It allows $D=0$. The ambient algebra may be noncommutative.
The theorem `start` uses [Offset37](../formal37/README.md) lifts in
directions zero and D at k to start the pair U,W. For $0<t<k$ assume

* $U-I=O(x^{t+1})$,
* $W-U=x^k(D+xF)$,
* V is an Offset37 lift at t in direction E.

Then `swap` gives

$$
 WVU-UVW=x^{k+t}(DE-ED+xG).
$$

Both outputs start with $I+x^t E$ through t, so `At.lower` supplies
the baseline hypothesis for **any strictly smaller** next insertion.
No condition forces U to be identity at all orders.
The proof expands the difference as
$(W-U)(VU-I)-(UV-I)(W-U)$ and keeps an actual polynomial remainder.
`toggle` uses the mapped Offset37 matrix brackets to interchange H
and K when inserting S.

## First changed slot

For $k>0$ only $U(0)=I$ and the displayed difference at k are needed.
`copies` compares WU and WW to UU, with directions D and $D+D$.
`later` preserves a difference after a common left multiplication
whose constant matrix is identity. In ternary polynomial matrices,
`slot` and `coordinate` read every coefficient through k on a column
with constant $(\ell,0)^t$. All lower changes vanish relative to the
default output. At k the three changes are zero and
$\pm D(\ell,0)^t$. By `axes`, H and K give the first and second
coordinate respectively, each with increment $\ell$.

## Positive words and remaining assumptions

`Model.good` is a supplied relation between words and their matrices.
Its required closure composes the matrices in reverse application order.
For admissible words u,v,w with equal lengths for u,w, `insert_word`
certifies both concatenations, the swap equations and the exact common
length $2|u|+|v|$. The three choices in `copies_word` cost $2|u|$ each.

For arithmetic use, the relation must certify actual returning loops
on the zero fiber with the indicated sparse action, preserving both
offset readings and the chosen midpoint. Supply equal-length positive
zero and H or K lifts at the starting degree and positive S lifts at
each insertion degree. This module does not certify the particular
digit strings, costs of these input lifts, prefix and suffix tables,
or the global coverage estimate.

## Replay

Run from the repository root with the pinned dependencies installed.

```sh
cd lean
lake build WittCarryAtlas.Binomial.Swap38
lake env lean ../research/chapter18/formal38/Audit.lean
```

The targeted build passed. The [audit](Audit.lean) checks 21 public
declarations for dependencies within `propext`, `Classical.choice` and
`Quot.sound`.
