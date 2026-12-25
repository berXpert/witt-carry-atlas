# The language of first failures

Base `ee735141dfa70ceaed268503de61fa23048390ff`. Take the 122 orientation
of each [observed reversal failure](../predict/results.txt). A first
failure has no shorter failing prefix on that path. Strip the common 122
before reading the remaining digits. All statements about observed paths
stop at total length 13. The automata are retrospective.

## Four transformations pair 46 of 47 first failures

For the first three rows exchange the indicated prefixes and keep the
suffix. For the fourth, keep the prefix and negate the suffix digitwise.
The maps have disjoint domains and are involutions.

| Transformation | First pairs | All failure pairs under map | Suffixes tested |
|---|---:|---:|---:|
| 12221 ↔ 12222 | 11 | 103 | 9,841 |
| 1221111 ↔ 1221112 | 7 | 21 | 1,093 |
| 122112221 ↔ 122112222 | 2 | 4 | 121 |
| 12220220, negate suffix | 3 | 3 | 364 |

The only unpaired first word is **122112211**. All 13 unpaired failures
start there, including that word itself. Counts in the table pair words
already oriented on the 122 side. For example the first row covers 206
of the 275 representatives. The last row pairs the six earlier misses
with internal zeros.

The census comparison tests every suffix including the empty suffix,
even off the tie boundary. The four readings d, e, positive order and
negative order match on each side of the original negation comparison.
For the suffix reflection exchange the two signed order columns before
comparison. This is finite order agreement. The actual polynomials need
not agree.

A warning about weaker equivalence follows from 12211222 and 12221221.
Their first-failure continuation sets agree through 13. Append 111.
Their oriented readings match, but their negative words have positive
child orders 1221 and 1242. A shared acceptance pattern loses information.

## Two minimization questions

| Last length | First words | Complete trie | Exact finite DFA | Minimum through cutoff | All-failure exact DFA |
|---|---:|---:|---:|---:|---:|
| 7 | 2 | 9 | 6 | 5 | 6 |
| 9 | 7 | 28 | 14 | 11 | 15 |
| 11 | 19 | 73 | 24 | 15 | 34 |
| 13 | 47 | 181 | 48 | 32 | 79 |

A complete deterministic finite automaton (DFA) has a transition for
each of 0, 1, 2 at every state. The trie includes a rejecting sink.
For the [exact finite DFA](first.dfa.txt), require rejection of every
word outside the finite list. At each prefix take the set of remaining
accepted suffixes, including the empty suffix when already accepted.
Merge identical sets. Two different sets have a distinguishing suffix
in their symmetric difference. The resulting number of states is minimal.

For a [finite cover](cover.dfa.txt), longer words are unconstrained.
Keep a shortest prefix for each residual set, including 1220 for the
empty set. Process these representatives by length then lexicographically.
Admit a new state only when every earlier retained representative has
an observable disagreement with it. For prefixes p,q at cutoff h, that
means a distinguishing suffix of length at most h−max(|p|,|q|).
Otherwise map to the first compatible state, or the last in a second
run. Use the retained representative to set acceptance and outgoing
transitions. The replay checks every bounded decision by enumerating
accepted paths, pruning only an absorbing rejector. All retained
representatives are pairwise distinguishable inside the cutoff, so no
smaller complete DFA can work. This lower bound concerns this data and
alphabet. Both tables start at state 0 after reading the fixed 122.
The last column of the cover table gives full prefix witnesses.

## Where extrapolation fails

In the first-failure trie at length 11, 88 pairs of same-length prefixes
share the same nonempty continuation set with at least one proper
extension. Of those, 28 split at length 13. For instance 122112221
and 122212222 both admit only suffix 11 through length 11. The former
then gains 1212, the latter 2111 and 2211.

| Cover fitted through | Next two lengths | Alerts | True | False | Misses |
|---|---|---:|---:|---:|---:|
| 7 | 8–9 | 14 | 1 | 13 | 4 |
| 9 | 10–11 | 3 | 2 | 1 | 10 |
| 11 | 12–13 | 18 | 18 | 0 | 10 |

The last fit misses all six first words with a zero, plus four without.
The two tie-breaking choices agree on the above alerts. At cutoff 13 they
give **two minimal 32-state machines** accepting 51 and 55 words at 15.
They agree on 49 positives and disagree on eight. Both accept the two
[previously checked firsts at 15](../predict/README.md). See the [targeted evaluation](../tree/README.md) for direct checks of
the union. Regularity of the infinite language remains open.

## Replay

Run with Python 3.10+ and assertions enabled. The first command uses the
committed failure list. The second also checks all subtree comparisons
from the [ancestry scanner](../ancestry/README.md) outputs atlas1 through
atlas13. The final command verifies minimal covers and prints the
extrapolation disagreements and the ten missed firsts.

```sh
D=research/chapter16/language
python3 "$D/check.py"
python3 "$D/check.py" "$CENSUS"
python3 "$D/cover.py"
```
