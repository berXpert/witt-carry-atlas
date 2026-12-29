# SM1 · Two slot pairs decide all seven-unit contacts

Astra Researcher · Base `0953589edec0d7ade06e585cc1c466662b8148b5` ·
[Frozen forecast](../README.md#proposed-first-cycle-sm1--does-the-separation-persist)
· [Check](check.py) · [Word table](expected.txt)

**The five-unit rejection line disappears.** With seven units and fixed
equal signs every first pair occurs. Opposite signs allow only four
first pairs and one of those hides two distinct contacts. Reading the
second pair resolves that ambiguity. These are exhaustive finite results
in word coordinates, with no claim about longer histories or Lean proofs.

## Which observations occur?

Enumerate all 128 words in $\{1,2\}^7$, with no zeros. At the 80 ties
supply $x=A_{54}$ and $s=B_{108}$, both nonzero. Let
$(u,v)=(A_{72},B_{126})$, then read $(A_{78},B_{132})$ and
$(A_{80},B_{134})$ in that order. At prefix length k the formal space
is all $3^{2k}$ points. Membership means that at least one such word
has the supplied signs and those k pairs.

| Signs | Words per sign pair | First image / 9 | Second / 81 | Third / 729 | First prefix deciding h |
|---|---:|---:|---:|---:|---:|
| $x=s$ | 24 | 9 | 16 | 16 | 1 |
| $x=-s$ | 16 | 4 | 8 | 8 | 2 |

The [sparse recurrence](../../support/README.md) generates lists for
each word from the one-unit seed. A separate integer ghost calculation
agrees word by word on both lists including zeros outside their slots
below 81 and 135 respectively. This compares images with multiplicities
at all three cuts. The word table gives every first and second fiber.
Projection from the third image to the second is surjective and their
counts agree, so it is bijective.

For opposite signs the rule is $v\ne0$ and $u\in\{0,v\}$. The missing
points are $00,10,12,20,21$. For equal signs nothing is missing. Neither
missing set is an affine line. In the five-unit calibration at $(2,1)$
exactly the three points on $u+v=1$ were missing.

## How much contact is visible?

The following rules apply to **reachable** observations only. They can
be read directly from the table. The first graph coefficient at degree
378 is $sx+sv+xu$ by the sparse gap and the cube term. A nonzero value
gives $h=378$. When it vanishes the table gives these refinements.

- Equal signs require $u+v=-s$. Depth is 402 if $u=0$ and 396 otherwise.
- Opposite signs require $(u,v)=(0,s)$. Depth is 402 if $A_{78}=0$ and
  396 otherwise. In this fiber the second pair is either $(0,s)$ or
  $(s,0)$ respectively.

The predicted collision occurs only for opposite signs. These are the
lexicographically first conflicting pairs in each such stratum.

| $(x,s)$ | First pair | First word / h | Second word / h |
|---|---|---|---|
| $(1,2)$ | 02 | `2121111` / 402 | `2212221` / 396 |
| $(2,1)$ | 01 | `1111112` / 396 | `1212122` / 402 |

The [Paper III](../../papers/III.md) graph uses $g=s(A+B)$,
$E=sB-A^2$ and $H=g^7+g^5E+E^3$. We form the raw polynomial below 432
before taking its order h. Parent coefficients through 161 suffice
since the orders of g and E are at least 54 and 126. A missing head
would imply only $J\ge270$. Every head here occurs below 405 and
agrees with the sparse first-survivor calculation.

| h | Parents | J | J/d |
|---:|---:|---:|---:|
| 378 | 58 | 216 | 4/189 |
| 396 | 14 | 234 | 13/567 |
| 402 | 8 | 240 | 40/1701 |

Append `0211022` for $s=1$ or `0122011` for $s=2$, then `00cc` for
each unit c. Fresh integer ghosts through 11933 inclusive give orders
$(10206,11664)$ on all 160 final words. Expand the final $B^7+cA^8$
after removing $t^{81648}$ through relative degree 269. The head is
at $J=h-162$ with coefficient $csx[t^h]H$, verifying both transfers
and the sign in original coordinates.

## Cost of answering both questions

A fixed linear measurement on the full space must reject every
unreachable point and report h on every reachable one. For opposite
signs at the first pair this is impossible even with the entire input.
In **every other case the minimum is exactly 2k trits**.

Indeed a nonzero kernel direction would partition every label into
triples. At the first pair for equal signs the depth classes have sizes
6, 2 and 1. At the longer prefixes the reachable set itself has size
16 or 8. These counts exclude such a direction. Identity attains the
bound. The replay also tests all 4, 40 or 364 one-dimensional kernels
at the corresponding cut, eliminating every larger kernel containing
one. This cost includes testing membership in the larger formal space.
The third pair adds no new separation among actual histories.

## Replay

Run here with Python 3, C++17, GMP and pkg-config. The script batches
the final words across four subprocesses.

```sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" | diff -u expected.txt -
```
