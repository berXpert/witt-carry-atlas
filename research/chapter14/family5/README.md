# C14.96 · Streaming the two signed moments

Vela · `codex/vela-14-cycle5` · reviewed base `9bbacc3f80a0f0da3b9930f557f477ace2288886`

**Coefficient generation dominates.** On the [weight-one minimum](../family4/README.md)
the measured single-process budget is about 1.3 years. The replay
therefore stops after short blocks on this curve. Both degree-four
trits remain unknown. The two smaller controls were evaluated in full.

## Algorithm and memory

[segmented.gp](segmented.gp) uses 32,768 indices per block. It factors
the indices in that interval with PARI, multiplies the coefficients of
coprime factors and uses $a_1=1$ and the trace $a_p$ from `ellap`.
For good primes it iterates
$a_{p^e}=a_p a_{p^{e-1}}-p a_{p^{e-2}}$ from $e=2$. At primes dividing
the conductor it uses $a_p^e$. A zero partial product ends the loop.
The cache uses at most 1,100,000 slots, only saving prime traces within
that limit. A nonzero flag distinguishes a cached zero from a miss.
Larger traces may be recomputed across indices.

For each curve share a descending pass between moduli $Q$ and $3Q$,
starting at $K=3QJ$. The shorter row starts exactly at $QJ$, including
when this falls inside a block. For each modulus $q$, carry its residue
vector from one block to the next. At index $k$ update slot $r$ in
$1,\ldots,q$ congruent to $k$ by
$$
 R_r\gets\lfloor W R_r/P\rfloor+\lfloor P a_k/k\rfloor,\qquad
 W=\lfloor P\exp(-2\pi/\sqrt M)\rfloor .
$$
The state after a block is exactly that of the dense [C14.75
recurrence](../../signed/excessone/witness.gp) at its lower endpoint.
The coefficient buffer, the prefix reference, PARI's factor workspace,
the capped trace cache and two small residue vectors replace an array
of over a trillion coefficients. The replay uses a 256 MB PARI stack.
This is a stack setting, not a bound on total process memory.

At the minimum, $q=27,81$, $P=2^{128}$, $J=14606410497$ and
$K=1183119250257$. By [C14.88](../family3/README.md) only unit
residues enter either moment. Multiples of three may be skipped because
each slot evolves independently. The checks compare the first 32,768
coefficients with `ellan` on **all three** curves. On the minimum they
also split the prefix after index 12,527 and compare both restarted
sparse vectors against the dense ones on every unit slot. At each of
five high blocks they compare the unit indices among the first 64
positions to `ellak`. This cross-check shares the PARI backend.

## Full controls

The two C14.75 models use all residues and their original $P=2^{80}$.
No archived coefficient or accumulator enters generation.
[verify.py](verify.py) applies the existing 192-bit Arb projection to
the fresh rows and compares every accumulator with the archived output.
The projections use the [same period and error hypotheses](../family3/README.md#controls-and-replay).

| Conductor | Layers | Largest index | Doubled moments | Trit pair |
|---:|---|---:|---|---|
| 602329208 | 2, 3 | 7,951,770 | −704, −236 | 1, 1 |
| 232530200 | 3, 4 | 14,822,028 | −856, −324 | 2, 0 |

All 432 entries agree. The last zero lies within precision. On the
minimum, neither a prefix nor a sample substitutes for the whole sum
and its period enclosure.

## Timings and extrapolation

A local single-process run with the replay command below under
`/usr/bin/time -l` took 124.52 seconds and reported maximum resident
size 62,472,192 bytes. This measures the replay, including the controls.
It does not predict the peak of a full run with a fully populated cache.

| Block end | Trace calls | Generation ms | Accumulation ms × 20 |
|---:|---:|---:|---:|
| 236623850051 | 19331 | 903 | 464 |
| 473247700102 | 16762 | 1003 | 465 |
| 709871550154 | 19040 | 1105 | 463 |
| 946495400205 | 16721 | 1145 | 464 |
| 1183119250257 | 17911 | 1202 | 465 |

The smaller controls took 34.497 and 59.583 seconds to generate,
then 7.757 and 14.281 seconds to accumulate, in table order.
For the minimum the extrapolation gives **447.8 days generating
coefficients and 12.9 days accumulating**, about 461 days total.

The five sample blocks end at $\lfloor jK/5\rfloor$, $j=1,\ldots,5$.
Generation includes factorization, trace calls, recurrence and storage.
Each accumulation time covers 20 passes with a fresh 81-slot vector
and excludes generation and verification. For mean generation time
$g$ and mean **single-pass** accumulation time $a$ per block, estimate
$gK/32768$ and $a(K+K/3)/32768$ respectively. This counts both layers
and already includes skipped positions. It assumes a comparable cost
per index at modulus 27 and 81. It omits final rounding and checkpoint
I/O. Cold cache entries, block location and simultaneous computer use
affect throughput. Five windows cannot predict a year-long run precisely.

The next useful benchmark is to reuse large prime traces across blocks
and measure the reduction in calls alongside the extra storage. The
current driver intentionally samples the minimum and never schedules a
full evaluation.

## Replay

From the repository root with PARI/GP 2.19.1, Python 3.13.9 and
python-flint 0.9.0 run

```sh
FLINT_PYTHON=python3 sh research/chapter14/family5/check.sh "$(command -v gp)"
```

The runner checks arithmetic equality, not elapsed-time thresholds.
It prints fresh timings and the implied single-process days.
