# Reproduction and scope

Work from this folder with assertions enabled. The checked inputs for this investigation are based at ff62d4bdbfa3d3b6ce6df343b9a3d44d877d2afb. Python 3.9.6 and NumPy 2.0.2 were used here. Only the optional arithmetic census and control use GMP and a 64-bit C++17 compiler.

## Certificates

```sh
python3 jets.py
python3 pair_jets.py
python3 certificate.py
python3 fibers.py
python3 sharp.py
python3 renewal.py
python3 frontier.py
```

* [jets.py](jets.py) checks the low scalar coefficients and the finite identities used in [the local proof](arithmetic.md). The all-index carry estimates and the interpretation of the identities require the mathematical argument.
* [pair_jets.py](pair_jets.py) checks the nine-sign matching contact and 162 finite tests with guarded coefficients. See [the jet calculations](jet-tests.md) for the precision and the cancellations they separate. The repeated-pair argument in [coupled.md](coupled.md) is mathematical.
* [certificate.py](certificate.py) regenerates the graph, checks prefix codes and live states, counts masks of length 15, verifies the spacing claims by finite closure and proves the row and logarithm inequalities. Use `python3 certificate.py --export /tmp/zero-memory.json` to save every block label, an example history, block destinations and the unminimized and minimized digit tables and minimized mask table. Entry is 0, sink is −1. The labels are nested arrays in the order used by [returns.py](returns.py). The first field selects the matching section of the proof.
* [fibers.py](fibers.py) verifies the two potential inequalities in [the overview](README.md) for every digit state and window. The all-mask table has 2,378,812 positive cells and the typical-mask table 2,379,392. A cell of weight zero need not be visited. The proof of the almost sure statement is separate from the integer checks.
* [sharp.py](sharp.py) improves the first table to the exact graph optimum using [77 context seeds](contexts.txt). It reconstructs 18,577 contexts, generates an integer table and checks 75,682,698 inequalities plus the infinite sign tail. The 14-sign equality case is counted directly. [The proof](sharp.md) explains the change of scale needed to certify exact equality.
* [renewal.py](renewal.py) brackets the exact iid-mask exponent in [the regeneration argument](renewal.md). It checks the four-zero reset, 38,762 contexts, geometric and arithmetic means, both rate inequalities, every length from 58 onward by the tail support check, and rational bounds on the logarithms. Floating point only selects candidate integer entries.
* [frontier.py](frontier.py) reads the pinned graph only as a comparison. It checks the Git blob 4e7e2eb5ccf4d382018fd1a48ff948411ac02075, generates the shortest preimages of its states 470 and 472 and compares with the representatives in the supplied Chapter 20 external research note. All 56 shortest completions and 16 listed representatives (70 distinct), plus 1011111111, are in the new graph.

The product search follows all old paths, allowing the new component to enter an absorbing forbidden state. It visits 383,488 pairs. The first word certified by the old graph and omitted here is 1211221201101211221121. Among common prefixes leading to 470 or 472, the two unresolved product pairs on the missing digits have witnesses 12220210122011 and 12220210211022. Thus a blanket substitution for those old states would exceed the scope of the short tests. The comparison uses neither the alleged missing probability mass nor hypothetical redirections as a proof.

## Optional integral ghost cross-checks

The chapter's [long.cpp](../replay/long.cpp) works by successive precision doubling, starting at 128 and requiring a nonzero coefficient by 65,536. At 1 it stores the square of the centered variable and doubles the printed order. For the formal comparison, [formal_source.py](formal_source.py) changes just the initial ghosts and the number of output places. Its input is $[x]$ and its pending suffix is the sum of its Verschiebung shifts. Both censuses share the same arithmetic engine. They are independent of the graph construction.

```sh
out=$(mktemp -d)
python3 formal_source.py > "$out/formal.cpp"
c++ -std=c++17 -O3 "$out/formal.cpp" -lgmpxx -lgmp -o "$out/formal"
c++ -std=c++17 -O3 ../replay/long.cpp -lgmpxx -lgmp -o "$out/long"
c++ -std=c++17 -O3 control.cpp -lgmpxx -lgmp -o "$out/control"
"$out/formal" 13 0 0 > "$out/formal13"
"$out/long" 13 7 35 > "$out/real13"
python3 audit.py --depth 13 "$out/formal13" "$out/real13"
python3 frontier.py --actual "$out/real13"
"$out/control" 220001 22212121111
"$out/control" 2201000 1101010110101
"$out/control" 2201000 12220210122011
"$out/control" 2201000 12220210211022
"$out/control" 2201000 1010220010110101
"$out/control" 2201000 21022012021022012
```

