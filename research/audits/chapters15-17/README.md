# Review of Chapters 15–17 and a proposal for Chapter 18

Reviewed integrated `origin/main` at `31c7e7a334b62f37f3a178d9857427b886ffa640`
through PR 34, Chapter 17 cycle 6. Local branch `codex/vela-chapter-review`.
This is an internal research review. New arguments below await independent
review. The [claim register](../../CONJECTURES.md), original experiments
and Lean sources retain their status at the reviewed revision.

**First priority · Chapter 17.** Two `1201` stems defeat a natural
extrapolation of the latest `2102` result. A larger search confined
to the old finalists would give a misleading endpoint. Freeze the
wider comparison before generating the full 22-digit family.

| Chapter | What can close | Most valuable continuation |
|---|---|---|
| 15 · Reconstruction and contact | Accept the existing reconstruction theorem and five equality pairs. [A stronger residual bound](contact.md) rules out 28 and gives all six minima at $n=7$. | Compare flag and word protection on exactly the same five-digit instance. |
| 16 · Tensor geometry | [An integer-dimension argument](hexagon.md) settles the regular hexagon at $[2,19]$ and $[2,20]$, including extra sites with cycles. Width ten suffices for both identification and full cost. | Prove central rank growth. Separate the high-stem converse from the rank question. |
| 17 · Reconstruction, computation and protection | Retain the twenty-digit family thresholds. [The new 22-digit test](next22.md) closes one fixed suffix comparison for residue-two stems. | Prove or disprove the global three-loss cutoff 242022 within the two seed families. |
| 18 · [Choosing the next coefficient after a loss](chapter18.md) | The pilot gives an exact six-bit separation and a one-survivor construction at binary and ternary lengths. | Determine when a reader needs the value of a surviving coefficient to choose a replacement. Start at $p=m=13$. |

## Findings that change the next experiment

1. **The published twenty-digit cutoff survives replay. Its apparent scaling fails.**
   [Cycles 5 and 6](../../chapter17/forecast/README.md) correctly distinguish
   a forecast of maxima from coverage. At degree 80136 the forecast
   covered 3,107 of 4,577 short opposite-flag pairs. The census and
   [projection](../../chapter17/exclusion/README.md) agree on 80568 for
   three erasures. They share transfer arithmetic. At 22 digits, `12011121221122`
   followed by `11211211` versus `11221121` changes at 236196, 242010,
   242016 and 242022. Even **one** erasure defeats the tripled three-loss
   endpoint 241704. These are lower bounds for a family of 1,048,576
   words. The [test](next22.md) exhausts only 1,344 selected pairs.
