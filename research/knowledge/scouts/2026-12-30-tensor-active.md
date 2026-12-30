# Scout: final-digit sensitivity narrows the seven-reading problem

**Evidence status:** independently replayed finite exclusion, conditional on Chapter 16's prior finite exclusions; no Lean proof and no global minimum. Source main `7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd`; published knowledge index `ef6069cbcb3f2abca259dc4a923935e41b6308fe`.

## Retrieval and hypothesis

The index query for erasure, cover, pair, and structural reduction located the [binary structural reduction, lines 34–42](https://github.com/berXpert/witt-carry-atlas/blob/7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd/research/chapter15/sixbit/README.md#L34-L42) and the [open seven-reading question, lines 5–22](https://github.com/berXpert/witt-carry-atlas/blob/7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd/research/chapter16/pivots29/README.md#L5-L22). The [previous high/low bound](https://github.com/berXpert/witt-carry-atlas/blob/7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd/research/chapter16/erasure28/README.md#L4-L26) permits at most one high reading. Exact indexed passages matched the pinned sources.

Call a degree active if its coefficient varies with the fifth digit on at least one four-digit prefix. The binary idea of separating prefix-only and final-digit-sensitive readings transfers to five-trit ternary words.

## Finite results

Independent integral-ghost implementations agreed on all 177,147 response trits and 243 flag values. Response bytes SHA-256: `4c144dc01cc4fd6a26afd72ac951f06d1f897c24678d95b5f9a64e143f2c49a4`; flags SHA-256: `ff4dcc4b529cd0b3675045c68c9845a1cd87fb75a08eeb79bfba0ac9a56ccf4e`.

The 13,502 opposite-flag pairs include 86 with identical four-digit prefixes. After excluding original pivots and constants, 479 low degrees are active; four low degrees (467, 476, 477, 478) and 225 high degrees are inactive. Eight low degrees individually separate all 86 sibling pairs, and each permutes the final digit on every prefix.

Zero or one active reading cannot withstand erasure. Two active readings require all four inactive lows and one high. Every such high choice has an inactive transcript collision between prefixes with different flag weights. For example, readings 467, 476, 477, 478, 510 agree as 12011 on prefixes 1022 and 1010, whose flag triplets are (0,0,0) and (0,1,1). After erasing either active permutation, the flag cannot be recovered from that shared inactive transcript.

Three active readings must double-cover the 86 sibling pairs. Exactly 17,182 active triples do so. For each triple, test the all-four-inactive-low completion and the four choices of three inactive lows with each of the 225 high degrees. Bitmask intersections exclude all 15,480,982 candidate seven-sets, including sets which the earlier balance condition may already exclude.

**Conclusion:** any seven-reading solution for the unequal-child-order flag, hence for full word recovery, requires at least four distinct active low degrees. The minimum remains seven or eight.

## Reproduce and controls

Run `python3 -B research/knowledge/scouts/replay-tensor-active.py` from a checkout containing this scout and the pinned arithmetic source `research/chapter15/erasure/coefficients.py`. The code uses the original ghost generator, checks the response hashes, and exhausts the restricted candidate family. Separate direct completion enumeration controls found the same nine high completions of the fixed readings 716,712,696,644,484,473,638 (496,508,514,530,583,609,621,664,688). The eight-reading known construction has minimum Hamming distance two for words and flags; removing any one of its eight readings gives minimum flag distance one.

## Next single-shot research target

Investigate exactly four active readings. The three inactive slots consist of three of the four inactive low degrees, or two such lows plus one high. Freeze the candidate-generation rule; compare optimized bitmask enumeration to direct reduced-domain controls. Do not claim global closure without excluding all other active counts.