On Apple Silicon with Homebrew GMP add `-I/opt/homebrew/include -L/opt/homebrew/lib` to the compiler commands. OpenMP is optional for the breadth-first census. To compare against the external bundle as data, add `--archive /path/to/Chapter20-Dimension-One-Research-Replay.zip` to the frontier command. No external attachment is needed to regenerate the certificates or verify the terminal multiplicities.

[audit.py](audit.py) checks BFS labels, positivity, raw orders against $(10f,8f)$, and visible label predictions at all reached complete block boundaries with children. Both tables go through depth 13 after 000 for 35. Each includes 2,391,484 rows counting the root. The graph comparison tests 476,847 complete boundaries with children, from 1,735 distinct arithmetic states. All raw pairs agree with the formal scaling even on words outside the graph. All comparisons passed, including every prefix in the supplied 70-word JSON. The 56 completions have terminal first orders 1000, 1120, 1140, 1340 and 1500 with multiplicities 8, 4, 4, 8 and 32. Additional controls 110210122011, 110220122011 and 101022222222 end at $(7040,5632)$, $(7080,5664)$ and $(5670,4536)$ respectively. The last case detects an incorrect simplified return test that ignores the slot-2 correction. See [the late return calculation](jet-tests.md).

SHA-256 of the uncompressed lines, including the root and final newline follows.

```text
87db5f76ad78e0db818377d6c5645edfae3e227eab04159bf8fe481ff756e5c2  formal13
b9811bf538445021ca87c4302fa4b99f5abe292196beb4ec5115643c1a867a14  real13
```

[control.cpp](control.cpp) uses the unshortened integral ghost update for every digit, including the final two. The fixed precision is 65,536 coefficients, with an assertion on every reported nonzero reading. For 251 at native width the first ten extension stops agree, then the raw pair is $(6192,4968)$. All five 35 extensions pass at every stop. The first ends at $(5360,4288)$, both product witnesses at $(21120,16896)$, and the two longer examples at $(12960,10368)$ and $(56520,45216)$. Here the seed and word have at most 26 digits together, so even at twice the working precision the largest packing bound $2^{17}(3^{28})^2$ is below $2^{128}$. The first test is why the high entry inequalities alone cannot justify a universal continuation. See [Eight and zero §1](../Eight-and-zero.md).

These checks do not constitute a verification of every infinite preimage of a graph state. In particular the graph tests cover some transitions beyond the arithmetic census. See [the review record](review.md) for the precise scope of the read-only checks. The arithmetic simulation remains outside Lean.

## Additional sign-continuation certificate

```sh
python3 continuation_jets.py
python3 continuation.py
python3 renewal.py --extended
python3 frontier.py --extended
python3 audit.py --depth 13 --extended "$out/formal13" "$out/real13"
```

[continuation.py](continuation.py) retains all base edges and adds overlapping proof options justified in [the continuation argument](continuation.md). The optional export flag takes a JSON path as above. Here the block targets are lists of alternatives. The small polynomial script checks the additional finite expansions. The 162 tests of pair_jets also check that their leading order differs from $8/3$ throughout the guarded intervals.

The enlarged certificate includes every assignment of both families in [§6](continuation.md) and the listed free-sign cylinders. The extended renewal check recomputes the zero reset and both potential tables with 157 rows. The extended census checks all proof choices, reaching 537,907 block boundaries with children in 1,783 states. The product comparison with the pinned old graph visits 432,265 pairs. The earlier witnesses 12220210122011 and 12220210211022 are covered. Other paths still reach the two unresolved pairs, for example 1221110210122011 and 1221110210211022. The first old-only word is unchanged. These comparisons are diagnostics and have no role in proving the union's growth.

## Refined graph

```sh
python3 transverse.py
python3 refinement.py
python3 renewal.py --refined
python3 frontier.py --refined
python3 audit.py --depth 13 --refined "$out/formal13" "$out/real13"
```

Use the current jets and pair_jets scripts above as well. The scalar check now includes slots 0 through 8. [transverse.py](transverse.py) verifies the 80 projected rows, the T00 contact identity for group E, 109 direct short guards and 66 stronger-entry tests. See [the proof and precision schedule](transverse.md). The graph script accepts the same export flag as continuation. Its [proof](refinement.md) describes the additional return labels. The renewed potentials check 198 live zero destinations and use the five-zero return.

The arithmetic audit checks 826,637 boundary occurrences with children in 1,813 distinct states for each table. As in the earlier graphs, this checks only predictions visible in the first-order census. The refined product with the pinned graph reaches 432,759 pairs. All 70 controls pass, and the first old-only word and two remaining 470/472 witnesses agree with the extended comparison.