2. **A latent indexing error weakens the five-digit exclusion as a reusable verifier.**
   In [exclude.cpp lines 7, 30 and 37](../../chapter16/origin/exclude.cpp#L7),
   13,502 opposing pairs require 211 64-bit words. The code allocates
   212, complements them and masks the last. That leaves 64 artificial
   candidates beginning at index 13,502. If the intersection of possible
   fourth degrees survives the real rows, the code can read beyond
   `col`. The [corrected scratch replay](flag.sh) computes the ceiling,
   masks only a partial word and checks the index before each access.
   It again finds **zero** four-degree separators. Together with the
   five pivots this retains the ordinary minimum five. Apply that fix
   to the source before adapting the search. The one-loss question
   remains open.
3. **The next census needs wider types.** The [row representation](../../chapter17/twenty/census.cpp#L15)
   allows at most 32,768 relative positions. Reaching 242022 requires
   84,559, and the [current generator](../../chapter17/localization/seed.cpp#L23)
   stops at fourteen digits. The [forward control](forward22.sh)
   demonstrates the larger seed calculation on two prefixes. Keep
   assertions on. Merely changing a requested length cannot work.
4. **Two planning notes have fallen behind the evidence.**
   The [15.4 closing paragraph](../../chapter15/erasure/README.md#L176)
   says three intervals. Its updated table leaves two, $q_*(3,5)\in[7,8]$
   and $q_*(2,7)\in[9,11]$. The [16 roadmap](../../chapter16/README.md#roadmap)
   calls for a comparison already [made at nine and eleven](../../chapter16/roots/reversal.md#first-comparison-across-cuts).
   At thirteen split the sample by equal versus unequal parent depth first.

## Closure tests by chapter

### 15 · Keep three claims separate

* **Reconstruction.** C15.1–2 give the leading difference and optimal
  field-symbol count for known length. They are formal results. Contact,
  placement recovery and one-loss costs have separate evidence.
* **Contact.** The [36-coefficient calculation](contact.md) raises
  $\deg_t R\ge28$ to $\ge40$ for $n\ge5$. Neither the least truncated
  product nor the $n=7$ minimum 1288 establishes the sharp global bound.
  To continue, intersect the surviving degree-20 reversals with actual
  $r_0\bmod81$ before widening again. The next full row is $n=8$.
* **Cartier.** The [strict inequality](../../chapter15/review/cartier.md)
  compares centers within a word. C15.6 asks to distinguish different
  placements at fixed eligible $k$. In the [archived rows](../../chapter15/review/centers.txt),
  column 11 alone has 2, 3, 5, 6, 8, 9 distinct values at
  $k=3,4,6,7,9,10$, restricting to $1\le h<k$. Test $c_1$ alone and
  the pair at $k=12$, all eleven placements. A repeated $c_1$ only
  refutes the stronger guess. A repeated pair refutes C15.6.
* **Five ternary digits.** Use all 243 words and all degrees 1–716.
  For one known erasure, require two hits on 13,502 cross-flag pairs
  or on all 29,403 word pairs. Search six and seven for the flag,
  seven for identity. The eight-reading upper bound covers both.
  Apply [C15.12](../../chapter15/minima/five.md) only on the identity
  side. A verified separation or equal minima closes this comparison.
  The [single extra reading at eleven digits](../../chapter16/guard/README.md)
  protects a retained window for the flag, so C15.9 stays open.

### 16 · Finish the geometry and isolate the arithmetic

* **Regular geometry.** Review the [valuation correction](hexagon.md)
  independently. Its first unresolved control is $[2,18]$, with two
  deficient directions. Keep the clustered placement separate.
* **Central ranks.** Target [C16.55](../../chapter16/central/limit.md)
  before full equality. At $a=\lfloor(n-1)/2\rfloor$ a scalar minor of
  size at least $3^a/n^c$ for fixed $c$ at all large lengths suffices
  for the half-cost limit. The [last scalar alone](../../chapter16/central/README.md)
  already misses full rank at seven. Seek a family of minors or a
  structural loss for every late scalar. More exact short ranks alone
  cannot settle the limit.
* **High stems.** The [length-twelve result](../../chapter16/roots12/README.md)
  of 17,126 per side uses direct measurements and transfer identities.
  It does not establish the universal converse. Before a first exceptional
  zero, attack the [two zero boundaries](../../chapter16/roots/README.md)
  and the [27th-power comparison](../../chapter16/highroot/README.md)
  separately. At thirteen preserve the forecast of 55,194 per side
  and 12,532 last-sign mismatches as conditional. The reversal flag,
  companion discrepancy and Chapter 17 child-delay flag mark different
  events. Keep their rank tables separate.

### 17 · Require coverage before announcing a threshold

The [cycle 6 Lean result](../../chapter17/formal6/README.md) proves a
shift with a monomial residual, precision and no overlap. It assumes
competitor coverage for the threshold. The external checks supply that
coverage at twenty. At 22, freeze the tests in [the new comparison](next22.md)
including both fourth digits. At twelve, the unrestricted question
of why all 78 short pairs fall inside just two seed families remains
independent. A proof using the initial terms of differences outside
those seeds would close a different gap than a larger family census.

## Reproduction

Run at the review commit from the repository root with Python 3.10+
and assertions enabled. The additional checks use the standard library,
Bash, C++17 and GMP. The last three chapter replays also use the
pinned Lean 4.30.0. Set compiler include and library paths for GMP
where needed. The author ran with Python 3.14, Apple Clang and Homebrew
GMP. Allow several minutes for the complete comparison.

```bash
set -eo pipefail
R=research/audits/chapters15-17
D=research/chapter17
T=$(mktemp -d)
python3 -B check.py
python3 -B research/chapter15/baseline/check_reconstruction.py
python3 -B research/chapter15/review/periodic.py
python3 -B research/chapter15/minima/prefix_three.py | diff -u research/chapter15/minima/prefix_three.txt -
python3 -B "$R/contact.py"
awk '$2 < $1 && $1 % 3 != 2 { print $1, $11 }' research/chapter15/review/centers.txt | sort -n | uniq -c
python3 -B "$R/hexagon.py"
bash "$R/flag.sh"
python3 -B "$R/feedback.py"
python3 -B "$D/geometry/check.py" | diff -u "$D/geometry/expected.txt" -
python3 -B "$D/protection/plane.py" | diff -u "$D/protection/plane.txt" -
bash "$R/forward22.sh"
c++ -O3 -std=c++17 "$D/localization/seed.cpp" -lgmpxx -lgmp -o "$T/seed"
for n in 8 10 12 14; do "$T/seed" "$n" > "$T/s$n"; done
python3 -B "$D/last/expansions.py" "$T"
bash "$D/cycle4.sh" "$T"
bash "$D/cycle5.sh" "$T"
bash "$D/cycle6.sh" "$T"
python3 -B "$R/next22.py" "$T" --all
```

Omit `--all` for the eight illustrative pairs only. The Lean replays
check the designated modules and axiom reports. This review did not
rebuild the entire Lean library, rerun every historical census or
independently recertify every prior mathematical argument.
