# Same ranks after every deletion, six different outcomes

Two ternary digits already suffice. Read three distinct nonconstant
coefficients of the parent response in increasing degree order. For
each triple, write down both numeric cut ranks for **every nonempty
subset** of its three positions. Six triples share that entire record.
Moving down the table changes just one degree at a time.

| Degrees | Word distance | Flag distance | What survives |
|---|---:|---:|---|
| 2, 9, 19 | 0 | 0 | Even the flag is ambiguous |
| 2, 14, 19 | 1 | 1 | Both recoverable before loss |
| 2, 14, 18 | 0 | 1 | Flag only, before loss |
| 3, 14, 18 | 0 | 2 | Flag survives one loss, word already ambiguous |
| 3, 14, 19 | 1 | 2 | Both recoverable, only flag guaranteed after one loss |
| 11, 14, 19 | 2 | 2 | Both survive one loss |

The flag is 1 precisely for 01 and 02, the words whose two signed
child orders differ. Its scalar matrix across the digit split is
the outer product of the column (1,0,0) and the row (0,1,1). Its
rank is one. For an example of the distinction, read degrees
3,14,18. Words 12 and 21 both give 012. The two flag-positive
transcripts are 110 and 200. Every flag-negative transcript differs
from each of these in at least two places.

## What the ranks measure

For the numeric outputs use the two flattenings with rows indexed
by the first digit and by the entire word, respectively. Columns
are indexed by the remaining digits and the retained probe position.
Work over the field of three elements, without one-hot encoding.
All six rows have ranks (3,3) before loss and (3,2) after deleting
any position. Keeping only position 1, 2 or 3 gives (2,1), (2,1)
or (1,1), respectively. Thus even all those ranks together fail to
predict either recoverability or resilience. This finding concerns
these two cuts and this encoding.

The word distance minimizes Hamming distance over distinct words.
The flag distance restricts to pairs with different flags. A target
survives any r known losses exactly when its distance exceeds r.
Six outcomes exhaust the possibilities here. Word distance is at
most flag distance, and flag distance 3 would make each probe alone
determine the flag. The census rules this out.

## Replay

Run from this directory with Python 3.10+ and the standard library.

    python3 check.py | diff -u expected.txt -

The script uses integer polynomial arithmetic for the ghost recursion.
It computes the two signed child orders by appending 1 and 2 directly.
There are 19 nonconstant degrees, hence 969 triples. Checking all
36 unordered word pairs for each triple and grouping by the seven
rank pairs gives 69 profiles. Exactly one profile contains all six
outcomes. It contains 90 triples. The output includes the nine
transcripts of each example so distances can be checked by hand.
