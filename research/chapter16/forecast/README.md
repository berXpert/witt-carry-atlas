# Length eleven tests the two-step forecast

Base 70c90196bcab9ca19b97bb03bb2783074d078355. We froze the
[forecast](forecast.txt) before measuring the new endpoints, using three
times the length-nine values from the [first ten lengths](../truncate/README.md).
The SHA-256 sent to the coordinator before the run was
`e8d02389acb5135d9ec86df14db7bce8000f9d937354868217835efbddc862c9`.

Read one ternary parent response at degrees 2 through K inclusive.
The four targets are whether the two signed child orders differ,
which is larger (including equality), the ordered pair itself, and
the entire input word. Each endpoint is the least K that determines
its target on the indicated population.

| Population or estimate | Tie | Sign | Pair | Word |
|---|---:|---:|---:|---:|
| Forecast | 759 | 837 | 837 | 870 |
| All 177,147 words | 757 | 887 | 887 | 887 |
| Observed minus forecast | −2 | +50 | +50 | +17 |
| 2,048 zero-free words | 757 | 887 | 887 | 887 |
| 175,099 words containing zero | 577 | 702 | 708 | 870 |

All four exact predictions failed. The forecast came within two degrees
for the tie flag but missed the coincidence of the final three endpoints.
For example, 21111221122 and 21111221211 agree through 886 and have
opposite order pairs (1245,972) and (972,1245). Even knowing the tie flag
would leave their sign ambiguous. The words 21112212112 and 21112212121
agree through 756 and have pairs (1134,972) and (972,972).

## Where the last collisions occur

Count all unordered pairs with different target labels that agree through
K−1, using each target's own endpoint. The counts on the full population
are 4, 2, 2, 2 respectively. Every such pair consists of zero-free words.
Within the population containing zeros the counts are 4, 20, 8, 2.
Here both words in every last collision contain exactly one zero.
In particular the word obstruction 21111221022 versus 21111221011
lasts through 869, yet the orders are (870,870) for both.

All four endpoints decrease strictly as the exact zero count runs from
zero through ten at this length. This is a finite observation. See
[results](results.txt) for every stratum. A zero endpoint there denotes
a constant target if present. The single all-zero word is omitted from
the fixed-count table and included in both applicable populations.

## Reproduction

With Python 3, g++, OpenMP and GMP, from the repository root run

```sh
D=research/chapter16
T=$(mktemp -d)
export OMP_NUM_THREADS=4
g++ -O3 -std=c++17 -fopenmp "$D/ancestry/scan.cpp" -lgmpxx -lgmp -o "$T/scan"
"$T/scan" 11 > "$T/atlas11"
python3 "$D/forecast/check.py" "$T/atlas11" > "$T/output"
diff -u "$D/forecast/results.txt" "$T/output"
```

The [generator](generate.py) temporarily adapts the same ghost scan,
dropping the unused child coordinate for the parent readings. Starting
at exclusive cutoff 128, retain each unique row and double precision
only for members of unresolved groups. A previously unique prefix stays
unique at every higher precision, so the retained strings are prefix-free.
Only 8,846 words needed the final pass at cutoff 1024. The [check](check.py)
sorts these strings and compares adjacent rows as in the first ten lengths.
For the last collisions it enumerates every pair inside each prefix class
and checks their first differing degree directly.