## All assignments of the extremal base mask

[mask.cpp](mask.cpp) prunes the integral ghost census to
$ss0s0ss0s0s^8$ after the opening. Use the same temporary directory and
generated formal source as above.

```sh
c++ -std=c++17 -O3 -DFORMAL_INPUT -I"$out" mask.cpp -lgmpxx -lgmp -o "$out/mformal"
c++ -std=c++17 -O3 mask.cpp -lgmpxx -lgmp -o "$out/mreal"
"$out/mformal" > "$out/mformal18"
"$out/mreal" > "$out/mreal18"
python3 mask_audit.py "$out/mformal18" "$out/mreal18" --census "$out/formal13"
```

The two tables contain all 32,875 distinct prefixes including the root, with 16,384 leaves. [The audit](mask_audit.py) reconstructs this set independently and checks the shorter formal entries against the depth-13 census. The 18 distinct terminal formal orders range from 6,912 to 14,616. All raw readings are positive and equal to $(10f,8f)$, including all 3,328 assignments omitted by the base graph. This verifies the finite example in [continuation §6](continuation.md). Its infinite repetition uses the separate arithmetic argument.

The last two digits are signs. The fast terminal step from the chapter replay uses one parent per twelve-bit prefix of sign choices, with indices 4096 through 8191. Earlier steps use the unshortened ghost recursion, doubling the number of coefficients from 128 until every required reading is positive. Final precisions were 16,384 in the formal calculation and 262,144 and 65,536 at the two places for 35. The packing bound, even at twice the largest precision, is $2^{19}(3^{27})^2<2^{128}$. Both builds use one worker. The raw replay can take over an hour.

```text
b4e6a53ef720322fcee3e3a1c11348617ef33d12927d773509ea1ad9b2a51c9b  mformal18
a7b390466e20dbe8ce5a2b7c652616b48adc7e3a39ac7f6a56a3a33c033b5673  mreal18
```

## Deep graph

```sh
python3 jets.py
python3 deeper_jets.py
python3 deeper.py
python3 renewal.py --deeper
python3 frontier.py --deeper
python3 audit.py --depth 13 --deeper "$out/formal13" "$out/real13"
```

Retain the earlier jet tests as well. The [scalar check](jets.py) includes slots 0 through 12, with common cutoff below degree 2674. [deeper_jets.py](deeper_jets.py) checks the two half-order identities, four- and twelve-sign tests, 36 two-zero comparisons and 280 interval tests. [deeper.py](deeper.py) verifies the exceptional set, graph sizes, growth, mask counts and infinite families of [the deep graph](deeper.md). Its optional export uses the same format as continuation. The iid calculation uses 293 live zero destinations and a five-zero return.

The depth-13 order comparison reaches 1,010,829 boundary occurrences with children in 1,842 states per table. The comparison with the pinned graph visits 433,303 pairs. All 70 controls pass. The shortest old-only word remains 1211221201101211221121. The still unresolved pairs on the exits from 470 and 472 have witnesses 110011111211212022 and 110011112121111011. All finite comparisons concern the specific prefixes tested.

## Uniform bound from the deep graph

