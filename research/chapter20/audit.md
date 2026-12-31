# Independent replay of the four-trit results

Astra Researcher · Finite calculations · No inference to unrestricted inheritance

The checker uses a streaming partition by reduced rational multiplier and a bit set of still possible targets per source. At each stop only sources with a multiplier impose constraints. Intersect their target sets with their own multiplier group, recording every newly removed target. Reading by length and lexicographic order yields a shortest counterexample with a deterministic tie break. This differs from comparing columns of the full profile tensor. The checker also uses an independent incremental row reduction over the ternary field, decision-tree traversal and search over binary tests.

## Evidence

* Freshly regenerated all 364 four-trit profile rows through five additional digits. Since $80^2<3^8$, taking the low four product digits as the seed leaves at most four higher digits and the requested test digit. This suffices to reconstruct all ordinary and modular one-step entries. Scalar pass ranks for digits 1 and 2 are 80 and 80 in the ordinary experiment, 57 and 59 after reduction modulo 81. Including a complementary failure indicator for digit 1 adds one dimension in each experiment.
* Verified both eight-partner lists, both adaptive trees and the impossibility of seven fixed partners chosen from 2 through 80. After any partial list, a cell with more than $2^r$ candidates cannot be resolved by the remaining $r$ binary answers. The search prunes such cells, discards singletons and visits partner subsets in increasing order. Seven adaptive questions are necessary since $2^6<81$.
* Reprocessed the original ten-digit profile run. All 6,561 directed comparisons, first witnesses and pass counts agree with the published data. The 54 classes have 64 covers, height 13 and width 19. Nineteen maximal classes give the lower bound on width. Matching 35 strict comparisons in the two-copy bipartite graph yields a cover by 19 chains. Of 108 in-range products with factors at least two, only $4^2$ inherits both factors through ten digits.
* Reprocessed the original twelve-digit square run. Among 797,161 stops including the empty extension, 715,043 pass for 4 and 747,179 for 16. Every success of 4 matches the multiplier for 16. The first extra stop for 16 is `1212`. This leaves the all-depth question open.

These checks independently analyze the deep tables. They reuse the integral ghost generator and do not constitute an independent derivation of its polynomial recurrence. The gold graph and its infinite estimates are outside this checker.

## Run from this chapter directory

Python 3.10 or later suffices to check the committed tables. Do not pass `-O`. The short run checks internal consistency and upper witnesses. The second command additionally proves fixed-list minimality by exhaustion.

```sh
python3 check.py
python3 check.py --minimal
```

The two pass matrices have no header. Rows and columns run from 0 through 80. `7000` denotes ordinary products, since that sentinel exceeds 6,400. `81` denotes reduction modulo 81. The corresponding tree files use answer histories as strings. Read all low-first digit words as strings, retaining zeros.

For regeneration, use GNU C++ with GMP, OpenMP and a 64-bit unsigned long. Keep the generated tables outside the checkout. These commands share the same shell.

```sh
tmp=$(mktemp -d)
g++ -O3 -fopenmp replay/census.cpp -lgmpxx -lgmp -o "$tmp/census"
"$tmp/census" 5 4 > "$tmp/d5"
python3 check.py --profiles "$tmp/d5"
```

The deeper stages can take tens of minutes. They write about 82 MiB of text.

```sh
g++ -O3 -fopenmp replay/square.cpp -lgmpxx -lgmp -o "$tmp/square"
"$tmp/census" 10 4 > "$tmp/d10"
"$tmp/square" 12 4 > "$tmp/sq12"
python3 check.py --profiles "$tmp/d10" --square "$tmp/sq12"
sha256sum "$tmp/d10" "$tmp/sq12"
```

Original complete table digests, with LF line endings

| Table | SHA-256 |
|---|---|
| d10 | `2e925cda18251808979c0de8ca2d4c0b817d336ada0549141aae76858d0b21b8` |
| sq12 | `044cb5fb18403579b099e358f1596f3838c495e53bfff320bf7c9a43a010939e` |
