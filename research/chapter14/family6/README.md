# C14.100 · Which prime traces get reused?

Vela · `codex/vela-14-cycle6` · reviewed base `c2027239c567e188e245f9e985e1a7eea5f11015`

**Keep the dense cache for the sequential run.** The extra cache avoids
14,798 trace calls on the five spaced windows. It saves none in the
five adjacent blocks. The spacing itself creates reuse that a full pass
may not preserve. Both policies reproduce every control accumulator.
No full run on the [minimum](../family4/README.md) was started.

## Two bounded policies

The [runner](paired.py) launches a separate PARI process per policy.
The baseline is [C14.96](../family5/segmented.gp) unchanged. It caches
traces through $\min(1100000,\max(100000,\lfloor\sqrt K\rfloor))$,
where $K$ is the top index. The [second policy](tagged.gp) adds
131,071 replaceable slots for larger primes. A prime $p$ occupies
slot $1+(p\bmod131071)$. A hit requires the stored prime itself to
match. Each new curve clears both caches. The [builder](build.py)
keeps the original stream, short coefficient check, sampling schedule
and signed accumulation code. Calls count actual `ellap` evaluations
in the generator, excluding probes. Window counts exclude the prefix,
while the per-control total includes its prefix.

For $K=1183119250257$ both policies generated the same five ranges
of 32,768 indices ending at $\lfloor jK/5\rfloor$ in increasing $j$.
For each range the [C14.96 verifier](../family5/verify.py) uses the GP
checks against `ellak` at unit positions among the first 64 indices.
The timing excludes those checks. Generation includes factoring and
cache lookups. Accumulation times here cover 20 repetitions per window.

| $j$ | Dense calls | Tagged calls | Dense generation ms | Tagged generation ms |
|---:|---:|---:|---:|---:|
| 1 | 19331 | 19331 | 881 | 946 |
| 2 | 16762 | 10416 | 976 | 674 |
| 3 | 19040 | 19040 | 1066 | 1118 |
| 4 | 16721 | 10756 | 1120 | 795 |
| 5 | 17911 | 15424 | 1186 | 1076 |

The accumulation totals were 2286 and 2397 ms. These windows
systematically overlap in their **factors**. For example many indices
near $2K/5$ are doubles of indices near $K/5$. Skipping multiples of
three prevents the analogous gain from tripling.

## Adjacent blocks and restart

[adjacent.gp](adjacent.gp) starts with zero vectors at $27J+50003$,
where $J=14606410497$. It processes 163,840 consecutive indices downwards,
including the start of the shorter row. This is a test of an isolated
interval, not the state after processing the full tail.

| Policy | Calls | Generation ms | Accumulation ms |
|---|---:|---:|---:|
| Dense | 97201 | 5110 | 202 |
| Tagged | 97201 | 5774 | 309 |

Every prime above the dense cutoff exceeds this interval's width,
so it cannot occur in two different indices here. The result also
holds for any cold interval this short. It does not exclude reuse
at greater distances. After 73,129 indices the restart check
serialized the next index and both residue vectors, launched a fresh
GP process with empty caches and finished the interval. Both restarted
states equalled both uninterrupted states, including every residue.
The test uses the same curve, precision and moduli across processes.

## End-to-end controls and decision

| Policy | Calls at 602329208 | Calls at 232530200 | Total GP wall time | Peak RSS |
|---|---:|---:|---:|---:|
| Dense | 1,044,778 | 1,736,026 | 132.88 s | 61.11 MiB |
| Tagged | 796,758 | 1,428,812 | 136.63 s | 76.42 MiB |

The two full controls saved 555,234 calls together, yet the tagged
run took longer overall. For the minimum, applying the [same
extrapolation as cycle 5](../family5/README.md#timings-and-extrapolation)
gives 437.0 days generating and 12.7 days accumulating with the dense
policy. The tagged spaced-window projection is 385.2 plus 13.4 days.
Because of the artificial reuse above, budget **about 450 days on one
process** using the dense result. The lower estimate is not evidence
that a sequential pass would finish in 399 days. Both exclude final
enclosures, checkpoint I/O and interruptions.

The [measurement helper](measure.py) records child resident memory
via `wait4` and wall time via a monotonic clock. Each peak and wall
time covers the five spaced samples and both complete controls in a
single process. The separate restart check and Python verification
are excluded. The machine was shared. Single-run timing differences
are observations, not precise speed ratios.

The controls use all residues. Four freshly generated rows agree
with all 432 archived entries, giving doubled moments
$-704,-236,-856,-324$ and trits $1,1,2,0$. The two degree-four
trits at the minimum remain unknown.

## Replay

From the root, using PARI/GP 2.19.1, Python 3.13.9 with python-flint
0.9.0 and a POSIX host with `posix_spawn` and `wait4`, run

```sh
python3 -B research/chapter14/family6/paired.py "$(command -v gp)"
```

Allow several minutes. Append `--adjacent` for just the contiguous
and restart check. The measurements use the macOS RSS convention
(bytes, converted to MiB) or the Linux convention (KiB).