Run `python3 uniform.py` with the earlier deep graph checks. It constructs the folded graph from scratch, then uses [the run calculation](sharp.md#the-stronger-uniform-bound) with discount $247/125$. It checks all 117,965,316 context inequalities, including both parities of the infinite tail. The 45 context seeds are the only additional data. Run `python3 sharp.py` to verify the separate sharp result for the base graph.

## All masks at length 16

```sh
python3 jets.py
python3 pair_jets.py
python3 bands_jets.py
python3 bands.py
python3 frontier.py --bands
python3 audit.py --depth 13 --bands "$out/formal13" "$out/real13"
```

Keep the earlier graph and jet checks. [bands_jets.py](bands_jets.py) verifies 84 guarded suffix tests in 102 interval or point comparisons. The six outer suffixes also occur in the finite list, so there are 78 distinct sign strings. [bands.py](bands.py) checks the graph sizes, all three growth estimates, the five spacings and the full level counts in [the argument](bands.md). It also reconstructs every incomplete mask at length 17 from the simultaneous graph and recounts those assignments by state. Use the same optional export as above.

The scalar verifier now recovers slots 0 through 12 below degree 2674. For $m=3^j$ it multiplies the normalized ghost equation by $3m$ and computes the numerator modulo $9m$. The program checks exact divisibility by $3m$. The earlier slot $i$ is multiplied by $3^{i+1}$, so its power needs only modulus $3^{j-i+1}$. Positive packed coefficients have base strictly larger than the convolution bound. All earlier scalar and suffix tests still run.

Through depth 13, each table gives 1,012,183 tested block boundaries in 1,850 states with children. The old graph comparison visits 433,470 product pairs. The first old-only word is still 1211221201101211221121. Witnesses for the two incomplete pairs on the specified exits of 470 and 472 are 110012220210122011 and 110012220210211022. All 70 finite controls pass.

## Second implementation of the graph comparison

```sh
python3 deeper.py --export "$out/deep.json"
python3 bands.py --export "$out/bands.json"
python3 -I export_audit.py "$out/deep.json"
python3 -I export_audit.py "$out/bands.json"
```

[export_audit.py](export_audit.py) uses only the standard library and the exported block, digit and mask tables. It splits pending words on the next digit, stores identical suffix rules together, and compares reachable subsets to the published digit states. At every possible next digit the two descriptions agree on whether the word can continue. The second traversal forms the set of **all** digit states for each mask prefix and rejects a transition whenever any permitted letter would fail. All minimized states must be reached.

| Export | Digit subsets after sharing suffix rules | Digit states | Simultaneous subsets | Mask states |
|---|---:|---:|---:|---:|
| Deep | 67,819 | 4,981 | 30,057 | 3,880 |
| Length 16 | 68,382 | 5,346 | 32,694 | 4,047 |

As negative controls, changing the entry block table to a single zero loop, deleting digit 1 at entry, or deleting the entry sign transition from the mask table each failed the comparison. These are author checks of the reductions from the supplied block rules. They provide no additional arithmetic assumption or proof.

## Longer two-place census for 35

**Scope.** The formal table was completed and checked. The full raw run was interrupted before the table was written. The exhaustive two-place comparison therefore remains at depth 13. The raw commands below are for reproducing the pending check.


Use the same temporary directory and compiler flags as for the [depth-13 run](#optional-integral-ghost-cross-checks). This replay targets **35 after 000**. The separate detector program for 737 is unchanged. Allow several hours on a laptop and about 1.1 GB of working disk space for the two new tables.

```sh
python3 formal_source.py > "$out/formal.cpp"
c++ -std=c++17 -O3 -pthread -DFORMAL_INPUT -I"$out" depth15.cpp -lgmpxx -lgmp -o "$out/f15"
c++ -std=c++17 -O3 -pthread depth15.cpp -lgmpxx -lgmp -o "$out/r15"
"$out/f15" > "$out/formal15"
"$out/r15" "$out/formal15" > "$out/real15"
head -n 2391484 "$out/formal15" | cmp - "$out/formal13"
head -n 2391484 "$out/real15" | cmp - "$out/real13"
python3 audit.py --depth 15 --bands "$out/formal15" "$out/real15"
```

[depth15.cpp](depth15.cpp) uses three workers and the same integral ghost routines as [the chapter replay](../replay/long.cpp). It divides the tree by the first two digits. The formal run doubles precision from 128 on unresolved subtrees with a limit of 65,536 coefficients. The raw run computes the two responses independently of the graph. It uses the largest formal order $m$ still needed below each node solely to set a truncation budget. Use $10m+1$ coefficients at zero and $4m+1$ at one in the squared variable. Each raw order must be detected **inside** its budget. A larger unexpected order would leave the calculation unresolved and stop the program. The input orders never supply missing output coefficients.

The raw run uses $N=23$ and modulus $3^{24}$. With $m\le4374$ the largest budget is 43,741. Even allowing twice the precision for the centered expansion, $2^{17}(3^{24})^2<2^{128}$, the widest packing limit. The first two levels have unique writers and each subsequent subtree occupies disjoint indices. The final two steps use the chapter's short formulas. Both calculations and the depth-13 replay share arithmetic code. The comparison tests the budgets, indexing and two-place scaling, without supplying an independent derivation of the underlying Witt identities.

The formal run produced 21,523,360 rows including the root, with 14,348,907 leaves. Its SHA-256 is `edc0c09baeae955903410400a722d87b7e5a234cd95d12fd9a8a3aa2316bcd5d`. The first 2,391,484 rows matched formal13 byte for byte. Running `python3 audit.py --depth 15 --bands "$out/formal15"` without the raw argument checks 10,303,887 formal boundary occurrences in 3,391 states with children. A separate full-step control, `"$out/control" 2201000 110111111111011`, agreed with the scaling at every prefix and gave $(43740,34992)$ at the largest formal order 4374. This single path does not establish the scaling throughout the tree.
