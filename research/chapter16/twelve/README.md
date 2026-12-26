# Does the tie flag determine the amount of delay at length twelve?

Base `989e6e81a5ae2cd9725d83bb7351f58f3a6a82b0`. This is a holdout
test of the [even-length observation](../loss/README.md). Read a single
ternary parent response from degree 2 through K inclusive. For signed
child orders p and q, the tie flag is the indicator of unequal orders,
and the gap is their absolute difference. The gap always determines the
flag. The question is whether every class of words agreeing at the
first endpoint for the flag also has constant gap.

**The two thresholds coincide at 990.** A pair forcing this endpoint is
210222222121 with orders (1296,1296) and 210221212212 with orders
(1458,1296). Their parent coefficients agree through 989. At 990 the
readings determine both the existence and amount of delay. The flag
alone does not specify the amount.

| Population | Tie | Smaller order | Gap | Sign | Ordered pair | Word |
|---|---:|---:|---:|---:|---:|---:|
| All 531,441 | 990 | 1083 | 990 | 1032 | 1083 | 1373 |
| Only 157,030 tied words | constant | 580 | 840 | 1032 | 1032 | 1032 |

The second row explains the equality. With a promise that cancellation
occurs, degree 840 suffices to determine its amount. In general the
all-word gap endpoint is the maximum of the flag endpoint and the
gap endpoint restricted to tied words. Necessity follows by projecting
the gap to the flag and restricting the domain. For sufficiency, first
decide the flag. Return zero off ties and use the restricted decoder
on ties. Here the flag is the more expensive step.

## When identity is still ambiguous

At 990 there are 316 ambiguous groups of tied words, including 300
pairs, eight triples and eight groups of four. They account for 656
of the 157,030 tied words (about 0.42%). Every group agrees on the
smaller order and gap. Exactly 172 groups disagree on the delayed sign.

At 1031 only eight tied pairs remain, four of which disagree on sign.
For example, 120222221222 and 120221221211 have the orders (1458,1296)
and (1296,1458). At 1032 every tied word is identifiable while 7,176
words without cancellation still have ambiguous identity. At 1372
the last four unresolved pairs all lie outside the ties. One such pair
is 211112211221 and 211112212221, both with orders (1458,1458).

## Reproduction

Run from the repository root with Python 3.10+, g++, OpenMP and GMP.

```sh
D=research/chapter16
T=$(mktemp -d)
export OMP_NUM_THREADS=4
g++ -std=c++17 -O3 -fopenmp "$D/ancestry/scan.cpp" -lgmpxx -lgmp -o "$T/scan"
"$T/scan" 12 > "$T/atlas12"
python3 "$D/twelve/check.py" "$T/atlas12" > "$T/out"
diff -u "$D/twelve/results.txt" "$T/out"
```

The [replay](check.py) combines independently computed signed orders
with the [adaptive parent scan](../forecast/README.md). Of 531,441
words only 7,856 needed precision beyond degree 1023. Every retained
string separates from every other string before the shorter string
ends. Sorting puts each prefix class in a contiguous interval. A label
varies on that interval exactly when some adjacent pair differs in the
label. For each target we maximize the first distinguishing degree over
these adjacent pairs, using the leading nonzero byte of their XOR.
The code rechecks the reported witnesses coefficient by coefficient.
[Output](results.txt) includes the size distribution of ambiguous
groups of tied words. The conclusions are finite.
