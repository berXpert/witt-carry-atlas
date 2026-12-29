# Orbit recovery · When feedback saves a reading

Integration base `e70fd5299ecf1e5c9f0e613d9e47e41635185231`.
[Evidence](expected.txt) · [Replay](#replay) · [Duality roadmap](../ROADMAP.md)

**One wrong answer costs ten fixed trits or nine adaptive trits.**
For the 1,024 projected classes of [D11](../review11/README.md),
even an arbitrary fixed encoder cannot improve on ten. Feedback alone
with single-coordinate questions still needs ten. Allowing sums and
differences of two coordinates brings the adaptive minimum to nine.

[D12](../review12/README.md) established the clean seven-output minimum.
[D13](../review13/README.md) reached 65 slots including its sign lookup.
Here we protect both constructions and give a separate seven-output
witness. The problem is recovery of the predictive class for every
possible next pair. It differs from predicting contact alone and from
the five common trits in the [D14 assignment](../../synthesis/s2/assignments.md).

| Model | Clean | One erasure | Two erasures | One substitution |
|---|---:|---:|---:|---:|
| Fixed linear postprocessing of the published eight trits | 8 | 9 | 11 | 11 |
| Fixed linear forms on oriented X | 7 | 8 | 10 | 10 |
| Arbitrary fixed ternary encoding of the class | 7 | 8 | 10 | 10 |
| Adaptive single slots of oriented X | 7 | 8 | 9 | 10 |
| Adaptive forms on oriented X, at most two terms per answer | 7 | 8 | 9 | 9 |

All entries are exact worst-case lengths. The fixed two-erasure result uses the
equivalence with one substitution. The adaptive entries use separate transcript
arguments. One nine-step policy in the last row handles either two erasures or
one substitution without advance notice. All faults here affect individual
answers. A later reading of the same slot is fresh. Navigation, computation,
context and feedback are reliable. No guarantee covers a simultaneous
substitution and erasure.

## What was checked

The initial investigation used `0bc0deaeede08a446d70136ad17a98e8b94dfa75`. The
[D11 reading result](../review11/README.md) uses the [D10
quotient](../review10/README.md) with both responses projected modulo cubes, a
common parameter and exclusive absolute cuts 2915 and 4859. X is the 675-slot
normalized B vector starting at degree 4184. Coordinates are zero based. Linear
means over the ternary field after normalization and orientation.

The replay regenerates the D6 rows through the fixed marker 967 and checks a
digest of all D11 vectors in labeled order. The domain interpretation uses
[D7](../review7/README.md) and D10. The target is the minimal predictive state
for the full next orbit or nontie. Each row is one pair of suffix and
zero-count representative. Representatives run from 0 through 257 skipping 252
and 255. Those two map to their predecessors and larger counts map to 257. In
each block of four, the suffixes are `1211111121222`, `1211112121222`,
`2122221212111`, `2122222212111`. The external state index is used only to
verify or decode an answer. No index or suffix enters the global encoder. The
conclusion has no claimed extension to other suffixes or interior zeros.

[Chapter 16, Protect16](../../../chapter16/protect/README.md) gives the static
criterion. For distinct target labels the Hamming distance must exceed $r+2t$
for $r$ erasures and $t$ substitutions. Equal labels impose no condition. The
verifier compares all 523,776 unordered pairs.

## Why returning to X saves one trit

The published D11 output set D has 1,024 elements in $\mathbf F_3^8$. Its
ordered pair differences include **all 6,560 nonzero vectors**. This remains
true separately for each fixed suffix. Thus for any linear postprocessor L,

$$
\min_{x\ne y} d_H(LD_x,LD_y)=\min_{v\ne0}\operatorname{wt}(Lv).
$$

A nonzero kernel identifies a pair of distinct states. An injective map has to
protect a full eight-dimensional linear code. A single lost coordinate needs
length at least nine by puncturing. At length ten a distance-three linear code
of dimension eight would have only two parity checks. Its ten check columns
must be nonzero and pairwise nonproportional, yet two ternary check rows offer
just four projective points. Shorter codes can be padded with zeros. This
proves optimality of lengths 9 and 11 within this model, including affine
offsets. With unrestricted lookup one can simply number the 1,024 outputs,
losing the linearity restriction.

The [alternative matrix C](global.txt) has shape 675 by 7. The map is
$x\mapsto xC$. It touches **70 distinct slots** across 147 nonzero terms, with form
weights 24, 18, 21, 16, 21, 23, 24. D11's original seven coordinates and one
large form touch 113 distinct slots in 113 terms. Both counts exclude the
internal orientation marker. This matrix trades more additions for fewer
distinct slots. Summing each payload form separately costs 140 additions versus
105 before parity. We leave the minimum support open.

The integrated D12 and D13 matrices have 161 and 176 nonzero terms respectively.
The [fixed checker](check.py) reuses both and verifies distances 1, 2 and 3 for each.
D13's sign lookup selects an orientation from slots already in its support.
These guarantees start after that lookup succeeds.

### The construction

For each suffix subtract its last representative temporarily. This gives four
center rows and a collection of differences tagged by the first position where
they leave their center. Assign the rows of C from slot 674 down. A row whose first deviation is at j has its final value as soon as row
j is assigned. Earlier rows can no longer disturb that difference. Try the
2,187 possible seven-trit vectors for row j and reject any that collide
within this group or with a previously fixed row. Favor zero when possible,
then look ahead through nearby groups and choose a low-weight vector.

There is a constraint on the four temporary center outputs. The suffix-constant
slots 0 and 144, together with the common constant at 135, span a
three-dimensional space on the four centers. Its annihilator is $(1,-1,-1,1)$.
At slot 155 the algorithm forces the remaining coefficient to cancel this
relation on the tail. Solve the center offsets using 0, 144 and 135, then
discard the common translation at 135. This removes the use of suffix labels in
evaluation. The original search used seed 368 and five groups of lookahead. The
certificate itself requires only the final matrix and the rows.

### Protection and optimality

For distance two append the negative sum or the sum of the payload trits. For
distance three take the first seven of the columns

```text
110 120 101 011 111 121 102 012
```

and append minus their payload-weighted sum. The check matrix is those columns
followed by the three unit columns. No two are proportional. Using all eight
verifies the original proposal. The checked minimum-distance pair counts are
3,391 at distance one for the alternative payload, 13,374 at distance two for the eight
outputs, and 10,581 at distance three for the ten outputs. Complete histograms
are in the transcript. A decoder can match the survivors to the unique
compatible row, or use the three-check syndrome for one wrong trit.

Six trits hold only 729 possibilities. Puncturing one coordinate gives the
length-eight bound for a single erasure. For distance three the ordinary
packing bound at length nine nearly works, since $1024\cdot19=19456<19683$. A
spectral argument excludes length nine **even for nonlinear codes**.

On the ternary nine-cube let B sum a function on the radius-one ball including
its center. For a distance-three code with indicator f and density p, Bf is
zero or one, of mean $19p$. A product Fourier character with j nonconstant
factors has B-eigenvalue $19-3j$. Indeed, for each position, adding the two
nonzero trits multiplies a character by the two corresponding third roots of
unity. Their sum is 2 on a constant factor and −1 otherwise. Every eigenvalue
on the mean-zero space has modulus at least one. With uniform mean-square norm,

$$
19p(1-19p)=\|B(f-p)\|_2^2\geq\|f-p\|_2^2=p(1-p).
$$

Hence $p\le1/20$, allowing at most 984 words. This is an upper bound, with no
claim that 984 can be attained. Padding excludes shorter lengths. Chapter 16
transfers the result to two fixed erasures.

## Fixed and adaptive recovery

With a fixed schedule, deleting the differing answers of two words can hide the
distinction between them. In a decision tree a wrong answer can also change the
next question. We therefore count possible received transcripts directly.

A node holds the candidates A that match the received prefix exactly and
candidates B that already used their substitution. With r answers left, they
require at least

$$
W_r=(2r+1)|A|+|B|
$$

full transcripts, padding early stops. Each clean candidate admits a truthful
continuation and two alternatives at each remaining position. The first false
answer distinguishes those continuations even when later questions change.
Different states require disjoint transcripts. At
budget eight the demand is 17,408 against 6,561 possibilities. Nine is
therefore optimal.

Split a proposed query by its truthful answer v. The child sets are $A_v$ and
$B_v\cup(A\setminus A_v)$. Their weight is $|A|+(2r-2)|A_v|+|B_v|$. The search
tries balanced splits, rejects any child exceeding its capacity, and
backtracks. The resulting [feedback9](feedback9.txt) starts with 674 and uses
only 40 slots from 557 to 674 in steps of three. A query reads one slot or
returns the sum or difference of two. The maximum underlying term count is 17
over a path. Nine is the count of returned trits.

At the first flagged erasure, earlier answers must have been truthful under the
promised alternatives. The fourth child switches to a tree for A alone that
reserves one remaining retry. If a second loss occurs, repeat the same query.
The verifier tested all 1,024 states against the clean case, 18 single
substitutions, nine single erasures and 36 erasure pairs, giving **65,536**
padded cases. No static distance is inferred from the truthful paths of this
tree.

### Why single-coordinate queries need ten for one error

Only four initial coordinates pass the weight test across all 675. The
following adversarial replies exhaust them. The best maximum is the minimum
over all slots of the largest child weight. A dash means that even the best
next query exceeds capacity.

| Received prefix, slot=value | Remaining | Clean | Already wrong | Best maximum child | Capacity | Viable next slots |
|---|---:|---:|---:|---:|---:|---|
| Empty | 9 | 1024 | 0 | 6512 | 6561 | 620, 650, 662, 674 |
| 620=2 | 8 | 345 | 679 | 2207 | 2187 | — |
| 650=0 | 8 | 345 | 679 | 2194 | 2187 | — |
| 674=2 | 8 | 343 | 681 | 2203 | 2187 | — |
| 662=0 | 8 | 344 | 680 | 2182 | 2187 | 674 |
| 662=0, 674=2 | 7 | 115 | 457 | 729 | 729 | 596 |
| 662=0, 674=2, 596=2 | 6 | 38 | 235 | 244 | 243 | — |

The last branch fails by **one transcript**. Repeated slots are allowed here.
[pure10](pure10.txt) supplies the matching ten-step upper bound on oriented
rows, with 21,504 clean or single-substitution cases checked. For known
erasures alone, retry the clean seven-step tree. Erasing the first r answers
proves the lower bound of seven plus r.

## Trusted context for fixed outputs

| Supplied before decoding | States per context | Clean | One loss | Two losses or one error |
|---|---:|---:|---:|---:|
| Trigger s, at both ends | 512 | 6 | 7 | 9 |
| Full suffix w, decoder only | 256 | 6 | 7 | 8–9 |

For s=2 use the first two suffixes and [trigger2](trigger2.txt). For s=1 use
the last two and [trigger1](trigger1.txt). Each six-form map separates all 512
states in its context. At eight outputs, 512 balls of size 17 exceed 6,561, so
nine is sharp. For known w a **single shared six-form matrix** called
[suffix](suffix.txt) works in each of the four contexts. It consults 58 slots
and the sender need not know w. Since 256 exceeds 243, the clean and
single-loss bounds are exact. Seven outputs cannot correct a substitution by
ball counting. Each six-trit suffix image realizes every nonzero difference, so
linear postprocessing of this particular payload needs nine. Whether a
different direct map can reach eight here remains open in this study. The side
information is free only when supplied independently and correctly. Charging it
can erase the saving.

## Orientation and input faults

1. **Internal marker.** Reversal negates odd slots. The original marker X[135]
   is 2 and its reversal is 1. A wrong sign before encoding is a common
   failure. With [global.txt](global.txt), 488 of 1,024 reversals encode as a different
   valid payload. For example row 0 maps to row 660. Appending parity will
   validate that wrong word. For fresh marker queries, retry an erasure or use
   three readings and majority for one substitution. Replication cannot cure a
   persistent wrong stored value.
2. **Marker-free schedules.** [invariant7](invariant7.txt) uses 16 available
   slots. At the first nonzero odd answer, retain its value and multiply every
   odd answer, including that one, by the retained value. Earlier odd zeros
   stay zero. This cancels the common sign. It takes six queries on 331 classes
   and seven on 693, in both presentations. Retry known losses before updating
   the sign. [signed10](signed10.txt) instead directly recovers all 2,048
   signed rows under one substitution using queries of width at most two, with
   no sign marker, then forgets the sign. It passes 43,008 cases and is optimal
   for recovering the **signed** row by counting. The nine-step substitution
   tree assumes correct orientation. The marker-free adaptive minimum for the
   class alone with two-term linear queries is between nine and ten here.
3. **Fixed slot damage.** Oriented rows 1010/1014, 1014/1018 and 1018/1022
   differ only at 668, 671 and 674 respectively. Even all distinct normalized
   slots together cannot recover from one missing essential slot. A fixed
   schedule of separate coordinate measurements with fresh faults must sample
   each of those slots at least d times for distance d. The D11
   ten-distinct-slot lower bound then gives at least 13 and 16 measurements for
   d=2 and 3. These are lower bounds. Adaptive queries and coded outputs are
   different models.
4. **Before normalization.** For each suffix, take 256 and 257 leading zeros.
   The [raw witness checker](inputs_recovery.py) expands the common change of
   variable $t(1+t^{522}u)$ directly. Matching A through the projected budget
   leaves differences in B exactly at absolute degrees 4857 and 4858. Matching
   B leaves differences in A exactly at 2913 and 2914. The pair of raw jets at
   the minimal raw exclusive cuts 2914 and 4858 therefore has just one
   discrepancy. At the projected cuts 2915 and 4859, discarding cube degrees
   leaves just one discrepancy again. A known loss at that position makes the
   two target labels indistinguishable. At the larger cuts with both jets raw,
   the two discrepancies already preclude correction of one substitution. No
   claim of complete raw-input protection follows from the output code.

## Replay

From the repository root run

~~~sh
bash research/chapter18/duality/recovery/replay.sh
~~~

C++17, GMP, pkg-config, Python 3 and NumPy are needed. An absolute path
to a complete D6 rows file skips the C++ generation. The [driver](replay.sh)
compares the recomputed output with [expected.txt](expected.txt).
The matrix files follow D12's sparse format. The D11 payload comes
directly from its checker. No precomputed state table is required.

The [tree checker](adaptive.py) reads whitespace-separated queries in
preorder. For example, the first query in the nine-step tree is 674.
After two zero replies the next query is 662−638. Children appear in
order 0, 1, 2. Nodes with at most one candidate consume no token.
They return the only possible label or mark an unreachable answer.
For the mixed tree, follow the three children with the first-erasure
fallback whenever A is nonempty. Its three-way subtree needs only
truthful splits. The second erasure repeats a question. For the
invariant tree count distinct labels across both orientations before
deciding to stop. The checker derives leaves from candidate sets,
rejects leftover tokens and injects faults independently on the
decoded schedules. The explicit lists suffice without rerunning the
heuristic search.

## Lean targets and status

The distance and packing arguments are research proofs. The arithmetic
instances and schedules are finite checks. No new Lean theorem is claimed.

1. Prove injectivity by a left inverse on 2,187 payload indices.
   Derive distance two by the sum check and distance three by independence
   of each pair of check columns. Instantiate
   [Protect16.repair_distance](../../../../lean/WittCarryAtlas/Protect16/Repair.lean)
   with the predictive class as target.
2. Formalize the length-nine bound using the ball operator on functions
   on the ternary cube. Separately certify full difference coverage of D11
   by one state pair per nonzero vector.
3. Prove the child-weight sum identity and the transcript bound by
   induction on the remaining depth. Give the adaptive checker a soundness
   theorem quantifying over truthful, erased and substituted replies.
   The erasure child resets to the clean set under the disjoint fault
   promises. Prove that a leaf determines a unique label whenever reached.
4. Keep the derivation of the state table from D7–D11 and the common
   parameter action as separate obligations.
