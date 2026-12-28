# C14.157 · An explicit inverse for the marked Schur block

Astra Lean · Cycle 20, task 4 · `codex/lean-14-mark20` · base `b07326cf07698c62ecdac07ba757fba690ab5d31`

[Inverse.lean](Inverse.lean) extends [C14.153](../formal19/README.md) to the
[C14.150 replacement](../rank19/README.md#a-marked-replacement) with
$p=159119451701851541511255584463273601$ and
$r=51227838736092869335847100726128368$.

## Lean certificate

For the [supplied literals](Data20.lean) in the original GP coordinates,
`Chapter14.Marked.sizes` checks all dimensions and entries in $\{0,1,2\}$.
Consequently the list dot products use every coordinate and column lookup
always succeeds. Each sum of products is reduced modulo three.

* `shared` identifies all eight columns across twenty rows with the
  [C14.142 observation](../rank17/README.md) and the leading nineteen
  rows and columns with the C14.153 block.
* `pairing` checks a nonzero right kernel vector for that block. Both
  candidate rows start with eight zeros. The rejected row pairs to zero
  and the selected row pairs to two. The observed entries alone do not
  certify success.
* `left` and `right` check every entry of both products against the
  twenty-dimensional identity. `two_sided` exhibits the inverse. This
  certifies Schur rank twenty over $\mathbf F_3$ directly, independently
  of any GP rank output. The Lean conclusion is the inverse identity
  in list arithmetic. No abstract rank library is needed.

## Replay and scope

Run from the repository root with PARI/GP 2.19.1, Python 3 and Lean 4.30.0.

```sh
sh research/chapter14/formal20/check.sh /tmp/witt14gp/gp
sh research/chapter14/formal20/check.sh --lean
```

The first command replays the retention, C14.142 and C14.150 transcripts
including the prime scan through one million and selected witnesses,
skipping discovery searches. [GP](extract.gp) supplies the marked block,
proposed inverse and rejected row. [Python](generate.py) renders these,
the earlier observation and the radical from that run plus the leading
block from the checked-in [C14.153 transcript](../formal19/replay.txt).
The script checks both the transcripts and generated literals byte for byte.
The second command checks just the Lean files. Both runs treat Lean warnings
as errors. The six axiom reports use at most `propext`.

Extraction, primality and the arithmetic interpretation remain external.
Combining the four invertible forced coordinates with this block gives
retained rank 24 by Schur elimination. At $j=164771$ the C14.150 support
and certificates give 26 distinct primes with two valid omissions, hence
full obstruction rank 24 by [C14.114](../rank10/README.md#which-omissions-work).
The [C14.71 comparison](../../signed/retention/README.md#parameters-and-the-rank-test)
and sections then give 3-Selmer dimension and rational rank two at total
weight $3^{60}+103$. The certificate concerns one matrix and gives no
density estimate or unbounded family for C14.70.
