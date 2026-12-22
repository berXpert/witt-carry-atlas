# Reproducing the review

The [proof review](README.md) is separate from these finite checks. The runs used Python 3.13 with assertions enabled, C++17 and GMP. No new calculation writes to the two source worktrees. The named commits are local inputs.

## G4

[`census.py`](census.py) replays fresh ghosts at zero and one for all 231 pairs with $a+b\le20$, including all 41 pairs with an empty run. It constructs the run lists literally and tests their boundary coefficients as well as the closed G4 decision. The cap at **both** centers is $W(a+1)W(b+1)$ inclusive. An unresolved row is recorded only as strictly beyond the cap. At least one lead is reached for every pair. The recorded [log](census.txt) lists caps by total and hashes the ASCII trits with no newlines, ordered by total, $a$, then center.

Among the 25,391,550 trits the outcomes were 165 strict $d_0<d_1$, 47 equalities and 19 strict $d_0>d_1$. Of the 47 equalities, 23 have matching signs and 24 have opposite signs. This extends the earlier finite triangle by four totals.

## G5

[`placement.py`](placement.py) authenticated the 20 saved two-center rows of Vela's run against the length, first term and SHA-256 of Astra's independent replay. These are **existing** bytes, covering 69,961,556 trits. I separately recomputed all six origin rows for $M\le3$ with Astra's driver and checked byte equality (968,550 trits). The end-to-end comparison for $M=4$ uses the authenticated rows. No new full total-26 replay is counted.

For every $1\le H<J\le M\le4$ the code forms the actual difference from shift zero through $rG$ inclusive and checks every shift against the formula, including the correction at the endpoint. The ten intervals contain 77,122 positions. In [the log](placement.txt) trits 1 and 2 mean positive and negative. The cap is the shift after removing $t^{5q}$. At $M=4$ the two leading shifts are as follows.

| $H$ | $J$ | First shift | Second shift | Both signs | Inclusive cap |
|---:|---|---:|---:|---|---:|
| 1 | 2,3,4 | 486 | 648 | positive | 729 |
| 2 | 3,4 | 4,536 | 4,617 | negative | 6,561 |
| 3 | 4 | 39,528 | 39,609 | negative | 59,049 |

[`prefixes.py`](prefixes.py) computes five more origin prefixes for each $H=1,2,3,4$ by fresh integer ghosts. Here $j=3H$, $r=3^{j-1}$ and $w=1^{2j-1}$. The tags label files, each containing unshifted ASCII trits without a newline.

| Tag | Word | Inclusive degree | Check |
|---|---|---:|---|
| P | $w$ | $3r$ | common odd unit |
| T | $w2$ | $6r$ | provisional negative sibling |
| Q | $w21$ | $12r$ | retained-path odd unit and square |
| S | $w111$ | $16r$ | single update including endpoint |
| V | $w211$ | $18r$ | old odd correction after adding the square |

D through $48r$ is the origin row at $(M,H)=(H,H)$, including when $H=4$. The V check uses the dot product of the shifted Q row with its reversal to compute a single square coefficient. The normalized S and D comparisons check whole rows. For the product check, $P=-1+p$ and $p$ starts at or above $2r/3$, so $-P^{16}=-1+p$ through $r$. The sparse multiplication therefore needs only shifts of $T^3$. This test uses the original trits as inputs. It does not derive those inputs from the two placement formulas.

## Commands

Run from this directory. The archive step obtains the two exact implementations without depending on a merge or checkout change. To reuse authenticated rows, supply their directory in place of `"$T/rows"` in the last command and omit the Vela compilation and replay. A fresh replay can take several minutes. Set the last argument of `review.py` to 1 for serial execution.

~~~sh
set -e
T=$(mktemp -d)
A=research/geometry/astra/two-run-excess
V=research/geometry/vela/two-run
root=$(git rev-parse --show-toplevel)
git -C "$root" archive 2ec586d8932c798adce307442c3f0925e076a641 "$A" | tar -x -C "$T"
git -C "$root" archive 64e43b5d84d9ac085cd21ba901fdcea6de18fac4 "$V" | tar -x -C "$T"
c++ -std=c++17 -O3 "$T/$A/direct.cpp" $(pkg-config --cflags --libs gmp) -o "$T/direct"
python3 -B census.py "$T/direct" 20 3 >"$T/census.txt"
cmp census.txt "$T/census.txt"
python3 -B prefixes.py "$T/direct" "$T/prefixes"
c++ -std=c++17 -O3 "$T/$V/ghosts.cpp" $(pkg-config --cflags --libs gmp) -o "$T/ghosts"
python3 -B "$T/$V/review.py" "$T/ghosts" "$T/$A/results.tsv" "$T/rows" 2
python3 -B placement.py "$T/direct" "$T/$A/results.tsv" "$T/rows" "$T/prefixes" >"$T/placement.txt"
cmp placement.txt "$T/placement.txt"
~~~

The repository's `python3 -B check.py` also passed at the review base. A practical next experiment would use a larger driver or a separate exact coefficient method to test the $H=4,J=5,M=5$ prediction against a complete later placement. The existing driver accepts words of at most 28 digits. That placement requires 34.
