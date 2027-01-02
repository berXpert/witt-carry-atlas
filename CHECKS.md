# Reproducing the calculations

[Chapter 21 checks](research/chapter21/CHECKS.md) start with `python3 -B research/chapter21/check.py` and `python3 -B research/chapter21/check_evidence.py`. These use the standard library and tracked records.

[Family 389 replays](research/knowledge/family-389/README.md#atlas-integration-review) cover Chapters 15, 16 and 18. Run `sh research/knowledge/family-389/replay.sh` for the saved outputs and line witnesses. Regenerating the D13 rows is a separate check.

[Chapter 20 checks](research/chapter20/CHECKS.md) start with `bash research/chapter20/run.sh quick`. The [Lean audit](research/chapter20/lean/README.md) is separate.

With Python 3.10 or later, leave assertions enabled and run from the repository root.

```sh
python3 check.py
```

This checks the counts of 903 pairs and 328 ratios, runs ten small examples using the integer ghost equations, checks the exceptional paths against the saved pair graph and verifies the arithmetic of the rational construction's finite certificate. These checks do not rebuild the graph or verify every proof.

## Chapter 18 external knowledge KJ1

```sh
bash research/chapter18/knowledge-jet/replay.sh
```

Requires Python 3.9+, C++17, pkg-config and GMP. Rechecks five
integer-ghost words and 270 finite common substitutions. See the
[measurement and limits](research/chapter18/knowledge-jet/README.md).
This does not build Lean.

## Chapter 19

### Chapter 19 RR39

```sh
bash research/chapter19/rr39/replay.sh
```

Uses Python 3.9+, C++17, pkg-config, GMP and pinned Lean. Replays the
raw identities, frozen prediction, compressed census, independent
ranks through four, paired elimination through saturation and Lean.

### Chapter 19 RR38

```sh
bash research/chapter19/rr38/replay.sh
```

Uses Python 3.9+, C++17, pkg-config, GMP and pinned Lean. Regenerates
cuts and RR33 presentations. Checks five representatives, two
obstructions, Lean and the forecast comparison. To repeat the
underlying forecasts and audits for the chapter assessment, run

```sh
for cycle in 21 22 23 24 25; do
  bash "research/chapter19/rr$cycle/replay.sh" || break
done
```

### Chapter 19 RR37

```sh
bash research/chapter19/rr37/replay.sh
```

Uses Python 3.9+, C++17, pkg-config, GMP and pinned Lean. Regenerates
cuts and RR33 presentations, checks rank separation, site maps,
slope transport and every module certificate, then compiles RR37.

### Chapter 19 RR36

```sh
bash research/chapter19/rr36/replay.sh
```

Uses Python 3.9+, C++17, pkg-config, GMP and pinned Lean. Rebuilds
cuts, audits compressed grid bases, checks both lifts, replays RR35
presentation and rank tests, and compiles the grid transport theorem.

### Chapter 19 RR35

```sh
bash research/chapter19/rr35/replay.sh
```

Uses Python 3.9+, C++17, pkg-config, GMP and pinned Lean. Rebuilds
the cuts and tests normalization, projective ranks, transport of
the committed RR33 presentations and the Lean criterion. Run RR33
separately to regenerate the presentations.

### Chapter 19 RR34

```sh
bash research/chapter19/rr34/replay.sh
```

Uses Python 3.9+, C++17, pkg-config, GMP and pinned Lean. Rebuilds
the RR28 cuts, verifies carry charts, quadratic identities and the
symmetric dual, compares to the committed RR33 counts and compiles
the two conditional criteria. Run RR33 separately to rebuild its tables.

### Chapter 19 RR33

```sh
bash research/chapter19/rr33/replay.sh
```

Uses Python 3.9+, C++17, pkg-config, GMP and the pinned Lean toolchain.
Rebuilds the cuts, checks RR31–32, compares the presentations and
rank tests for every minimum, and compiles the quotient theorem.

### Chapter 19 RR32

Run `bash research/chapter19/rr32/replay.sh` from the root with Python
3.10+, C++17, pkg-config, GMP and the pinned Lean toolchain. It rebuilds
the census and support tests, compares two degreewise cokernel
calculations on 2,484 minima, checks basis representatives and degree
increases, and compiles the Lean exactness proof.

### Chapter 19 RR31

Run `bash research/chapter19/rr31/replay.sh` from the root with Python
3.10+, C++17, pkg-config, GMP and the pinned Lean toolchain. This
rebuilds the RR28 census, RR29 profiles and RR30 generators, checks
the parent and child kernels and interpolation on all 2,484 supports,
and compiles the Lean gluing proof.

### Chapter 19 RR30

Run `bash research/chapter19/rr30/replay.sh` from the root with Python
3.10+, C++17, pkg-config, GMP and the pinned Lean toolchain. This
rebuilds the census and support classification, tests both parent
algebras, checks all 7,452 projected slice occurrences and compiles
the Lean minimality proof.

### Chapter 19 RR29

Run `bash research/chapter19/rr29/replay.sh` from the root with Python
3.10+, C++17, pkg-config, GMP and the pinned Lean toolchain. This
rebuilds the RR28 census and lower bounds, enumerates the opposite,
equal and mixed layouts, checks all 2,484 supports and their projected
kernels, and compiles the Lean slicing result.

### Chapter 19 RR28

Run `bash research/chapter19/rr28/replay.sh` from the root with Python
3.10+, C++17, pkg-config, GMP and the pinned Lean toolchain. This
regenerates cuts 33, 36, 42 and 45, tests the zero-shift control,
checks both lower bounds and all five witnesses, compares slice
profiles and tripling, and compiles the Lean restriction proof.

### Chapter 19 RR27

Run `bash research/chapter19/rr27/replay.sh` from the root with Python
3.10+, C++17, pkg-config, GMP and the pinned Lean toolchain. This
regenerates both cuts, checks RR26 bounds and classification, matches
the raw 576-site witness, compares full and lifted ranks, verifies the
26,244 minimum sets and compiles the Lean slicing proof.

### Chapter 19 RR26

Run `bash research/chapter19/rr26/replay.sh` from the root with Python
3.10+, C++17, pkg-config, GMP and the pinned Lean toolchain. This
recreates the 720 keys, checks the 192-site witness, lower bounds
and 3,888 minima, and compiles the restriction argument.

### Chapter 19 RR25

Run `bash research/chapter19/rr25/replay.sh` from the root with Python
3.10+, C++17, pkg-config, GMP and pinned Lean. Replay the [forecast](research/chapter19/rr25/forecast.txt),
compressed census, ranks through four, control kernels, residual
dimensions through stabilization, 384-parent test and [Lean proof](research/chapter19/rr25/formal/README.md).

### Chapter 19 RR24

Run `bash research/chapter19/rr24/replay.sh` from the root with Python
3.10+, C++17, pkg-config, GMP and pinned Lean. Reproduce the [forecasts](research/chapter19/rr24/forecast.txt),
compressed census, Newton ranks through four, residual checks through
stabilization, zero-shift comparison and [Lean proof](research/chapter19/rr24/formal/README.md).

### Chapter 19 RR23

Run `bash research/chapter19/rr23/replay.sh` from the root with Python
3.10+, C++17, pkg-config, GMP and pinned Lean. Reproduce the raw
checks and [forecasts](research/chapter19/rr23/forecast.txt), regenerate
both images, check Newton ranks through four, verify the residual
bases through stabilization and run the [Lean proof](research/chapter19/rr23/formal/README.md).

### Chapter 19 RR22

Run `bash research/chapter19/rr22/replay.sh` from the root with Python
3.10+, C++17, pkg-config, GMP and pinned Lean. Check the raw carries,
[forecast](research/chapter19/rr22/forecast.txt), full substitution census,
Newton ranks through six, direct sum through saturation and
[Lean quotient equivalence](research/chapter19/rr22/formal/README.md).

### Chapter 19 RR21

Run `bash research/chapter19/rr21/replay.sh` from the root with Python
3.10+, C++17, pkg-config, GMP and pinned Lean. Check raw ghost hypotheses,
reproduce the [frozen predictions](research/chapter19/rr21/forecast.txt),
test the cubic identity, audit projected dimensions and bases, and
verify [Lean exactness](research/chapter19/rr21/formal/README.md).

### Chapter 19 RR20

Run `bash research/chapter19/rr20/replay.sh` from the root with Python
3.10+ and the pinned Lean toolchain. Rebuild the [table](research/chapter19/rr20/incidence.tsv),
compare every row to the analytic law and independent witness audit,
then check the [Lean identities](research/chapter19/rr20/formal/README.md).

### Chapter 19 RR19

Run `bash research/chapter19/rr19/replay.sh` with Python 3.10+ and the
pinned Lean toolchain. It checks the cell equations, all 122,472 RR18
keys and the placement count, then audits a 37-site witness for each
of 118,098 grid line sets. See the [generator](research/chapter19/rr19/README.md#generate-and-verify)
for individual completions.

### Chapter 19 RR18

Run `bash research/chapter19/rr18/replay.sh` with Python 3.10+ and the
pinned Lean toolchain. The pipeline checks the [projection](research/chapter19/rr18/bounds/README.md),
classifies 332,424 candidate tuples, streams 122,472 witness triples
through the independent audit and verifies the Lean identities.

### Chapter 19 RR17

Run `bash research/chapter19/rr17/replay.sh` with Python 3.10+ and the
pinned Lean toolchain. This checks both derivations of the [line choices](research/chapter19/rr17/selections.txt),
generates 1,944 witness triples in a temporary file, audits all
31,819,392 monomial sums and verifies the Lean identities.

### Chapter 19 RR16

Run `bash research/chapter19/rr16/replay.sh` with Python 3.10+ and the
pinned Lean toolchain. This verifies the [group constructions](research/chapter19/rr16/groups/README.md),
audits the RR14 examples and residual line census, checks the quadratic
selectors and all 72 completion patterns, and verifies the Lean lemmas.

### Chapter 19 RR15

Run `bash research/chapter19/rr15/replay.sh` with Python 3.10+ and the
pinned Lean toolchain. This checks the [quadratic identity](research/chapter19/rr15/README.md)
on all 26,376 observations, verifies grid closure, audits the three
RR14 examples and checks five Lean lemmas. RR14 supplies the cell theorem.

### Chapter 19 RR14

Run `bash research/chapter19/rr14/replay.sh` with Python 3.10+ and the
pinned Lean toolchain. This regenerates the [nine rows](research/chapter19/rr14/rows.txt)
and [31 decisions](research/chapter19/rr14/allocations.txt), audits
all 39 combinations and verifies the line count in Lean. The grid
argument uses the RR12 and RR13 inputs checked below.

### Chapter 19 RR13

Run `bash research/chapter19/rr13/replay.sh` with Python 3.10+ and the
pinned Lean toolchain. This regenerates the [three tests](research/chapter19/rr13/rows.txt),
compares all RR12 triples, audits the thirteen combinations, checks
the grid allocations and cubic rank, and verifies the Lean bound.

### Chapter 19 RR12

Run `bash research/chapter19/rr12/replay.sh` with Python 3.10+ and the
pinned Lean toolchain. This regenerates the [thirteen rows](research/chapter19/rr12/rows.txt),
checks all 70,928 moments, verifies the residual identities and compares
the witness costs with the [lower bounds](research/chapter19/rr12/bounds/README.md).
It also checks the Lean translation law and grid equations.

### Chapter 19 RR11

Run `bash research/chapter19/rr11/replay.sh` with Python 3.10+ and
the pinned Lean toolchain. Using tracked RR8 and RR10 data, this checks
both line counts, regenerates the [basis](research/chapter19/rr11/rows.txt),
replays the RR10 verifier, checks separator and target pairings and
compiles the [Lean identities](research/chapter19/rr11/formal/README.md).

### Chapter 19 RR10

Use Python 3.10+ and the pinned Lean toolchain. The [replay](research/chapter19/rr10/replay.sh)
regenerates 415 rows from the RR8 table, checks actual support,
annihilation and independence modulo plane sums, runs the reading
controls and checks the standalone Lean module.

~~~sh
bash research/chapter19/rr10/replay.sh
~~~

To [test a reading](research/chapter19/rr10/README.md#using-the-tests)
supply one ternary value per RR8 observation in table order.

~~~sh
python3 -B research/chapter19/rr10/test_reading.py values.txt
~~~

### Chapter 19 RR9

Use Python 3.10+ and the pinned Lean toolchain. The [replay](research/chapter19/rr9/replay.sh)
uses the tracked RR8 observations, checks the residual rank and independent
Newton calculation, compares dimension tables, verifies the plane counts
and runs the standalone Lean module. To regenerate the observations use
the RR8 replay below.

~~~sh
bash research/chapter19/rr9/replay.sh
~~~

### Chapter 19 RR8

Use Python 3.10+, C++17, GMP, pkg-config and the pinned Lean toolchain.
The [replay](research/chapter19/rr8/replay.sh) regenerates the full
observation table and multiplicities from the 56 silent RR5 inputs,
checks polynomial formulas and lower certificates, compares plane
constraints and filtered ranks, then runs the standalone Lean module.

~~~sh
bash research/chapter19/rr8/replay.sh
~~~

### Chapter 19 RR7

Use Python 3.10+, C++17, GMP, pkg-config and the pinned Lean toolchain.
The [replay](research/chapter19/rr7/replay.sh) regenerates parent jets
on the 56 silent RR5 rows, checks the two A calculations and the B
comparison, verifies precision witnesses and linear costs, then checks
the standalone Lean module. The reference heads come from RR5.

~~~sh
bash research/chapter19/rr7/replay.sh
~~~

### Chapter 19 RR6

Use Python 3.10+, C++17, GMP, pkg-config and the pinned Lean toolchain.
The [replay](research/chapter19/rr6/replay.sh) identifies the 56 silent
histories, regenerates their integer jets, checks both decoders and
lower witnesses, computes the plane trees from the RR5 tie census
and runs the standalone Lean module. To regenerate the entire reference
census use the RR5 replay below.

~~~sh
bash research/chapter19/rr6/replay.sh
~~~

### Chapter 19 RR5

From the root use Python 3.10+, C++17, GMP, pkg-config and the pinned
Lean toolchain. The [full replay](research/chapter19/rr5/replay.sh)
tests the RR4 trit formula, sparse census, silent cases, extra readings
and plane constraints. It then checks all 32,768 integer parents with
eight shared-prefix workers alongside the standalone Lean module.

~~~sh
bash research/chapter19/rr5/replay.sh
~~~


### Chapter 19 RR4

From the root use Python 3.10+, NumPy, C++17, GMP, pkg-config and the
pinned Lean toolchain. The [full replay](research/chapter19/rr4/replay.sh)
checks 8,192 parent ghosts with eight workers by default. It compares
the moment, interpolation, silence and plane results, then checks the
standalone Lean module. Pass `--jobs 2` to reduce ghost concurrency.
Pass `--quick` to use sparse predictions for the 8,188 nonsilent or
nontied histories and recompute ghosts only for the four silent words.

~~~sh
bash research/chapter19/rr4/replay.sh
~~~


### Chapter 19 RR3

From the root use Python 3.10+, NumPy, C++17, GMP, pkg-config and
the pinned Lean toolchain. The [RR3 replay](research/chapter19/rr3/replay.sh)
checks all 2,048 parents with up to six ghost processes, compares degree
and plane certificates, then checks the standalone Lean proof.

~~~sh
bash research/chapter19/rr3/replay.sh
~~~


### Chapter 19 RR2

From the root, use Python 3.10+, C++17, GMP, pkg-config and the pinned
Lean toolchain. The [RR2 replay](research/chapter19/rr2/replay.sh)
compares parent ghosts, degree certificates and dual ranks, checks both
planes and compiles the standalone Lean module.

~~~sh
bash research/chapter19/rr2/replay.sh
~~~

### Chapter 19 RR1


[RR1](research/chapter19/README.md) uses the sparse recurrence. From
the root run both implementations and compare the six review rows to
the [certificate table](research/chapter19/review/README.md).

~~~sh
set -eo pipefail
python3 -B research/chapter19/check.py | diff -u research/chapter19/expected.txt -
python3 -B research/chapter19/review/check.py
~~~

## Chapter 18

### KJ6 linear readings

From the root use Bash, Python 3.9+ with assertions, C++17, GMP
and pkg-config. See [formal KJ6](research/chapter18/formal-kj6/README.md#replay)
for the separate Lean build and axiom audit.

~~~sh
set -eo pipefail
d=research/chapter18/knowledge-jet/kj6
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
(cd research/chapter18/contact37 && python3 -B rows.py "$tmp/rows")
bash "$d/population/replay.sh" "$tmp/rows"
bash "$d/decoder/replay.sh" "$tmp/rows"
bash "$d/review/replay.sh"
~~~

### KJ5 projected E prefix

From the root use Bash, Python 3.9+ with assertions, C++17, GMP
and pkg-config. See [formal KJ5](research/chapter18/formal-kj5/README.md#replay)
for the separate Lean build and axiom audit.

~~~sh
set -eo pipefail
d=research/chapter18/knowledge-jet/kj5
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
(cd research/chapter18/contact37 && python3 -B rows.py "$tmp/rows")
bash "$d/population/replay.sh" "$tmp/rows"
bash "$d/decoder/replay.sh" "$tmp/rows"
bash "$d/review/replay.sh"
~~~

### KJ4 tangent frontier

From the root use Bash, Python 3.9+ with assertions, C++17, GMP
and pkg-config. The hybrid replay also runs the Cycle 41 cuts test.
See [formal KJ4](research/chapter18/formal-kj4/README.md#replay)
for both Lean modules and the axiom audit.

~~~sh
set -eo pipefail
d=research/chapter18/knowledge-jet
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
(cd research/chapter18/contact37 && python3 -B rows.py "$tmp/rows")
for check in kj2/population kj4/population kj4/hybrid; do
    bash "$d/$check/replay.sh" "$tmp/rows"
done
bash "$d/kj4/review/replay.sh"
~~~

### KJ3 unequal cutoffs

Use Bash, Python 3.9+ with assertions, C++17, GMP and pkg-config.
From the root replay the KJ2 inputs, both KJ3 upper checks and
the direct witnesses. See [UnequalCut](research/chapter18/formal-kj3/README.md)
for the separate Lean build and axiom audit.

~~~sh
set -eo pipefail
d=research/chapter18/knowledge-jet
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
(cd research/chapter18/contact37 && python3 -B rows.py "$tmp/rows")
for check in kj2/population kj2/windows kj3/population kj3/normal; do
    bash "$d/$check/replay.sh" "$tmp/rows"
done
bash "$d/kj3/review/replay.sh"
~~~

### KJ2 sharp joint cutoff

Use Bash, Python 3.9+ with assertions, C++17, GMP and pkg-config.
Run from the root. See [JointCut](research/chapter18/formal-kj2/README.md)
for the targeted Lean build and axiom audit.

~~~sh
set -eo pipefail
d=research/chapter18/knowledge-jet/kj2
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
(cd research/chapter18/contact37 && python3 -B rows.py "$tmp/rows")
bash "$d/population/replay.sh" "$tmp/rows"
bash "$d/review/replay.sh"
bash "$d/windows/replay.sh" "$tmp/rows"
~~~

### KJ1 joint differential contact

Use Bash, Python 3.9+ with assertions, C++17, GMP and pkg-config.
From the root, share the Cycle 37 rows and compare the 768 direct
parents with the population export. For the separate Lean build and
axiom audit see [formal KJ1](research/chapter18/formal-kj1/README.md#replay).

~~~sh
set -eo pipefail
d=research/chapter18/knowledge-jet
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
bash "$d/replay.sh"
(cd "$d" && python3 -B ../contact37/rows.py "$tmp/rows")
bash "$d/population/replay.sh" "$tmp/rows" "$tmp/slice"
bash "$d/signed/replay.sh" "$tmp/rows"
bash "$d/review/replay.sh" "$tmp/slice"
diff -u <(sed -n '/^x s band/,$p' "$d/signed/expected.txt") <(grep -A21 '^x s band' "$d/review/audit.txt")
~~~

### Small model SM1

From the root, use Python 3.10+, C++17, GMP, pkg-config and the pinned
Lean toolchain. Compare the five- and seven-unit ghost calculations
with their saved tables. The [independent sparse review](research/chapter18/small-model/review/README.md)
prints six rows for comparison with its table.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
model=research/chapter18/small-model
for dir in "$model" "$model/sm1"; do
  python3 -B "$dir/check.py" "$tmp/ghost" | diff -u "$dir/expected.txt" -
done
python3 -B "$model/review/check.py"
(cd lean && lean WittCarryAtlas/SmallModel18.lean)
~~~

### Fixed and adaptive orbit recovery

[Recovery](research/chapter18/duality/recovery/README.md#replay)
uses Python with NumPy, C++17, GMP and pkg-config. From the root run

~~~sh
bash research/chapter18/duality/recovery/replay.sh
~~~

The replay rebuilds the 1,024 labeled D11 states, checks fixed distances
and input witnesses, exhausts the single-coordinate obstruction and
tests the adaptive schedules. Pass an absolute path to completed D6 rows
to reuse the arithmetic generation.

### Synthesis S2

[Independent checks](research/chapter18/synthesis/s2/README.md#reproduction)
use Python with NumPy, C++17, GMP and pkg-config. From the root run

~~~sh
bash research/chapter18/synthesis/s2/replay.sh
bash research/audits/chapter18/replay.sh
~~~

The first run regenerates K6 and D6 inputs, separates 291 states,
checks all three output spaces and scans every nonempty continuation
through 14 pairs. The second uses the original review methods. For
upstream K13 and D13 commands see the
[audit](research/audits/chapter18/README.md#reproduction).

### Synthesis S1

From [the synthesis directory](research/chapter18/synthesis/README.md#replay-and-evidence)
run `python3 -B check.py | diff -u expected.txt -` with pipe failure
enabled. This checks the comparison using D7 representatives and the
K11 decoder. The underlying arithmetic enumerations have separate replays.

### Cycle 47

Run the local replays for [mid47](research/chapter18/mid47/README.md),
[contact47](research/chapter18/contact47/README.md#replay),
[cost47](research/chapter18/cost47/README.md#replay) and
[Paper II](research/chapter18/synthetic2/README.md#51-a-second-probe-saves-one-slot-at-length-twenty).
Start [Loop47](research/chapter18/formal47/README.md) at the repository root.
The direct restart reads 46 distinct 21-unit prefixes.

### Cycle 46

Run [mid46](research/chapter18/mid46/README.md#replay),
[contact46](research/chapter18/contact46/README.md#replay),
[cost46](research/chapter18/cost46/README.md#replay) and
[Paper II](research/chapter18/synthetic2/README.md#49-optimizing-the-input-and-realizing-it)
from their respective directories. Start [Reverse46](research/chapter18/formal46/README.md#replay)
at the repository root. Row 19 uses 88 distinct unprefixed inputs.

### Cycle 45

Run [mid45](research/chapter18/mid45/README.md#replay),
[contact45](research/chapter18/contact45/README.md#replay),
[cost45](research/chapter18/cost45/README.md#replay) and
[Paper II](research/chapter18/synthetic2/README.md#47-uniform-readings-in-a-prescribed-endpoint-fiber)
from their respective directories. Start [Reverse45](research/chapter18/formal45/README.md#replay)
at the repository root. The full comparison replay uses 403 initial states.

### Cycle 44

Run [mid44](research/chapter18/mid44/README.md#replay),
[contact44](research/chapter18/contact44/README.md#replay),
[cost44](research/chapter18/cost44/README.md#replay) and
[Paper II](research/chapter18/synthetic2/README.md#45-information-gained-from-a-second-endpoint)
from their respective directories. Start [Reverse44](research/chapter18/formal44/README.md#boundary-and-replay)
at the repository root. The plus census uses a five-pair inverse table.

### Cycle 43

Run [mid43](research/chapter18/mid43/README.md),
[contact43](research/chapter18/contact43/README.md#replay),
[cost43](research/chapter18/cost43/README.md#replay) and
[Paper II §43](research/chapter18/synthetic2/README.md#43-two-additional-low-pairs)
from their respective directories. For [Lean reachability](research/chapter18/formal43/README.md#replay)
start at the repository root. The later restart uses four new
integer ghost computations and existing upstream censuses.

### Cycle 42

Run [mid42](research/chapter18/mid42/README.md),
[contact42](research/chapter18/contact42/README.md#replay),
[cost42](research/chapter18/cost42/README.md#replay) and
[Paper II §40](research/chapter18/synthetic2/README.md#40-a-bound-for-every-later-moving-test-at-fixed-width)
from their respective directories. For the [Lean build and audit](research/chapter18/formal42/README.md#replay)
start at the repository root. The cost42 replay checks the new
boundary and numerical ledger. Earlier large censuses have separate
reproduction commands.

### Cycle 41

Run the replay commands in [mid41](research/chapter18/mid41/README.md),
[contact41](research/chapter18/contact41/README.md#replay),
[cost41](research/chapter18/cost41/README.md#replay) and
[Paper II §37](research/chapter18/synthetic2/README.md#37-moving-linear-tests-with-a-fixed-high-part)
from their respective directories. Run the [Lean build and audit](research/chapter18/formal41/README.md#replay)
from the repository root.

### Cycle 40

Run the replay blocks in [mid40](research/chapter18/mid40/README.md#replay-and-limits),
[contact40](research/chapter18/contact40/README.md#replay),
[cost40](research/chapter18/cost40/README.md#replay) and
[Paper II §35](research/chapter18/synthetic2/README.md#35-a-single-linear-trit-at-the-entropy-boundary)
from their respective directories. The [Lean replay](research/chapter18/formal40/README.md#replay)
starts at the repository root and includes the axiom audit.

### Cycle 39

Run the [contact](research/chapter18/contact39/README.md#replay)
and [visibility](research/chapter18/cost39/README.md#replay)
checks in their directories. Both can reuse previously generated
row files. From the repository root run

~~~sh
set -eo pipefail
(cd research/chapter18/mid39 && python3 -B recursive.py | diff -u costs.txt - && python3 -B compare.py | diff -u comparison.txt - && python3 -B verify.py | diff -u checks.txt -)
(cd research/chapter18/synthetic2 && python3 -B reverse39.py | diff -u reverse39.txt -)
(cd lean && lake build WittCarryAtlas.Binomial.Rotate39 && lake env lean ../research/chapter18/formal39/Audit.lean)
~~~

### Cycle 38

Run the [twelve-unit contact](research/chapter18/contact38/README.md#replay)
and [57-unit visibility](research/chapter18/cost38/README.md#replay)
replays in their directories. Run the other checks from the root.

~~~sh
set -eo pipefail
(cd research/chapter18/mid38 && python3 -B cover.py | diff -u cover.txt - && python3 -B blocks.py | diff -u counts.txt - && python3 -B check.py | diff -u checks.txt -)
(cd research/chapter18/synthetic2 && python3 -B signed38.py | diff -u signed38.txt -)
(cd lean && lake build WittCarryAtlas.Binomial.Swap38 && lake env lean ../research/chapter18/formal38/Audit.lean)
~~~

### Cycle 37

The [contact census](research/chapter18/contact37/README.md#checks-and-limits)
requires GMP and regenerates the finite rows. The
[precision audit](research/chapter18/cost37/README.md#replay)
reuses the raw 55-unit streams. Run both linked replays separately.
From the root the remaining checks are

~~~sh
set -eo pipefail
(cd research/chapter18/mid37 && python3 -B controls.py | diff -u controls.txt - && python3 -B graph.py | diff -u graph.txt - && python3 -B lines.py && python3 -B lift.py | diff -u lift.txt -)
(cd research/chapter18/synthetic2 && python3 -B joint37.py | diff -u joint37.txt -)
(cd lean && lake build WittCarryAtlas.Binomial.Offset37 && lake env lean ../research/chapter18/formal37/Audit.lean)
~~~

### Cycle 36

Run these from the repository root. The [55-unit verification](research/chapter18/cost36/README.md#replay)
includes a separate large descent, two branch scans and the last
unprefixed boundary calculation.

~~~sh
set -eo pipefail
(cd research/chapter18/mid36 && python3 -B low.py | diff -u low.txt - && python3 -B slopes.py && python3 -B construct.py | diff -u constructed.txt -)
(cd research/chapter18/contact36 && python3 -B census.py | diff -u expected.txt - && python3 -B controls.py)
(cd research/chapter18/synthetic2 && python3 -B survival.py | diff -u survival.txt - && python3 -B lift.py | diff -u lift.txt -)
(cd lean && lake build WittCarryAtlas.Binomial.Interpolate36 && lake env lean ../research/chapter18/formal36/Audit.lean)
~~~

### Cycle 35

Run these from the repository root. The [55-unit minus replay](research/chapter18/cost35/README.md#replay)
separately requires the degree-814 rows and integer ghost controls.

~~~sh
set -eo pipefail
(cd research/chapter18/mid35 && python3 -B verify.py | diff -u expected.txt -)
(cd research/chapter18/contact35 && python3 -B audit.py | diff -u expected.txt -)
(cd research/chapter18/synthetic2 && python3 -B tradeoff.py && python3 -B entropy.py | diff -u entropy.txt -)
(cd lean && lake build WittCarryAtlas.Binomial.Basis35 && lake env lean ../research/chapter18/formal35/Audit.lean)
~~~

### Cycle 34

Follow the [55-unit gate and coefficient controls](research/chapter18/cost34/README.md)
for the separate precision replay. The controls compare with the
independent ghost arrays. For sparse coverage, the two Paper II
results, suffix recovery and the 40-declaration Lean audit run

~~~sh
set -eo pipefail
(cd research/chapter18/cost34 && python3 -B linear.py | diff -u linear.txt -)
(cd research/chapter18/synthetic2 && python3 -B recognition.py && python3 -B mixing.py)
(cd research/chapter18/contact34 && python3 -B classify.py | diff -u expected.txt -)
(cd lean && lake build WittCarryAtlas.Binomial.Shear34 && lake env lean ../research/chapter18/formal34/Audit.lean)
~~~

### Cycle 33

Follow the [53-unit replay](research/chapter18/cost33/README.md)
including the 32 boundary inputs, the [positive pair construction](research/chapter18/cost33/realization.md#constructive-replay)
and the [independent ghost calculation](research/chapter18/ghost33/README.md).
The latter uses GMP with C++ headers. The Lean audit covers 13
declarations. The first two commands below regenerate the arithmetic
census and compare its mixed tails with the Lean list.

~~~sh
set -eo pipefail
(cd research/chapter18/lifts28 && python3 -B classify.py | diff -u expected.txt - && python3 -B verify.py)
python3 -B research/chapter18/formal33/check.py
(cd lean && lake build WittCarryAtlas.Binomial.Lift33 && lake env lean ../research/chapter18/formal33/Audit.lean)
(cd research/chapter18/synthetic2 && python3 -B selection.py && python3 -B histories.py)
(cd research/chapter18/contact33 && python3 -B cost.py | diff -u expected.txt -)
~~~

### Cycle 32

Use the [51-unit replay](research/chapter18/cost32/README.md) for the
gate and midpoint checks. Contact requires C++17. The Lean audit
covers nine declarations.

~~~sh
set -eo pipefail
(cd lean && lake build WittCarryAtlas.Binomial.Lift32 && lake env lean ../research/chapter18/formal32/Audit.lean)
(cd research/chapter18/synthetic2 && python3 -B uniform.py)
(cd research/chapter18/contact32 && python3 -B audit.py | diff -u expected.txt -)
~~~

### Cycle 31

Use the [49-unit replay](research/chapter18/cost31/README.md) for the
gate comparison and both midpoint scans. Contact requires C++17.
The sparse replay checks the origins and all 61 rank comparisons.

~~~sh
set -eo pipefail
(cd lean && lake build WittCarryAtlas.Binomial.Lift31 && lake env lean ../research/chapter18/formal31/Audit.lean)
(cd research/chapter18/synthetic2 && python3 -B joint.py && python3 -B sparse.py | diff -u sparse.txt -)
(cd research/chapter18/contact31 && (python3 -B audit.py && python3 -B silence.py) | diff -u expected.txt -)
~~~

### Cycle 30

Follow the [47-unit replay](research/chapter18/cost30/README.md) for
the gate recurrence, corrections and remaining eight extensions.
Use C++17 for contact. The Lean audit checks the §9 formal results.

~~~sh
set -eo pipefail
(cd lean && lake build WittCarryAtlas.Binomial.Lift30 && lake env lean ../research/chapter18/formal30/Audit.lean)
(cd research/chapter18/lifts30 && python3 -B check.py | diff -u expected.txt -)
(cd research/chapter18/contact30 && python3 -B offset.py | diff -u expected.txt -)
(cd research/chapter18/synthetic2 && python3 -B check.py && python3 -B separate.py && python3 -B costs.py && python3 -B prefix.py && python3 -B joint.py)
~~~

### Cycle 29

Run the [45-unit replay](research/chapter18/cost29/README.md) for
the stopping rule, boundary corrections and visibility counts.
The contact decoder requires C++17. The Lean audit covers 21
declarations. The paper uses the earlier width-81 orbit classification.

~~~sh
set -eo pipefail
(cd lean && lake build WittCarryAtlas.Binomial.Lift29 &&
 lake env lean ../research/chapter18/formal29/Audit.lean)
(cd research/chapter18/lifts29 && python3 -B check.py | diff -u expected.txt -)
(cd research/chapter18/contact29 && python3 -B decoder.py | diff -u expected.txt -)
(cd research/chapter18/synthetic2 && python3 -B check.py && python3 -B separate.py &&
 python3 -B costs.py && python3 -B prefix.py)
~~~

### Cycle 28

Follow the [43-unit proof and replay](research/chapter18/cost28/README.md)
for the sparse, midpoint and plus calculations. The following checks
cover the 11-declaration Lean audit, all 24 parent classes, both signs
and 729 tangent choices, contact and Paper II.

~~~sh
set -eo pipefail
(cd lean && lake build WittCarryAtlas.Binomial.Lift28 &&
 lake env lean ../research/chapter18/formal28/Audit.lean)
(cd research/chapter18/lifts28 && python3 -B classify.py | diff -u expected.txt - && python3 -B verify.py)
(cd research/chapter18/contact28 && python3 -B transport.py && python3 -B probes.py | diff -u expected.txt -)
(cd research/chapter18/synthetic2 && python3 -B check.py && python3 -B separate.py && python3 -B costs.py)
~~~

### Cycle 27

Run the [41-unit replay](research/chapter18/cost27/README.md) with
Python, C++17 and the degree-814 rows. The smaller contact replay
builds its own degree-62 states. The Lean audit covers 30 declarations.

~~~sh
set -eo pipefail
(cd lean && lake build WittCarryAtlas.Binomial.Lift27 &&
 lake env lean ../research/chapter18/formal27/Audit.lean)
(cd research/chapter18/lifts27 && python3 -B census.py | diff -u expected.txt -)
(cd research/chapter18/contact27 && python3 -B check.py | diff -u expected.txt -)
(cd research/chapter18/synthetic2 && python3 -B check.py && python3 -B separate.py)
~~~

### Cycle 26

Use the [39-unit replay](research/chapter18/cost26/README.md#limits-and-replay)
and [leading-zero replay](research/chapter18/contact26/README.md#replay).
They can share one directory of degree-814 rows. The second replay
also checks one initial zero with integer ghosts.

~~~sh
set -eo pipefail
(cd lean && lake build WittCarryAtlas.Binomial.Lift26 &&
 lake env lean ../research/chapter18/formal26/Audit.lean)
(cd research/chapter18/lifts26 && python3 -B check.py | diff -u expected.txt -)
(cd research/chapter18/synthetic2 && python3 -B check.py)
~~~

### Cycle 25

Run from the root with Python 3.9+, assertions enabled, C++17,
GMP, pkg-config and the [Lean setup](lean/README.md). Reuse the
complete degree-814 rows if available. The Lean audit covers 18
declarations. The census and contact proof are external.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
(cd lean && lake build WittCarryAtlas.Binomial.Lift25 &&
 lake env lean ../research/chapter18/formal25/Audit.lean)
(cd "$dir/lifts25"
 python3 -B check.py | diff -u expected.txt -
 python3 -B verify.py)
(cd "$dir/contact25"
 python3 -B seeds.py "$scratch/ghost" | diff -u seeds.txt -
 python3 -B tails.py "$scratch/ghost" | diff -u tails.txt -)
(cd "$dir/contact24" && python3 -B check.py "$scratch/ghost" | diff -u expected.txt -)
python3 -B "$dir/scale13/rows.py" "$scratch/rows"
(cd "$dir/cost25"
 python3 -B ../cost20/algebra.py
 python3 -B minus.py > "$scratch/minus"
 python3 -B descend.py "$scratch/minus" | diff -u descend.txt -
 python3 -B filter.py > "$scratch/jobs"
 python3 -B scan.py "$scratch/rows" "$scratch/jobs" | diff -u expected.txt -)
```

### Cycle 24

Run from the root with Python 3.9+, assertions enabled, C++17,
GMP, pkg-config and the [Lean setup](lean/README.md). Reuse the
complete degree-814 rows if available. The Lean audit covers 14
declarations. The census and contact proof are external.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
(cd lean && lake build WittCarryAtlas.Binomial.Lift24 &&
 lake env lean ../research/chapter18/formal24/Audit.lean)
(cd "$dir/lifts24"
 python3 -B check.py | diff -u expected.txt -
 python3 -B audit.py)
(cd "$dir/example24" && python3 -B check.py "$scratch/ghost" | diff -u expected.txt -)
(cd "$dir/contact24"
 python3 -B check.py "$scratch/ghost" | diff -u expected.txt -)
python3 -B "$dir/scale13/rows.py" "$scratch/rows"
(cd "$dir/cost24"
 python3 -B ../cost20/algebra.py
 python3 -B minus.py | diff -u minus.txt -
 python3 -B descend.py | diff -u descend.txt -
 python3 -B scan.py "$scratch/rows" | diff -u expected.txt -)
```

### Cycle 23

Run from the root with Python 3.9+, assertions enabled, C++17,
GMP, pkg-config and the [Lean setup](lean/README.md). Reuse the
complete degree-814 rows if available. The Lean audit covers 17
declarations. The census and contact proof are external. The separate
row-19 driver permits the larger cutoff 116000.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
(cd lean && lake build WittCarryAtlas.Binomial.Lift23 &&
 lake env lean ../research/chapter18/formal23/Audit.lean)
(cd "$dir/lifts23" && python3 -B check.py | diff -u expected.txt -)
(cd "$dir/example23" && python3 -B check.py "$scratch/ghost" | diff -u expected.txt -)
(cd "$dir/contact23"
 python3 -B cuts.py | diff -u cuts.txt -
 python3 -B check.py "$scratch/ghost" | diff -u expected.txt -)
python3 -B "$dir/scale13/rows.py" "$scratch/rows"
(cd "$dir/cost23"
 python3 -B ../cost20/algebra.py
 python3 -B ../cost20/sparse.py | diff -u ../cost20/sparse.txt -
 python3 -B minus.py | diff -u minus.txt -
 c++ -O3 -std=c++17 control.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/control"
 python3 -B direct.py "$scratch/control" | diff -u direct.txt -
 python3 -B scan.py "$scratch/rows" | diff -u expected.txt -)
```

### Cycle 22

Run from the root with Python 3.9+, assertions enabled, C++17,
GMP, pkg-config and the [Lean setup](lean/README.md). Reuse the
complete degree-814 rows if available. The Lean audit covers 28
declarations. The word comparisons and contact proof are external.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
(cd lean && lake build WittCarryAtlas.Binomial.Lift22 &&
 lake env lean ../research/chapter18/formal22/Audit.lean)
(cd "$dir/lifts22" && python3 -B check.py | diff -u expected.txt -)
(cd "$dir/contact22"
 python3 -B check.py "$scratch/ghost" | diff -u expected.txt -)
python3 -B "$dir/scale13/rows.py" "$scratch/rows"
(cd "$dir/cost22"
 python3 -B ../cost20/algebra.py
 python3 -B ../cost20/sparse.py | diff -u ../cost20/sparse.txt -
 python3 -B minus.py | diff -u minus.txt -
 python3 -B term.py "$scratch/rows" | diff -u term.txt -
 python3 -B direct.py "$scratch/ghost" | diff -u direct.txt -
 python3 -B scan.py "$scratch/rows" | diff -u expected.txt -)
```

### Cycle 21

Run from the root with Python 3.9+, assertions enabled, C++17,
GMP, pkg-config and the [Lean setup](lean/README.md). Reuse the
complete degree-814 rows if available. The Lean audit covers 23
declarations. The word comparisons and contact proof are external.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
(cd lean && lake build WittCarryAtlas.Binomial.Relative21 &&
 lake env lean ../research/chapter18/formal21/Audit.lean)
(cd "$dir/lifts21" && python3 -B check.py | diff -u expected.txt -)
(cd "$dir/contact21"
 (python3 -B projection.py && python3 -B derivative.py "$scratch/ghost") | diff -u expected.txt -)
python3 -B "$dir/scale13/rows.py" "$scratch/rows"
(cd "$dir/cost21"
 python3 -B ../cost20/algebra.py
 python3 -B ../cost20/sparse.py | diff -u ../cost20/sparse.txt -
 python3 -B direct.py "$scratch/ghost" | diff -u direct.txt -
 python3 -B scan.py "$scratch/rows" | diff -u expected.txt -)
```

### Cycle 20

Use Python 3.9+ with assertions enabled, C++17, GMP, pkg-config
and the [Lean setup](lean/README.md). Run from the root. The
degree-814 rows may be reused. The direct and boundary runs
supply finite evidence outside the Lean kernel.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
(cd "$dir/synthetic" && python3 -B check.py | diff -u expected.txt -)
(cd "$dir/linear20" && python3 -B check.py | diff -u expected.txt -)
(cd "$dir/contact20" && python3 -B scan.py | diff -u expected.txt -)
(cd lean && lake build WittCarryAtlas.Binomial.Cohom20 &&
 lake env lean ../research/chapter18/formal20/Audit.lean)
python3 -B "$dir/formal20/boundary.py" "$scratch/ghost"
python3 -B "$dir/scale13/rows.py" "$scratch/rows"
(cd "$dir/cost20"
 python3 -B algebra.py
 python3 -B sparse.py | diff -u sparse.txt -
 python3 -B direct.py "$scratch/ghost" | diff -u direct.txt -
 python3 -B scan.py "$scratch/rows" | diff -u expected.txt -)
```

### Cycle 19

Use the cycle 18 prerequisites. The degree-814 rows can be reused.
The four Lean declarations have an axiom audit. The final two
checks of the predicted polynomial are external.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
(cd "$dir/blocks" && sh replay.sh full)
(cd "$dir/linear19" && python3 -B check.py | diff -u expected.txt -)
python3 -B "$dir/scale13/rows.py" "$scratch/rows"
(cd "$dir/cost19"
 python3 -B algebra.py
 python3 -B scan.py "$scratch/rows" | diff -u expected.txt -)
(cd "$dir/contact19"
 (python3 -B bounds.py && python3 -B scan.py "$scratch/rows") | diff -u expected.txt -)
(cd lean && lake build WittCarryAtlas.Binomial.Delay19 &&
 lake env lean ../research/chapter18/formal19/Audit.lean)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
python3 -B "$dir/formal19/check.py" "$scratch/ghost"
```

### Cycle 18

From the root use Python 3.9+, C++17, GMP, pkg-config and the
[Lean setup](lean/README.md) with assertions enabled. The audit
covers 12 declarations. Only the short first-response checks
remain external to the terminal implications. Complete degree-814
rows may be reused in place of regenerating 284 MB.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
(cd lean && lake build WittCarryAtlas.Binomial.Aux18 &&
 lake env lean ../research/chapter18/formal18/Audit.lean)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
python3 -B "$dir/formal18/check.py" "$scratch/ghost" | diff -u "$dir/formal18/expected.txt" -
(cd "$dir/queries18"
 python3 -B triangle.py | diff -u triangle.txt -
 python3 -B survey.py | tail -n +2 | diff -u survey.txt -)
(cd "$dir/cost18"
 python3 -B algebra.py
 python3 -B ../scale13/rows.py "$scratch/rows"
 python3 -B scan.py "$scratch/rows" | diff -u expected.txt -)
(cd "$dir/contact18"
 python3 -B short.py | diff -u short.txt -
 python3 -B scan.py "$scratch/ghost" | diff -u expected.txt -)
```

### Cycle 17

From the root use Python 3.9+, C++17, GMP, pkg-config and the
[Lean setup](lean/README.md). Keep assertions enabled. The 17
audited declarations use the short hypotheses checked separately
by integer ghosts. Complete degree-814 rows from cycle 16 may
be reused in place of generating another 284 MB.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
(cd lean && lake build WittCarryAtlas.Binomial.Inner18 &&
 lake env lean ../research/chapter18/formal17/Audit.lean)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
python3 -B "$dir/formal17/check.py" "$scratch/ghost" | diff -u "$dir/formal17/expected.txt" -
(cd "$dir/lines17" && python3 -B check.py | tail -n +2 | diff -u expected.txt -)
(cd "$dir/cost17"
 python3 -B algebra.py
 python3 -B ../scale13/rows.py "$scratch/rows"
 python3 -B scan.py "$scratch/rows" | diff -u expected.txt -)
(cd "$dir/contact17"
 python3 -B identity.py
 c++ -std=c++17 -O3 -pthread scan.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/scan"
 python3 -B scan.py "$scratch/scan" | diff -u expected.txt -)
```

### Cycle 16

From the root with Python 3.9+, C++17, GMP, pkg-config and the
[Lean setup](lean/README.md), keep assertions enabled. The full
[third-scale replay](research/chapter18/cost16/README.md#replay)
uses about 284 MB of row data. The Lean audit covers 15 declarations.
The final two comparisons use integer ghosts outside Lean.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
(cd lean && lake build WittCarryAtlas.Binomial.Last18 &&
 lake env lean ../research/chapter18/formal16/Audit.lean)
(cd "$dir/triangles16" && python3 -B check.py | tail -n +2 | diff -u expected.txt -)
(cd "$dir/cost16"
 python3 -B -c 'import runpy; runpy.run_path("../scale13/verify.py")["scalar"]()'
 python3 -B ../scale13/rows.py "$scratch/rows"
 python3 -B scan.py "$scratch/rows" | diff -u expected.txt -)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
(cd "$dir/contact16" && python3 -B proof.py "$scratch/ghost" | diff -u expected.txt -)
(cd "$dir/bridge16" && python3 -B inner.py "$scratch/ghost" | diff -u expected.txt -)
```

### Cycle 15

From the root with the cycle 14 prerequisites, run the following
and the [level-eleven scan and shorter prefix comparisons](research/chapter18/contact15/README.md#replay).
The Python enumeration checks the silent set independently of the
C++ scan. The two coefficient computations share the ghost engine.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
(cd lean && lake build WittCarryAtlas.Binomial.List18 &&
 lake env lean ../research/chapter18/formal15/Audit.lean)
(cd "$dir/fibers15" && python3 -B check.py | tail -n +2 | diff -u expected.txt -)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
(cd "$dir/delay15"
 python3 -B check.py "$scratch/ghost" | diff -u expected.txt -
 c++ -O3 -std=c++17 endpoint.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/end"
 "$scratch/end" | python3 -B endpoint.py | diff -u endpoint.txt -)
```

### Cycle 14

From the root with Python 3.9+, C++17, GMP, pkg-config and the
[Lean setup](lean/README.md), leave assertions enabled.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
(cd lean && lake build WittCarryAtlas.Binomial.Seeds18 &&
 lake env lean ../research/chapter18/formal14/Audit.lean)
(cd "$dir/cost14" && python3 -B check.py | diff -u expected.txt -)
(cd "$dir/fibers14" && python3 -B check.py | tail -n +2 | diff -u expected.txt -)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
c++ -O3 -std=c++17 -pthread "$dir/contact14/compare.cpp" $(pkg-config --cflags --libs gmp) -o "$scratch/compare"
(cd "$dir/contact14" && python3 -B scan.py | "$scratch/compare" | diff -u expected.txt -)
(cd "$dir/contact14" && python3 -B explain.py "$scratch/ghost" | diff -u leaders.txt -)
```

The [component comparison](research/chapter18/fibers14/README.md#how-to-replay)
also accepts the earlier parent export. The contact scan sends
prefix counts and offset frequencies to standard error.

### Cycle 13

From the root use Python 3.9+, C++17, GMP, pkg-config and
the [Lean setup](lean/README.md). Keep assertions enabled.
The scans take several minutes. The degree-814 row files require
about 284 MB of temporary storage.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
(cd lean && lake build WittCarryAtlas.Binomial.Response18 &&
 lake env lean ../research/chapter18/formal13/Audit.lean)
(cd "$dir/fibers13" && python3 -B first.py | diff -u first.txt -)
(cd "$dir/fibers13" && python3 -B check.py | tail -n +2 | diff -u expected.txt -)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
(cd "$dir/scale13" && python3 -B unit.py | diff -u units.txt -)
python3 -B "$dir/scale13/rows.py" "$scratch/rows"
c++ -O3 -std=c++17 -pthread "$dir/scale13/reduce.cpp" -o "$scratch/reduce"
"$scratch/reduce" "$scratch/rows" 403 | diff -u "$dir/scale13/reduced.txt" -
(cd "$dir/scale13" && python3 -B verify.py "$scratch/ghost" | diff -u verify.txt -)
c++ -O3 -std=c++17 "$dir/contact13/seed.cpp" $(pkg-config --cflags --libs gmp) -o "$scratch/seed"
(cd "$dir/contact13" && python3 -B check.py "$scratch/ghost" 4 | diff -u expected.txt -)
(cd "$dir/contact13" && python3 -B graph.py "$scratch/seed" | diff -u graph.txt -)
```

The [parent calculation](research/chapter18/fibers13/README.md#joint-calculation-and-checks)
also accepts the older parent export. The [graph check](research/chapter18/contact13/README.md)
reads the saved list of candidates and recomputes their seed responses.

### Cycle 12

From the root with Python 3.9+, C++17, GMP, pkg-config and
the [Lean setup](lean/README.md), keep assertions enabled and
allow several minutes for the zero-prefix scan and the precursor.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
(cd lean && lake build WittCarryAtlas.Binomial.Transport18 &&
 lake env lean ../research/chapter18/formal12/Audit.lean)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
(cd "$dir/scale12" && python3 -B direct.py "$scratch/ghost" | diff -u direct.txt -)
(cd "$dir/scale12" && python3 -B zeros.py | diff -u zeros.txt -)
(cd "$dir/scale12" && python3 -B verify.py "$scratch/ghost" | diff -u verify.txt -)
(cd "$dir/fibers12" && python3 -B check.py | diff -u expected.txt -)
(cd "$dir/contact12" && python3 -B check.py "$scratch/ghost" | diff -u expected.txt -)
(cd "$dir/contact12" && python3 -B leaders.py "$scratch/ghost" | diff -u leaders.txt -)
c++ -O3 -std=c++17 "$dir/contact11/measure.cpp" $(pkg-config --cflags --libs gmp) -o "$scratch/measure"
(cd "$dir/contact12" && python3 -B direct.py "$scratch/measure" | diff -u direct.txt -)
```

For an alternative calibration against the earlier degree-758
parent export, follow the [joint orbit replay](research/chapter18/fibers12/README.md#verification).

### Cycle 11

Run from the root with Python 3.9+, C++17, GMP, pkg-config and
the [Lean setup](lean/README.md). Keep assertions enabled. The full
precursor sweep takes several minutes. For a quick comparison use
the saved measurements and skip the last two lines.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
(cd lean && lake build WittCarryAtlas.Binomial.Lift18 &&
 lake env lean ../research/chapter18/formal11/Audit.lean)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
(cd "$dir/compose" && python3 -B check.py | diff -u expected.txt -)
(cd "$dir/compose" && python3 -B final.py "$scratch/ghost" | diff -u final.txt -)
(cd "$dir/compose" && python3 -B zeros.py | diff -u zeros.txt -)
python3 -B "$dir/orbits/zeros.py" --parent > "$scratch/jets"
(cd "$dir/realize" && python3 -B check.py | diff -u ranks.txt -)
(cd "$dir/realize" && python3 -B predict.py "$scratch/jets" | diff -u expected.txt -)
(cd "$dir/beyond10" && python3 -B check.py "$scratch/ghost" | diff -u expected.txt -)
(cd "$dir/contact11" && python3 -B check.py | diff -u expected.txt -)
c++ -O3 -std=c++17 "$dir/contact11/measure.cpp" $(pkg-config --cflags --libs gmp) -o "$scratch/measure"
(cd "$dir/contact11" && python3 -B sweep.py "$scratch/measure" 5 | diff -u measured.txt -)
```

### Cycle 10

Use Python 3.9+, C++17, GMP and the [Lean setup](lean/README.md).
With assertions enabled, run these from the root. The parent sweep
and precursor checks can take several minutes.

```bash
set -eo pipefail
dir=research/chapter18
scratch=$(mktemp -d)
(cd lean && lake build WittCarryAtlas.Binomial.Differential18 &&
 lake env lean ../research/chapter18/formal10/Audit.lean)
for study in differential10 probes cohomology; do
  (cd "$dir/$study" && python3 -B check.py | diff -u expected.txt -)
done
python3 -B "$dir/orbits/zeros.py" --parent > "$scratch/jets"
(cd "$dir/lift10" && python3 -B check.py "$scratch/jets" | diff -u expected.txt -)
(cd "$dir/lift10" && python3 -B witnesses.py | diff -u witnesses.txt -)
c++ -O3 -std=c++17 exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/ghost"
(cd "$dir/beyond10" && python3 -B check.py "$scratch/ghost" | diff -u expected.txt -)
(cd "$dir/beyond10" && c++ -O3 -std=c++17 compare.cpp $(pkg-config --cflags --libs gmp) -o "$scratch/compare")
(cd "$dir/beyond10" && "$scratch/compare" <expected.txt | python3 -B compare.py | diff -u comparison.txt -)
```

The probe and cohomology checks consume cycle-nine tables.
The new parent column uses the same closure through 434.

### Cycle 9

Use Python 3.9+, C++17, GMP and the [Lean setup](lean/README.md).
The safety traversal, integer ghosts and leading-zero replay can each
take several minutes. Use a 64 MiB stack for recursive C++ checks
(on macOS use `ulimit -s 65520`). From the root run

```bash
set -eo pipefail
dir=research/chapter18
(cd lean && lake build WittCarryAtlas.Binomial.Child18 &&
 lake env lean ../research/chapter18/formal9/Audit.lean)
(cd "$dir/support" && python3 -B check.py | diff -u expected.txt -)
(cd "$dir/orbits" && python3 -B close.py &&
 python3 -B collect.py 1295 | diff -u census.txt -)
(cd "$dir/orbits" && python3 -B zeros.py |
 python3 -B classify.py /dev/stdin | diff -u expected.txt -)
(cd "$dir/orbits" && python3 -B price.py | diff -u prices.txt -)
(cd "$dir/twelve" && python3 -B screen.py | diff -u screen.txt -)
(cd "$dir/twelve" && python3 -B unit.py | diff -u unit.txt -)
(cd "$dir/source9" && python3 -B check.py | diff -u expected.txt -)
(cd "$dir/source9" && python3 -B sources.py | diff -u sources.txt -)
(cd "$dir/source9" && python3 -B fibers.py | diff -u fibers.txt -)
(cd "$dir/source9" && python3 -B differential.py | diff -u differential.txt -)
(cd "$dir/source9" && bash verify.sh | diff -u verify.txt -)
```

For a direct test of the formula on the unreduced rows, save the
output of `zeros.py` to a temporary file. In `source9` pass
`../orbits/expected.txt` and that file as the two arguments to
`differential.py`. The [precursor replay](research/chapter18/support/README.md#replay)
provides a second route to the new contact, using the same integer
ghost implementation. The finite checks remain outside Lean.

### Cycle 8

From the root with Python 3.9+, assertions enabled, C++17 and
the [Lean setup](lean/README.md), run

```bash
set -eo pipefail
dir=research/chapter18
(cd "$dir/parent" && python3 -B check.py | diff -u expected.txt -)
(cd "$dir/cost" && python3 -B collect.py | diff -u rows.txt -)
(cd "$dir/cost" && python3 -B costs.py | diff -u expected.txt -)
(cd "$dir/tripling" && python3 -B check.py | diff -u expected.txt -)
(cd lean && lake build WittCarryAtlas.Binomial.Parent18 &&
 lake env lean ../research/chapter18/formal8/Audit.lean)
```

The parent check consumes cycle-seven tables. The cost check includes
parameter substitutions. Tripling uses integer ghosts on the length-11
unit words only. The formal module proves the parent identity and
conditional extraction results independently of the censuses.

### Cycle 7

With Python 3.9+, C++17, assertions enabled and the [Lean setup](lean/README.md)
run from the root

```bash
set -eo pipefail
dir=research/chapter18
(cd "$dir/decoder" && python3 -B check.py | diff -u expected.txt -)
(cd "$dir/equivalence" && python3 -B compare.py | diff -u expected.txt -)
(cd "$dir/scaling" && python3 -B transport.py | diff -u results.txt - && python3 -B joint.py | diff -u joint.txt -)
(cd lean && lake build WittCarryAtlas.Binomial.Recovery18 && lake env lean ../research/chapter18/formal7/Audit.lean)
```

The [digit](research/chapter18/decoder/README.md) and
[contact](research/chapter18/equivalence/README.md) checks share
graph assumptions and compare the same 156 records by digest.
The [joint table](research/chapter18/scaling/README.md) uses another
precision and includes depth 54. Regenerate its offline explorer with
`python3 -B research/chapter18/scaling/explorer.py`. The
[Lean audit](research/chapter18/formal7/README.md) checks twelve
statements under explicit polynomial hypotheses.

### Cycle 6

With the cycle-three prerequisites run the [record search](research/chapter18/record/README.md#replay)
and [two direct final-word calculations](research/chapter18/direct/README.md).
For the [clipped spectra](research/chapter18/clipped/README.md#replay)
and [scale-twelve exclusions](research/chapter18/twelve/README.md)
use their local replay instructions. The optional full scale-twelve
traversal was inconclusive. From the root also run

```bash
set -eo pipefail
(cd research/chapter18/clipped && python3 -B compare.py | diff -u comparison.txt - && python3 -B extend.py | diff -u extended.txt -)
(cd lean && lake build WittCarryAtlas.Binomial.Units18 && lake env lean ../research/chapter18/formal6/Audit.lean)
```

The [comparison](research/chapter18/clipped/windows.md) retains incoming
digits. The [seven Lean checks](research/chapter18/formal6/README.md)
cover polynomial implications. They do not certify the finite graph.

### Cycle 5

From the repository root with the cycle-three prerequisites, run

```bash
set -eo pipefail
bash research/chapter18/paths/run.sh
(cd lean && lake build WittCarryAtlas.Binomial.Transfer18 && lake env lean ../research/chapter18/formal5/Audit.lean)
```

The [directed spectra](research/chapter18/paths/README.md) replay
both all-length calculations and check 66 signed final words.
Run the [earlier-tie comparison](research/chapter18/nine/README.md#replay-and-extension)
for the original nine and 1,532 extended predictions, and the
[depth checks](research/chapter18/six/README.md#replay) for the
separate $189J>4d$ question. The [ten Lean checks](research/chapter18/formal5/README.md)
assume polynomial windows. The digit calculations and finite
traversals remain external.

### Cycle 4

Use the cycle-three prerequisites. From the root run

```bash
set -eo pipefail
dir=research/chapter18
bash "$dir/comparison/run.sh"
python3 -B "$dir/comparison/witness.py"
(cd "$dir/minimum" && ulimit -s 65520 && python3 -B safety.py | diff -u safety.txt - &&
  python3 -B classes.py | diff -u classes.txt - && python3 -B scan.py 7 | diff -u seven.txt -)
(cd lean && lake build WittCarryAtlas.Binomial.Scaled18 && lake env lean ../research/chapter18/formal4/Audit.lean)
```

Also run the [extended search](research/chapter18/next/README.md#directed-search-and-replay)
for 18 signed counterexamples. Add `--direct` to the comparison script
to check both final words for each of the 298 older representatives.
The [Python replay](research/chapter18/comparison/README.md#replay-and-scope)
checks the smaller counterexample pair and the larger precursor.
The [minimum investigation](research/chapter18/minimum/README.md) concerns
the earlier $189J>4d$ threshold. The [Lean audit](research/chapter18/formal4/README.md)
covers the coefficient test under polynomial hypotheses.

### Cycle 3

With Python 3.9+, C++17, GMP, assertions enabled and the
[Lean setup](lean/README.md), run from the repository root.

```bash
set -eo pipefail
dir=research/chapter18
(ulimit -s 65520 && python3 -B "$dir/depth/check.py") | diff -u "$dir/depth/expected.txt" -
bash "$dir/prefix/run.sh"
(cd lean && lake build WittCarryAtlas.Binomial.Next18 && lake env lean ../research/chapter18/formal3/Audit.lean)
```

See the [17-entrance replay](research/chapter18/collision/README.md#replay-and-contrasting-controls)
for the family and intermediate coefficients. The [depth test](research/chapter18/depth/README.md)
and [six-scale test](research/chapter18/prefix/README.md) share the
backward precision code. Add `--full` to the prefix script for a second
traversal of five scales. The full-row pilot at scale 12 was incomplete.
The projected calculation completed on all six scales. The [nine Lean
checks](research/chapter18/formal3/README.md) do not assume census coverage.

### Cycle 2

Run from the root with assertions enabled, Python 3.9+, C++17,
GMP development files and the [Lean setup](lean/README.md).

```sh
bash research/chapter18/screen/run.sh
(cd lean && lake build WittCarryAtlas.Binomial.Bound18 && lake env lean ../research/chapter18/formal2/Audit.lean)
```

The [screen](research/chapter18/screen/README.md) checks all 797,160
words through length twelve, then remeasures every hit. Allow a few
minutes. See the [family replay](research/chapter18/entrance/README.md#replay)
for the 48 scalar checks and 64 signed rows, and the
[fixed-pair audit](research/chapter18/spectra/README.md) for graph
reconstruction, reachability and all-length coverage. The six
[Lean checks](research/chapter18/formal2/README.md) assume polynomial
data. No word census is imported into Lean.

### Cycle 1

From the root with Python 3.9+, C++17 and GMP development files run

```sh
python3 -B research/chapter18/compare.py
```

This rebuilds both arithmetic tables in temporary storage, compares
all 22 signed controls, checks the seed by difference rows and tests
the opposite leading coefficients on the next two returns. See the
[cutoffs](research/chapter18/README.md#predicted-and-observed-contact).
The replay checks finite instances of the [return proof](research/chapter18/returns/README.md).

For [the substitution theorem](research/chapter18/formal/README.md)
use the pinned Lean toolchain and [mathlib setup](lean/README.md).

```sh
(cd lean && lake build WittCarryAtlas.Binomial.Arc18 && lake env lean ../research/chapter18/formal/Audit.lean)
```

## Chapter 17

### Cycle 6

Use the Cycle 2 scratch directory T with s8, s10 and s12. The script
reuses s14 or builds it in temporary storage. Use Python 3.10+, a
C++17 compiler with GMP development libraries and the pinned Lean
4.30.0 on PATH. Keep assertions enabled. Allow several minutes.

```bash
python3 -B research/chapter17/last/expansions.py "$T"
bash research/chapter17/cycle6.sh "$T"
```

The first check counts 2, 8, 32, 128 and 512 prefixes. The second
replays the digit rules, no-overlap check, six Lean axiom reports,
four late splits, projections and regenerated twenty-digit census.
See the [proof boundary](research/chapter17/formal6/README.md).

### Cycle 5

Use the Cycle 2 scratch directory T containing s12. The script reuses
s14 if present or generates it in a temporary directory. Use Python
3.10+, C++17 with GMP development libraries, and Lean 4.30.0 on PATH.
Leave assertions enabled and allow several minutes.

```bash
bash research/chapter17/cycle5.sh "$T"
```

This checks the six-digit derivation, signed bridge and fifth change,
replays the frozen forecast and full census, verifies the erasure
schedule and audits six Lean results. The generated pair ledgers
stay temporary. See [the comparison](research/chapter17/forecast/README.md).

### Cycle 4

Use the Cycle 2 scratch directory T with s8 and s12, a C++17 compiler,
Python 3.10+ and the pinned Lean 4.30.0 on PATH. Keep assertions enabled.

```bash
bash research/chapter17/cycle4.sh "$T"
```

This reruns the suffix prediction, the independent prefix exclusion,
the signed checks through the fourth differences and the eight Lean
axiom reports. The Lean module uses Std alone. See the [proof boundary](research/chapter17/formal4/README.md).

### Cycle 3

Run Cycle 1 and Cycle 2 below first and reuse their scratch directory
T. Keep assertions enabled. Cycle 3 also needs a C++17 compiler,
Python 3.10+, the pinned Lean 4.30.0 and several GB of free memory.
The optional second eighteen-digit scan takes a few minutes. It
uses the same seed arithmetic with a separate implementation and
different groups of positions. Omit FULL=1 for the quicker replay.

```bash
FULL=1 bash research/chapter17/cycle3.sh "$T"
bash research/chapter17/formal3/check.sh
```

The first command also checks the four finite rows used in the Lean
memory theorem. The second command compiles the two new modules with
warnings as errors and compares the axiom report.

### Cycle 2

Run the Cycle 1 full replay below first. Reuse its directory T, including
atlas12, witnesses.tsv and f6 through f14. Allow several minutes and
about 1 GB of memory. The Lean check uses the pinned Lean 4.30.0 with
Std alone. It compares the declared endpoint literals with the tracked
witness table and audits the two modules individually.

```bash
bash research/chapter17/localization/replay.sh "$T"
bash research/chapter17/formal/check.sh
```

### Cycle 1

[Three objects, one shadow](research/chapter17/README.md) · Cycle 1

Quick checks use Python 3.10+ and NumPy. Keep assertions enabled.
The projection and witness tables are inputs to the quick checks.

```bash
set -eo pipefail
D=research/chapter17
python3 "$D/geometry/check.py" | diff -u "$D/geometry/expected.txt" -
python3 "$D/protection/plane.py" | diff -u "$D/protection/plane.txt" -
python3 -B "$D/protection/quadratic.py"
```

The last line should report 4,320 candidates, 664,848 compatible
pairs and minimum cost 19. The full replay regenerates the tables
and checks the seed family through length fourteen. Use Bash, GNU
C++17, GMP, OpenMP, NumPy and an empty scratch directory with at
least 1 GB free. Allow several minutes. The quick quadratic search
above can be run separately from the full arithmetic replay.

```bash
T=$(mktemp -d)
bash research/chapter17/run.sh "$T"
```

## Chapter 16

### Two coefficient spaces

[The C16.55 continuation](research/chapter16/slots33/README.md)
uses Python 3.9 or later with assertions enabled. From the root
check the saved tables, witnesses, last insertion and length-69 seed.

~~~bash
set -eo pipefail
D=research/chapter16
S=$D/slots33
T=$(mktemp -d)
python3 -B "$S/extract.py" "$T" | diff -u "$S/extract.txt" -
python3 -B "$D/slotsreview/audit.py" "$T/12.txt" "$T/13.txt" | diff -u "$S/audit.txt" -
for name in panel lift nested mixed joint minors; do
  python3 -B "$S/$name.py" | diff -u "$S/$name.txt" -
done
D=research/chapter16/slotsreview
python3 -B "$D/test_audit.py"
python3 -B "$D/last.py" | diff -u "$D/last.txt" -
python3 -B "$D/audit.py" --prior | diff -u "$D/prior.txt" -
D=research/chapter16/odd33
for name in odd samples; do
  python3 -B "$D/$name.py" | diff -u "$D/$name.txt" -
done
~~~

Full regeneration with randomized product checks and independent
GMP samples takes about an hour on the original machine. Run
`bash research/chapter16/slots33/replay.sh` with macOS Accelerate,
Clang and Homebrew GMP. See the [arithmetic assumptions](research/chapter16/slots33/scan.md).
For the [formal results](research/chapter16/slotslean/README.md)
use `lake build WittCarryAtlas.Slots16` and
`lake env lean Audit16Slots.lean` from lean/.

### Opposite prefixes

[Rank that survives cancellation](research/chapter16/opposite32/README.md)
covers the [frozen](research/chapter16/opposite32/FREEZE.md) C16.55
experiment. From the root with Python 3.9 or later and assertions enabled,
replay the saved ranks, independent audit, recurrence seeds and odd rows.

~~~bash
set -eo pipefail
D=research/chapter16
T=$D/opposite32
R=$D/oppositereview
python3 -B "$T/verify.py" | diff -u "$T/results.txt" -
python3 -B "$R/check.py" "$T/10.txt" "$T/11.txt" | diff -u "$R/holdout.txt" -
python3 -B "$R/examples.py" | diff -u "$R/examples.txt" -
for name in slots pivot; do
  python3 -B "$D/oppositerecurrence/$name.py" | diff -u "$D/oppositerecurrence/$name.txt" -
done
python3 -B "$D/growth26/check.py" | diff -u "$D/growth26/results.txt" -
~~~

Regenerate all triples and exact spot checks on macOS with Accelerate,
Clang and Homebrew GMP using
`bash research/chapter16/opposite32/replay.sh`.
The full tables use randomized arithmetic checks. For the separate
[Lean audit](research/chapter16/oppositelean/README.md#verification)
use `lake build WittCarryAtlas.Survival16` followed by
`lake env lean Audit16Survival.lean` from lean/.

### Cycle thirty-one

From the root run the saved rank checks with Python 3.10+ and
assertions enabled. See the [cut replay](research/chapter16/cuts31/README.md#reproduction)
and [panel replay](research/chapter16/panel31/README.md#replay)
for the longer scans with randomized checks on FFT products.

```bash
set -eo pipefail
D=research/chapter16
python3 -B "$D/cuts31/verify.py" | diff -u <(tail -10 "$D/cuts31/results.txt") -
python3 -B "$D/panel31/panel.py" | diff -u "$D/panel31/results.txt" -
cd lean
lake build WittCarryAtlas.High16.OrdinaryUnique
lake env lean Audit16Descent31.lean
```

The [37 axiom reports](research/chapter16/descent31/README.md#verification)
cover the ordinary split, support, predecessor and uniqueness theorems.
Replay the [sixteen-digit census](research/chapter16/sixteen31/README.md#replay)
with atlas levels one through thirteen, C++17 and GMP. Keep its scratch
directory to run the [return checks](research/chapter16/returns31/README.md#cross-checks-and-replay),
including the 488 shorter controls. The census and insertion law use
written arguments with separate finite checks.

### Cycle thirty

Use Python 3.10+, C++17, GMP, Bash, assertions and the pinned Lean
environment. The [ordinary tests](research/chapter16/resonance30/README.md)
reuse the two prefix files from the Cycle 29 replay. The
[four-thirds entry tests](research/chapter16/fourths30/entries.md#finite-replay)
use the same atlas, the equal-pair survey and 5,792 direct ghost
calculations through exclusive cutoffs at most 11,664.

Run the [cubic-coordinate checks](research/chapter16/prefix30/README.md)
and [Lean audits](research/chapter16/thirdslean/README.md#verification)
from the root.

```bash
set -eo pipefail
D=research/chapter16/prefix30
for name in cubic controls; do
  python3 -B "$D/$name.py" | diff -u "$D/$name.txt" -
done
cd lean
lake build WittCarryAtlas.High16.ThirdsUnique WittCarryAtlas.High16.EntryRun
lake env lean Audit16Thirds.lean
lake env lean Audit16Entry.lean
```

The new and regression audits contain 35 and 49 reports respectively.
They cover the formal prefix comparisons and uniqueness theorem.
The Laurent series and auxiliary rank arguments are written research
results with separate finite computations.

### Cycle twenty-nine

Use Bash, Python 3.10+, C++17, GMP, pinned Lean dependencies and
assertions. Set compiler paths for GMP if needed. `A` contains
[atlas1 through atlas13](#cycle-twenty-six) and `B` contains
the [Cycle 28 tables](research/chapter16/balanced28/README.md).
Follow the [signed scan](research/chapter16/signed29/README.md)
for the coefficient tests, the [thirteen-digit minors](research/chapter16/recover29/README.md)
for the additional inputs and the [five-pivot search](research/chapter16/pivots29/README.md)
for the erasure result. Run the other checks from the repository root.

```bash
set -eo pipefail
D=research/chapter16
T=$(mktemp -d)
python3 -B "$D/pencil29/check.py" "$B" | diff -u "$D/pencil29/results.txt" -
python3 -B "$D/private29/check.py" | diff -u "$D/private29/results.txt" -
python3 -B "$D/expanded29/check.py" "$A/atlas13" | diff -u "$D/expanded29/results.txt" -
c++ -O3 -std=c++17 "$D/fifteen/measure.cpp" -lgmpxx -lgmp -o "$T/measure"
python3 -B "$D/expanded29/check.py" "$A/atlas13" "$T/measure" | diff -u "$D/expanded29/endpoints.txt" -
bash "$D/converse29/replay.sh" "$A" "$T" | diff -u "$D/converse29/results.txt" -
(cd lean && lake build WittCarryAtlas.High16.EntryRun && lake env lean Audit16Entry.lean)
```

The [49 Lean reports](research/chapter16/entrylean/README.md#verification)
cover the entry comparisons. The [converse census](research/chapter16/converse29/README.md)
uses written arguments and exact computations. The numeric scans
use randomized product checks unless compiled with `-DEXACT`.
Integration compared three triples with GMP as follows.

```bash
# F is the exact signed scanner and S the directory containing table13 and table14.
"$F" 13 3 0 3 12393 12396 > "$T/exact13"
sed -n '1p;4132p' "$S/table13" | cmp "$T/exact13" -
"$F" 14 2 0 3 > "$T/exact14"
head -1 "$S/table14" | cmp "$T/exact14" -
```

### Cycle twenty-eight

Use Bash with assertions enabled, Python 3.10+, C++17, GMP and the
pinned Lean environment. Use the [balanced suffix replay](research/chapter16/balanced28/README.md)
to check the central witnesses and see the arithmetic assumptions
for generating them. The [two-high search](research/chapter16/erasure28/README.md)
has separate shards. For the [precursor test](research/chapter16/precursor28/short.md#replay)
reuse the same atlas1 through atlas13 as [cycle twenty-six](#cycle-twenty-six).

From the root, with local GMP include and library paths set as needed,
check the [coupled cuts](research/chapter16/neighbors28/README.md),
[generated ranks and 36 endpoints](research/chapter16/descendants28/README.md)
and [38 axiom reports](research/chapter16/boundarylean/README.md#verification).

```bash
set -eo pipefail
D=research/chapter16
T=$(mktemp -d)
for x in neighbors28 descendants28; do
  python3 -B "$D/$x/check.py" | diff -u "$D/$x/results.txt" -
done
c++ -std=c++17 -O3 "$D/fifteen/measure.cpp" -lgmpxx -lgmp -o "$T/measure"
python3 -B "$D/descendants28/check.py" "$T/measure" | diff -u "$D/descendants28/endpoints.txt" -
(cd lean && lake build WittCarryAtlas.High16.Contract && lake env lean Audit16Boundary.lean)
```

The integration check also compares 12 rows at each new length
against GMP. Point `A` at the directory containing the generated
tables. The last six length-twelve rows straddle the start and end
of the additional prefix table. These checks sample the arithmetic
and leave the full deterministic replay optional.

```bash
set -eo pipefail
D=research/chapter16/balanced28
T=$(mktemp -d)
c++ -O3 -std=c++17 -DEXACT "$D/scan.cpp" -lgmpxx -lgmp -o "$T/exact"
"$T/exact" 11 25515 25518 39366 39369 39852 39855 59046 59049 > "$T/x11"
sed -n '25516,25518p;39367,39369p;39853,39855p;59047,59049p' "$A/table11" | cmp "$T/x11" -
"$T/exact" 12 12915 12918 78729 78732 78732 78735 176658 176661 > "$T/x12"
{
  sed -n '12916,12918p;78730,78732p' "$A/table12"
  head -3 "$A/extra12"
  tail -3 "$A/extra12"
} | cmp "$T/x12" -
```

### Cycle twenty-seven

Use Bash with assertions enabled and the same prerequisites as cycle
twenty-six. The [suffix replay](research/chapter16/suffix27/README.md#checks)
generates table5 through table10 and checks the determinant and the
71 types. The [two erasure searches](research/chapter16/erasure27/README.md#replay)
use a separate five-digit input and four shards each. Both run
independently of the length-fifteen calculation.

For the following checks set T to the directory with atlas1 through
atlas13 from [cycle twenty-six](#cycle-twenty-six). The [endpoint
replay](research/chapter16/fifteen/README.md#replay) compares the
full ledger as well as the short-window counts. The [nine-normal
certificate](research/chapter16/polygon27/README.md) uses only the
Python standard library. The [Lean audit](research/chapter16/cutoffslean/README.md#replay)
prints 27 axiom reports.

```bash
set -eo pipefail
D=research/chapter16
python3 -B "$D/polygon27/check.py" | diff -u "$D/polygon27/results.txt" -
JOBS=4 bash "$D/fifteen/replay.sh" "$T"
(cd lean && lake build WittCarryAtlas.High16.ShortDefect && lake env lean Audit16Cutoffs.lean)
```

### Cycle twenty-six

From the repository root use Bash, Python 3.10+, C++17, GMP and the
pinned Lean environment. Keep assertions enabled and set the GMP
include and library paths if necessary. The [rank](research/chapter16/growth26/README.md),
[polygon](research/chapter16/polygon26/README.md) and
[erasure](research/chapter16/erasure26/README.md) checks can run
without the full census.

```bash
set -eo pipefail
D=research/chapter16
T=$(mktemp -d)
for x in growth26 polygon26; do
  python3 -B "$D/$x/check.py" | diff -u "$D/$x/results.txt" -
done
R=research/audits/chapters15-17
bash "$R/flag.sh"
python3 -B "$R/hexagon.py" --rows > "$T/rows"
c++ -std=c++17 -O3 "$D/erasure26/six.cpp" -o "$T/six"
for i in 0 1 2 3; do "$T/six" "$i" 4 < "$T/rows"; done | diff -u "$D/erasure26/results.txt" -
(cd lean && lake build WittCarryAtlas.High16.WordTree && lake env lean Audit16Windows.lean)
```

Generate all tables once, or reuse complete atlas1 through atlas13
in T. The largest table has 1,594,323 rows. Add `-fopenmp` to the
first compile when supported to speed up the traversal.

```bash
set -eo pipefail
D=research/chapter16
T=$(mktemp -d)
c++ -O3 -std=c++17 "$D/ancestry/scan.cpp" -lgmpxx -lgmp -o "$T/scan"
for n in {1..13}; do "$T/scan" "$n" > "$T/atlas$n"; done
bash "$D/census13/replay.sh" "$T" | diff -u "$D/census13/results.txt" -
```

### Cycle twenty-five

Use Bash and the same prerequisites and atlas tables T as cycle twenty-four below.
The last script uses the root classifications checked in these two cycles.

```bash
set -eo pipefail
D=research/chapter16
export OMP_NUM_THREADS=6
(cd lean && lake build WittCarryAtlas.High16.Transfer)
for x in highroot roots12 roots; do
  python3 "$D/$x/check.py" "$T" | diff -u "$D/$x/results.txt" -
done
```


### Cycle twenty-four

From the root use Bash, NumPy, Python 3.10+, g++, OpenMP and GMP.
The mirror scan and extended exchange replay can take several minutes.

```bash
set -eo pipefail
D=research/chapter16
V=$D/balance
T=$(mktemp -d)
export OMP_NUM_THREADS=4
(cd lean && lake build WittCarryAtlas.Companion16.Depth WittCarryAtlas.Companion16.Tree)
g++ -O3 -std=c++17 -fopenmp "$D/ancestry/scan.cpp" -lgmpxx -lgmp -o "$T/scan"
for n in {1..12}; do "$T/scan" "$n" > "$T/atlas$n"; done
python3 "$D/exchange7/check.py" "$T" | diff -u "$D/exchange7/results.txt" -
python3 "$D/exchange7/check.py" "$T" 8 | diff -u "$D/exchange7/extended.txt" -
python3 "$D/mirror7/check.py" "$T" | diff -u "$D/mirror7/results.txt" -
python3 "$V/jets.py" "$T" | diff -u "$V/jets.txt" -
python3 "$V/last.py" "$T" | diff -u "$V/last.txt" -
```


### Cycle twenty-three

From the root with Bash, NumPy, Python 3.10+, g++, OpenMP and GMP.
Reuse the preceding cycle's atlas1 through atlas12 as T, or regenerate them below.

```bash
set -eo pipefail
D=research/chapter16
V=$D/origin
T=$(mktemp -d)
export OMP_NUM_THREADS=4
(cd lean && lake build WittCarryAtlas.Descent16.Forward)
g++ -O3 -std=c++17 -fopenmp "$D/ancestry/scan.cpp" -lgmpxx -lgmp -o "$T/scan"
for n in {1..12}; do "$T/scan" "$n" > "$T/atlas$n"; done
python3 "$D/backward/check.py" "$T" | diff -u "$D/backward/results.txt" -
python3 "$D/backward/seeds.py"
python3 "$D/converse/check.py" "$T" | diff -u "$D/converse/results.txt" -
for x in companion filter; do python3 "$V/$x.py" "$T" | diff -u "$V/$x.txt" -; done
python3 "$V/coefficient.py" "$T" | diff -u "$V/coeff.txt" -
python3 "$V/measure.py" "$T" | diff -u "$V/ranks.txt" -
python3 "$V/control.py" "$T" "$T/input" | diff -u "$V/controls.txt" -
g++ -O3 -std=c++17 -fopenmp "$V/exclude.cpp" -o "$T/exclude"
"$T/exclude" < "$T/input" | grep -Fx 'four-degree flag separators 0'
```


### Cycle twenty-two

Use Bash, Python 3.10+, NumPy, SymPy, OpenMP, GMP and GNU C++17.
Allow several minutes for rows and exact searches. Leave assertions enabled.

```bash
set -eo pipefail
D=research/chapter16
G=$D/guard
T=$(mktemp -d)
export OMP_NUM_THREADS=4
(cd lean && lake build WittCarryAtlas.Protect16.Repair)
g++ -O3 -std=c++17 -fopenmp "$D/ancestry/scan.cpp" -lgmpxx -lgmp -o "$T/scan"
for n in {1..12}; do "$T/scan" "$n" > "$T/atlas$n"; done
python3 "$G/generate.py" > "$T/w22"
g++ -O3 -std=c++17 "$G/search.cpp" -o "$T/search"
python3 "$G/run.py" "$T" "$T/search" | diff -u "$G/results.txt" -
python3 "$G/verify.py" "$T" "$G/results.txt" | diff -u "$G/expected.txt" -
python3 "$G/geometry.py" "$T" | diff -u "$G/geometry.txt" -
python3 "$G/small.py" "$T" "$T/search" | diff -u "$G/direct.txt" -
python3 "$D/twelve/check.py" "$T/atlas12" | diff -u "$D/twelve/results.txt" -
python3 "$D/revisit/check.py" "$T" | diff -u "$D/revisit/results.txt" -
python3 exploration/block_identity.py
for x in early signs; do python3 "$G/$x.py" "$T" | diff -u "$G/$x.txt" -; done
g++ -O3 -std=c++17 exploration/centers.cpp -o "$T/centers"
"$T/centers" 26 | diff -u exploration/centers.txt -
g++ -O3 -std=c++17 exploration/index_search.cpp -o "$T/old"
"$T/old" 16 | python3 exploration/centers_check.py
```


### Cycle twenty-one

From the root use Bash, Python 3.10+, NumPy, g++, OpenMP and GMP.

```bash
set -eo pipefail
D=research/chapter16
T=$(mktemp -d)
export OMP_NUM_THREADS=4
(cd lean && lake build WittCarryAtlas.Fiber16.Labels)
g++ -O3 -std=c++17 -fopenmp "$D/ancestry/scan.cpp" -lgmpxx -lgmp -o "$T/scan"
for n in {1..11}; do "$T/scan" "$n" > "$T/atlas$n"; done
python3 "$D/forecast/check.py" "$T/atlas11" | diff -u "$D/forecast/results.txt" -
python3 "$D/survival/check.py" "$T" | diff -u "$D/survival/results.txt" -
python3 "$D/loss/census.py" "$T" | diff -u "$D/loss/results.txt" -
python3 "$D/loss/independent.py" "$T"
python3 "$D/loss/polygon.py" | diff -u "$D/loss/polygon.txt" -
```


### Cycle twenty

From the root use Bash, Python 3.10+, NumPy, g++ and GMP.
CENSUS is the directory of cycle-six atlas1 through atlas10.

```bash
set -eo pipefail
D=research/chapter16
(cd lean && lake build WittCarryAtlas.Project16.Schedule)
python3 "$D/window/check.py" | diff -u "$D/window/results.txt" -
python3 "$D/truncate/check.py" "$CENSUS" | diff -u "$D/truncate/results.txt" -
(
  cd "$D/compress"
  python3 audit.py | diff -u cuts.txt -
  python3 geometry.py | diff -u planes.txt -
  python3 single.py | diff -u single.txt -
  python3 six.py | diff -u verified.txt -
)
```


### Cycle nineteen

Run from the root with assertions, Bash, Python 3.10+, NumPy, g++ and
GMP. CENSUS points to the cycle-six atlas1 through atlas13. Reserve
space for binary matrices through 13 bits. The independent eleven-bit
ghost calculation and the exchange replay can take several minutes.

```bash
set -eo pipefail
D=research/chapter16
T=$(mktemp -d)
(cd lean && lake build WittCarryAtlas.Stairs16.Witt)
python3 "$D/equality/check.py" "$CENSUS"
g++ -O3 -std=c++17 "$D/nested/rows.cpp" -lgmp -o "$T/rows"
g++ -O3 -march=native -shared -fPIC "$D/nested/gap.cpp" -o "$T/gap.so"
for m in {4..13}; do "$T/rows" "$m" "" > "$T/matrix$m"; done
python3 "$D/nested/check.py" "$T/rows" "$T/gap.so" 13 "$T/matrix" | diff -u "$D/nested/results.txt" -
(
 cd "$D/order"
 g++ -O3 -march=native -std=c++17 lengths.cpp -o "$T/lengths"
 for m in 11 12 13; do "$T/lengths" "$m" < "$T/matrix$m"; done | diff -u levels.txt -
 python3 generate.py "$T/ghost"
 python3 check.py "$T/ghost" | diff -u results.txt -
 python3 four.py | diff -u four.txt -
 python3 chain.py "$T"
 g++ -O3 -std=c++17 search.cpp -o "$T/search"
 for m in 4 5 6; do "$T/search" 4 < "$T/$m"; done | diff -u chains.txt -
)
(
 cd "$D/matched"
 python3 windows.py | diff -u windows.txt -
 python3 baseline.py | diff -u results.txt -
 python3 replace.py | diff -u replace.txt -
 python3 trade.py 5 | diff -u final.txt -
)
```

The order tables count distance in results.txt and erasures in
levels.txt. The integration check matched the two independent tables
on all eleven-bit coefficients and all sixteen budget levels.


### Cycle eighteen

Use Bash from the repository root with Python 3.10+, NumPy, SciPy,
GMP, g++ and assertions enabled. CENSUS holds the cycle-six atlas1
through atlas13. The binary tables through 15 and the seven-digit
ternary reference comparison can take several minutes.

```bash
set -eo pipefail
D=research/chapter16
T=$(mktemp -d)
(cd lean && lake build WittCarryAtlas.Bit16.Site)
python3 "$D/multipliers/check.py" "$CENSUS" | diff -u "$D/multipliers/results.txt" -
g++ -std=c++17 -O3 "$D/binarycuts/pivots.cpp" -lgmp -o "$T/binp"
python3 "$D/binarycuts/check.py" "$T/binp" 15 | diff -u "$D/binarycuts/results.txt" -
(
 cd "$D/distance"
 python3 witness.py | diff -u witnesses.txt -
 OPENBLAS_NUM_THREADS=1 python3 bound.py
 python3 sites.py | diff -u sites.txt -
 python3 frontier.py 10 | diff -u frontier.txt -
 python3 flag.py | diff -u flag.txt -
)
(
 cd "$D/alternative"
 python3 atlas_wire.py --digits 1 2 3 4 5 6 7 --dense-through 4 --repo-ranks ../ranks.py --out "$T/replay"
 python3 verify_tables.py "$T/replay"
 python3 slopes.py --results "$T/replay" | diff -u slopes.txt -
 python3 closure.py "$T/replay" | diff -u closure.txt -
)
```

For the exclusions the LP search order can vary, but all terminal
pruning uses integer comparisons. Integration used the generated binary
tables for the rank checks through 15, including the final-digit shortcut
at 14 and 15. The ternary factored enumeration regenerated all seven
CSV tables and audits. The side report's additional unpeeled run is
separate. The reference source hash in compare.py accounts for the
repository file having one fewer trailing newline than the supplied copy.


### Cycle seventeen

Use U from cycle fifteen for the lexicographic ternary tables.
Run in Bash with Python 3.10+ and assertions enabled. The last two
commands regenerate the panels using g++, OpenMP and GMP.

```bash
set -eo pipefail
D=research/chapter16
(cd lean && lake build WittCarryAtlas.Mixed16.Placement)
python3 "$D/capacity/check.py" 10 | diff -u "$D/capacity/results.txt" -
python3 "$D/repair/check.py" "$U/table14-" | diff -u "$D/repair/results.txt" -
(
 cd "$D/returns"
 sha256sum -c frozen.sha256
 python3 forecast.py | diff -u frozen.txt -
 python3 extra.py | diff -u extra-frozen.txt -
 python3 score.py | diff -u results.txt -
 python3 affine.py | diff -u affine.txt -
 python3 measure.py | diff -u panel.txt -
 python3 measure.py --extra | diff -u extra-panel.txt -
)
```

The capacity test regenerates the binary tables, compares against
integral rows through seven bits and checks both scheduled bases,
all distances of maximal sets, and threshold witnesses. The Lean
placement theorem assumes rank data from cycle sixteen.


### Cycle sixteen

Use the cycle-six census directory as CENSUS and the cycle-fifteen
directory U containing table14-3 through table14-10. Use Bash, Python
3.10+ with NumPy and assertions enabled, GNU C++17, GMP and OpenMP.
Run from the repository root. The full binary enumeration can take
several minutes. The two eight-set exclusions can run independently.

```bash
set -eo pipefail
D=research/chapter16
(cd lean && lake build WittCarryAtlas.EarlySite16.Caps)
python3 "$D/link/check.py" "$U/table14-7" "$CENSUS/atlas7" | diff -u "$D/link/results.txt" -
for d in defect three; do
  python3 "$D/$d/check.py" "$U/table14-" | diff -u "$D/$d/results.txt" -
done
python3 "$D/zerocost/census.py" "$CENSUS" | diff -u "$D/zerocost/costs.txt" -
(cd "$D/zerocost" && sha256sum -c forecast.sha256 &&
 python3 freeze.py | diff -u forecast-20261225.txt - &&
 python3 score.py | diff -u scores.txt - &&
 python3 measure.py | diff -u orders.txt -)
B=$(mktemp -d)
cp -R research/chapter15/sixbit "$B/"
(cd "$B/sixbit" && python3 geometry.py | diff -u geometry.txt - &&
 sh exclude/check.sh && sh run.sh)
```

Cycle sixteen replay matched both eight-set exclusions and the first
package's complete nine-set certificate. The second package's supplied
nine-set list matched after sorting. Its nine-set search was not rerun.
The two packages verified their respective schedules. The repository
retains one full census implementation, both eight-set exclusions and
one set of schedules. The formal proofs cover the two-block cut bounds.

### Cycle fifteen

Use Python 3.10+, NumPy and the lexicographic digit tables generated
under cycle fourteen. Keep T set to that directory with table3 through
table10. The raw product script expects the filenames table14-3 through
table14-10, so use temporary links. The sweep uses eight workers.
Run in Bash from the repository root with assertions enabled.

```bash
set -eo pipefail
D=research/chapter16
L="$D/layout"
U=$(mktemp -d)
export OPENBLAS_NUM_THREADS=1
for n in {3..10}; do ln -s "$(realpath "$T/table$n")" "$U/table14-$n"; done
python3 "$D/late/check.py" "$U/table14-" | diff -u "$D/late/results.txt" -
python3 "$D/product/check.py" "$U" | diff -u "$D/product/results.txt" -
python3 "$L/layout.py" "$T"/table{3..10} | diff -u "$L/profiles.txt" -
python3 "$L/verify.py" "$T/table10"
printf '%s\n' {0..7} | xargs -P8 -n1 sh -c 'python3 "$1/sweep.py" "$2/table10" "$4" 8 > "$3/part$4"' _ "$L" "$T" "$U"
cat "$U"/part* > "$U/splits"
python3 "$L/report.py" "$U/splits" | diff -u "$L/report.txt" -
(cd lean && lake build WittCarryAtlas.Neighbors16.Deficit)
```

The sweep reports left label, three rank products (right endpoint,
left endpoint, opposite ends), best colocated product and site, best
separated product and both sites. The check of the four ten-digit
profiles uses block matrices and separate elimination. The three
Neighbors16 modules compiled. All twelve public theorems used only
propext, Classical.choice and Quot.sound among their axioms.

### Cycle fourteen

From the repository root use Bash, Python 3.10+, g++ and GMP with
assertions enabled. The length-ten table can take several minutes.
The nine jobs split on the first two digits. Concatenate them in
lexicographic order.

```bash
set -eo pipefail
D=research/chapter16
T=$(mktemp -d)
(cd lean && lake build WittCarryAtlas.Propagate16.Adjacent)
python3 "$D/independence14/check.py"
g++ -std=c++17 -O3 "$D/primes/rows.cpp" -lgmpxx -lgmp -o "$T/prime"
python3 "$D/primes/check.py" "$T/prime" | diff -u "$D/primes/results.txt" -
python3 "$D/primes/early.py"
python3 "$D/primes/dense.py"
python3 "$D/central/control.py"
g++ -std=c++17 -O3 "$D/high/high.cpp" -lgmp -o "$T/high"
for n in {3..9}; do "$T/high" "$n" > "$T/table$n"; done
printf '%s\n' {0,1,2}{0,1,2} | xargs -P9 -n1 sh -c '"$1/high" 10 "$2" > "$1/part$2"' _ "$T"
cat "$T"/part{0,1,2}{0,1,2} > "$T/table10"
python3 "$D/central/central.py" "$T"/table{3..10} | diff -u "$D/central/witnesses.txt" -
```

The four Propagate16 modules compiled in order Left, Keys, Right,
Adjacent. All eleven public theorem axiom checks gave only propext,
Classical.choice and Quot.sound. The [central certificates](research/chapter16/central/README.md)
are finite checks. The [cost criterion](research/chapter16/central/limit.md)
is a written proof.

### Cycle thirteen

Python 3.10+, g++ with GMP and OpenMP, assertions enabled.
The high and full traversals can take several minutes. Run from
the repository root in Bash.

```bash
set -eo pipefail
D=research/chapter16
T=$(mktemp -d)
(cd lean && lake build WittCarryAtlas.Probes16.Rank)
g++ -O3 -std=c++17 "$D/high/high.cpp" -lgmp -o "$T/high"
python3 "$D/high/check.py" "$T/high" 9 | diff -u "$D/high/results.txt" -
python3 "$D/structure/replay.py"
for name in second sixth; do
    g++ -std=c++17 -O3 "$D/structure/$name.cpp" -lgmpxx -lgmp -o "$T/$name"
done
"$T/second" > "$T/basis"
"$T/sixth" < "$T/basis"
python3 "$D/middle/tail.py" | diff -u "$D/middle/tail.txt" -
g++ -O3 -std=c++17 -fopenmp "$D/middle/full.cpp" -lgmp -o "$T/full"
for n in 3 4 5 6 7 8 9; do
    OMP_NUM_THREADS=6 "$T/full" "$n" > "$T/table$n"
    python3 "$D/middle/check.py" "$T/table$n"
done
```

The second-cut certificate passes its echelon basis to the sixth-probe
check, which prints rank 9. The [dense coefficient certificate](research/chapter16/middle/README.md)
checks the polynomial shift and compares against direct tables. The
two numerical traversals share the GMP power routine and use separate
rank eliminations. In WittCarryAtlas.Probes16 the five declarations
difference, span_bound, upper, ternary and output use only propext,
Classical.choice and Quot.sound.

### Cycle twelve

Use Python 3.10+, assertions enabled, g++ with GMP and OpenMP and
the cycle-six atlas1 through atlas13 files under CENSUS. From the
repository root run the following in Bash. The direct traversal and
retry can each take several minutes.

```bash
set -eo pipefail
D=research/chapter16
P="$D/panel"
T=$(mktemp -d)
python3 "$D/cost/cuts.py" "$CENSUS" | diff -u "$D/cost/results.txt" -
python3 "$D/cost/probes.py" | diff -u "$D/cost/probes.txt" -
python3 "$D/zero/check.py" "$CENSUS" | diff -u "$D/zero/out.txt" -
python3 "$D/deep/check.py"
(cd lean && lake build WittCarryAtlas.Sign16.Parity)
sed -n '/^P cube/,/^int main()/{ /^int main()/!p; }' "$D/unitstates/replay.cpp" | diff -u "$P/pair.inc" -
g++ -std=c++17 -O3 "$P/six.cpp" -lgmp -o "$T/six"
python3 "$P/roots.py" "$CENSUS" | "$T/six" | python3 "$P/freeze.py" | diff -u "$P/frozen.txt" -
python3 "$P/score.py" "$P/orders.txt" | diff -u "$P/results.txt" -
python3 "$P/retry.py" | diff -u "$P/retry.txt" -
sed -e 's/23/19/g' -e 's/592000/120000/g' -e 's/<=25/<=21/g' "$D/states/direct.cpp" > "$T/direct.cpp"
g++ -O3 -std=c++17 -fopenmp "$T/direct.cpp" -lgmp -o "$T/direct"
python3 "$P/targets.py" | OMP_NUM_THREADS=7 "$T/direct" > "$T/raw"
LC_ALL=C sort "$T/raw" | diff -u "$P/orders.txt" -
```

Both Sign16 modules compiled. Axiom inspection of all 14 public
theorems returned only propext, Classical.choice and Quot.sound.
The [sign rule](research/chapter16/sign/README.md) is unconditional
for zero-free words. The [wire calculations](research/chapter16/cost/README.md)
and [reset conditions](research/chapter16/zero/README.md) are written
arguments.

### Cycle eleven

Use the cycle-six census directory as CENSUS (atlas1 through atlas13),
Python 3.10+, g++ with GMP and OpenMP, and assertions enabled.
The final traversal is expensive. The archived rows allow scoring alone.

```sh
D=research/chapter16
S="$D/states"
T=$(mktemp -d)
python3 "$D/partition/partition.py" "$CENSUS" | diff -u "$D/partition/results.txt" -
python3 "$S/bench.py" "$CENSUS" | diff -u "$S/results.txt" -
python3 "$S/refine.py" "$CENSUS" | diff -u "$S/refined.txt" -
python3 "$S/wide.py" "$CENSUS" | diff -u "$S/adaptive.txt" -
g++ -O3 -std=c++17 "$D/unitstates/replay.cpp" -lgmp -o "$T/unit"
python3 "$D/unitstates/check.py" "$CENSUS" "$T/unit"
python3 "$S/check23.py" "$S/orders23.txt" | diff -u "$S/summary23.txt" -
(cd lean && lake build WittCarryAtlas.Shared16.Word)
g++ -O3 -std=c++17 -fopenmp "$S/direct.cpp" -lgmp -o "$T/direct"
python3 "$S/targets.py" | OMP_NUM_THREADS=7 "$T/direct" > "$T/out"
LC_ALL=C sort "$T/out" | diff -u "$S/orders23.txt" -
```

The [Lean declarations](research/chapter16/shared/README.md) checked
for axioms are M_order, Seed.flip, delays, ties and triple in
WittCarryAtlas.Shared16. Only propext, Classical.choice and Quot.sound
occurred.

### Cycle ten

Use Python 3.10+, g++ with GMP and assertions enabled. Set CENSUS
to the cycle-six directory through length 13. The four length-21
traversals in the direct test are computationally expensive.

```sh
D=research/chapter16
F="$D/filter"
T=$(mktemp -d)
python3 "$D/triplet/check.py"
g++ -O3 -std=c++17 "$D/contrast/contrast.cpp" -lgmp -o "$T/contrast"
python3 "$D/contrast/check.py" "$T/contrast" "$CENSUS"
g++ -O3 -std=c++17 "$F/indicator.cpp" -lgmp -o "$T/indicator"
python3 "$F/forecast.py" "$T/indicator" 13 17 19 > "$T/old"
diff -u "$F/training.txt" "$T/old"
python3 "$F/forecast.py" "$T/indicator" 21 > "$T/forecasts"
diff -u "$F/frozen21.txt" "$T/forecasts"
g++ -O3 -std=c++17 "$F/direct.cpp" -lgmp -o "$T/direct"
python3 "$D/cover/sample.py" "$T/direct" "$T/forecasts" > "$T/rows"
python3 "$F/verify.py" "$T/rows"
g++ -O3 -std=c++17 "$F/contact.cpp" -lgmp -o "$T/contact"
python3 "$F/early.py" "$T/contact" > "$T/early"
diff -u "$F/early.txt" "$T/early"
python3 "$F/gate.py" "$T/contact" > "$T/gate"
diff -u "$F/gate.txt" "$T/gate"
(cd lean && lake build WittCarryAtlas.Boundary16.Word)
```

The [boundary formalization](research/chapter16/boundary/README.md)
lists eight axiom checks. The [state filter](research/chapter16/filter/README.md)
and [three-to-one proof](research/chapter16/triplet/README.md) are
separate written arguments. The length-23 readings are forecasts only.

### Cycle nine

Use Python 3.10+, g++ with GMP and assertions enabled. Set CENSUS to
the cycle-six atlas1 through atlas13 directory. The three paired
traversals are the expensive steps. Each uses at most seven workers.

```sh
D=research/chapter16
C="$D/cover"
T=$(mktemp -d)
python3 "$D/unpaired/check.py" "$CENSUS" > "$T/unpaired"
diff -u "$D/unpaired/results.txt" "$T/unpaired"
python3 "$D/resets/check.py"
python3 "$C/forecast.py" > "$T/list"
diff -u "$C/frozen.txt" "$T/list"
g++ -O3 -std=c++17 "$C/paths.cpp" -lgmp -o "$T/paths"
python3 "$C/sample.py" "$T/paths" "$T/list" > "$T/rows"
python3 "$C/score.py" "$T/rows" > "$T/results"
diff -u "$C/results.txt" "$T/results"
awk '$3=="first" {print $1}' "$T/results" > "$T/hits"
g++ -O3 -std=c++17 -DCERT "$C/paths.cpp" -lgmp -o "$T/cert"
python3 "$C/sample.py" "$T/cert" "$T/hits" > "$T/polys"
python3 "$C/families.py" "$CENSUS" "$T/rows" "$T/polys" > "$T/families"
diff -u "$C/familycheck.txt" "$T/families"
awk '$2=="outside" {print $1}' "$T/families" > "$T/shortlist"
g++ -O3 -std=c++17 "$C/short.cpp" -lgmp -o "$T/short"
{ cat "$T/shortlist"; tr 12 21 < "$T/shortlist"; } | "$T/short" > "$T/s"
diff -u "$C/short.txt" "$T/s"
python3 "$C/shortcheck.py" "$CENSUS" "$T/rows" "$T/s"
python3 "$C/transfer.py" > "$T/extra"
diff -u "$C/extra19.txt" "$T/extra"
g++ -O3 -std=c++17 "$C/deep.cpp" -lgmp -o "$T/deep"
python3 "$C/sample.py" "$T/deep" "$T/extra" > "$T/deeprows"
python3 "$C/check19.py" "$T/deeprows" > "$T/r19"
diff -u "$C/checked19.txt" "$T/r19"
(cd lean && lake build WittCarryAtlas.Binary16.Count)
```

The [binary result](research/chapter16/binary/README.md) includes
nine axiom checks. The [automata and seed tests](research/chapter16/cover/README.md)
use separate written arguments.

### Cycle eight

Use the cycle-six atlas1 through atlas13 files in $CENSUS, C++17,
GMP and Python 3.10+ with assertions enabled.

```sh
D=research/chapter16
B="$D/tree"
T=$(mktemp -d)
c++ -O3 -std=c++17 "$D/origins/samples.cpp" -lgmp -o "$T/samples"
python3 "$B/branches.py" > "$T/predictions.txt"
cp "$B/predictions.sha256" "$T/"
(cd "$T" && sha256sum -c predictions.sha256)
python3 "$B/collect.py" "$T/samples" > "$T/measurements"
python3 "$B/score.py" "$T/measurements" > "$T/results"
diff -u "$B/results.txt" "$T/results"
python3 "$B/binary.py" "$CENSUS" > "$T/binary"
diff -u "$B/binary17.txt" "$T/binary"
python3 "$B/binary.py" "$CENSUS" "$T/samples"
python3 "$B/build.py" "$CENSUS" "$T/measurements" "$T/Witt-Branch-Atlas.html"
python3 "$D/language/check.py" "$CENSUS"
python3 "$D/language/cover.py"
python3 "$B/compare.py" "$T/samples" > "$T/tested"
diff -u "$B/tested.txt" "$T/tested"
python3 "$D/forks/symbolic.py"
c++ -O3 -std=c++17 "$D/horizon/path.cpp" -lgmp -o "$T/path"
python3 "$D/forks/direct.py" "$T/path"
(cd lean && lake build WittCarryAtlas.First16.Horizon)
```

See [First16](research/chapter16/first/README.md) for nine axiom
checks. The [branch experiments](research/chapter16/tree/README.md)
and [unit fork](research/chapter16/forks/README.md) are separate
from this conditional Lean result.

### Cycle seven

Use Python 3.10+, C++17, GMP and assertions. The path replay at 21
digits is the expensive step. It only traverses the specified paths.
The two forecasts at 21 were recorded after the 19-digit check.

```sh
D=research/chapter16
H="$D/horizon"
T=$(mktemp -d)
python3 "$H/seeds.py"
python3 "$H/forecast.py" > "$T/forecasts"
diff -u "$H/forecasts.txt" "$T/forecasts"
c++ -O3 -std=c++17 "$H/path.cpp" -lgmpxx -lgmp -o "$T/path"
python3 "$H/verify.py" "$T" "$T/path" > "$T/actual"
cat "$H/forecasts.txt" "$H/extra.txt" | sort > "$T/expected"
sort "$T/actual" > "$T/sorted"
diff -u "$T/expected" "$T/sorted"
python3 "$D/sixgaps/check.py" > "$T/gaps"
diff -u "$D/sixgaps/results.txt" "$T/gaps"
c++ -O3 -std=c++17 "$D/early/early.cpp" -lgmp -o "$T/early"
for n in 4 5 6 7 8 9 10 11 12; do "$T/early" "$n" > "$T/p$n"; done
python3 "$D/early/check.py" "$T" > "$T/results"
diff -u "$D/early/results.txt" "$T/results"
(cd lean && lake build WittCarryAtlas.Residue16.Bridge)
```

See [the residue proof](research/chapter16/residue/README.md) for the
seven axiom checks. [Horizon](research/chapter16/horizon/README.md)
and [gap counting](research/chapter16/sixgaps/README.md) are written
arguments with finite seed checks.

### Cycle six

From the repository root use Python 3.10+, C++17, GMP, OpenMP and
assertions. Use the cycle-five census or regenerate it as below. The
13-digit scan is the expensive step. Keep it separate from prediction.

```sh
D=research/chapter16
F="$D/predict"
T=$(mktemp -d)
c++ -O3 -std=c++17 -fopenmp "$D/ancestry/scan.cpp" -lgmpxx -lgmp -o "$T/scan"
c++ -O3 -std=c++17 "$F/jets.cpp" -lgmp -o "$T/jets"
c++ -O3 -std=c++17 "$D/origins/samples.cpp" -lgmp -o "$T/samples"
for n in $(seq 1 11); do "$T/scan" "$n" > "$T/atlas$n"; done
python3 "$F/candidates.py" "$T" "$T/jets" 11 > "$T/alerts"
python3 "$F/forecast.py" "$T" "$T/alerts" > "$T/pred"
diff -u "$F/predictions.txt" "$T/pred"
python3 "$F/prospect.py" "$T/samples" "$T/jets" > "$T/p15"
diff -u "$F/length15.txt" "$T/p15"
python3 "$F/verify15.py" "$T/samples"
for n in 12 13; do "$T/scan" "$n" > "$T/atlas$n"; done
python3 "$F/score.py" "$T" > "$T/score"
diff -u "$F/results.txt" "$T/score"
python3 "$F/controls.py" "$T"
python3 "$F/lineage.py"
python3 "$F/newfamily.py" "$T" > "$T/family15"
diff -u "$F/family15.txt" "$T/family15"
python3 "$F/newfamily.py" "$T" "$T/samples"
python3 "$D/amplify/check.py"
c++ -O3 -std=c++17 "$D/latent/prefix.cpp" -lgmp -o "$T/prefix"
for n in 6 8 10 11; do "$T/prefix" "$n" > "$T/p$n"; done
python3 "$D/latent/check.py" "$T" "$T"
(cd lean && lake build WittCarryAtlas.Precision16.Shift)
```

See [precision](research/chapter16/precision/README.md) for the thirteen
axiom checks and the remaining assumption. [Forecasting](research/chapter16/predict/README.md)
separates finite tests from sufficient conditions.

### Cycle five

Use Python 3.10+, C++17 with GMP development headers, and assertions on.
OpenMP is optional. Run from the repository root.

```sh
D=research/chapter16
A="$D/ancestry"
T=$(mktemp -d)
c++ -O3 -std=c++17 -fopenmp "$A/scan.cpp" -lgmpxx -lgmp -o "$T/scan"
c++ -O3 -std=c++17 "$D/origins/samples.cpp" -lgmp -o "$T/samples"
for n in $(seq 1 12); do "$T/scan" "$n" > "$T/atlas$n"; done
python3 "$A/summarize.py" "$T" 12 > "$T/results"
python3 "$A/controls.py" "$T" > "$T/controls"
python3 "$A/padding.py" "$T" "$T/samples" > "$T/padding"
python3 "$A/cause.py" > "$T/cause"
for f in results controls padding cause; do diff -u "$A/$f.txt" "$T/$f"; done
python3 "$D/origins/verify.py" "$T/samples" --survey
python3 "$D/offset/check.py"
(cd lean && lake build WittCarryAtlas.Transport.Path && lake env lean Audit16Origin.lean)
```

The scanner prints length, precision and unresolved count to stderr.
The offset replay uses cached edge sets at lengths eight and nine, checked
independently by controls.py. Six Lean axiom inspections reported only
propext, Classical.choice and Quot.sound. The build covers the new modules
and their imports.

### Cycle four

```sh
D=research/chapter16
T=$(mktemp -d)
python3 "$D/transfer/check.py" > "$T/transfer"
diff -u "$D/transfer/results.txt" "$T/transfer"
python3 "$D/transfer/paths.py" > "$T/paths"
diff -u "$D/transfer/paths.txt" "$T/paths"
python3 "$D/transfer/tree.py" > "$T/tree"
diff -u "$D/transfer/tree.txt" "$T/tree"
python3 "$D/families/check.py"
python3 "$D/six/check.py" > "$T/sets"
c++ -O3 -std=c++17 "$D/six/hot.cpp" -o "$T/hot"
"$T/hot" < "$T/sets"
(cd lean && lake build WittCarryAtlas.Nonlinear.Squares WittCarryAtlas.Transfer.Gap && lake env lean Audit16Transfer.lean)
```

The optional `python3 research/chapter16/transfer/expand.py` requires
SymPy. The path script accepts 4 for a longer check through length 17.
The six-digit C++ search can take several minutes. The thirteen targeted Lean
axiom checks used only subsets of propext, Classical.choice and Quot.sound.
The transport theorems in Lean assume the recurrences.

### Cycle three

```sh
D=research/chapter16
T=$(mktemp -d)
python3 "$D/symmetry/check.py"
python3 "$D/design/check.py" > "$T/design"
diff -u "$D/design/nested.txt" "$T/design"
python3 "$D/sparse/check.py"
python3 "$D/sparse/global5.py" > "$T/sets"
c++ -O3 -std=c++17 "$D/sparse/triples.cpp" -o "$T/triples"
"$T/triples" < "$T/sets"
(cd lean && lake build WittCarryAtlas.Independence.Simple WittCarryAtlas.Cycle16.Maximal && lake env lean Audit16.lean)
```

The numeric lower-bound replay ends with `no triple`. See the
[targeted audit](research/chapter16/formal/README.md).

### First two cycles

From the root, use Python 3.10+ with assertions on.

```sh
D=research/chapter16
T=$(mktemp -d)
python3 "$D/ranks.py" > "$T/pilot"
diff -u "$D/ranks.txt" "$T/pilot"
python3 "$D/review/check.py"
python3 "$D/ties/check.py"
python3 "$D/witness.py"
python3 "$D/independence/check.py"
python3 "$D/seven.py" > "$T/seven"
diff -u "$D/seven.txt" "$T/seven"
python3 "$D/cycles/check.py" > "$T/cycles"
diff -u "$D/cycles/results.txt" "$T/cycles"
python3 "$D/readings/check.py"
```

The last replay prints the deficit changes tabulated in
[16.5](research/chapter16/readings/README.md).

## Chapter 15 elliptic cycle five

[Unknown-level theorem](research/chapter15/unknown5/README.md) ·
[Short widths](research/chapter15/width5/README.md) ·
[Census](research/chapter15/scan5/README.md) ·
[Lean bounds](research/chapter15/bound5lean/README.md)

From the repository root with Python 3 assertions enabled, C++17,
GMP, pkg-config and the pinned Lean 4.30.0, run

```sh
set -eu
d=research/chapter15
out=$(mktemp -d)
c++ -O3 -std=c++17 research/geometry/astra/two-run-excess/direct.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/direct"
python3 -B "$d/width5/check.py" > "$out/seeds.txt"
diff -u "$d/width5/seeds.txt" "$out/seeds.txt"
python3 -B "$d/width5/check.py" --driver "$out/direct" > "$out/full.txt"
diff -u "$d/width5/full.txt" "$out/full.txt"
python3 -B "$d/unknown5/check.py" > "$out/predictions.txt"
diff -u "$d/unknown5/predictions.txt" "$out/predictions.txt"
python3 -B "$d/unknown5/recover.py" "$out/direct" > "$out/recover.txt"
diff -u "$d/unknown5/recover.txt" "$out/recover.txt"
sh "$d/bound5lean/check.sh"
```

This checks 48 integer and 84 compiled short comparisons, the 660
archived unequal-width contacts, 78,400 formula values, 56 decoder
inputs and 50 formal results. For the longer direct runs, keep the
variables above. Use a fresh directory for each set of raw rows.

```sh
python3 -B "$d/scan5/check.py" --driver "$out/direct" --save "$out/scan" > "$out/results.txt"
diff -u "$d/scan5/results.txt" "$out/results.txt"
python3 -B "$d/unknown5/check.py" --driver "$out/direct" --save "$out/trials" > "$out/holdout.txt"
diff -u "$d/unknown5/holdout.txt" "$out/holdout.txt"
```

Replace `--driver "$out/direct" --save` by `--raw` to replay saved
rows. The census compares all 5,995 pairs through eleven. The four
additional comparisons each have one endpoint at twelve.

## Chapter 15 elliptic cycle four

[Joint theorem](research/chapter15/terminal4/README.md) ·
[Two short contacts](research/chapter15/sign4/README.md) ·
[Census](research/chapter15/joint4/README.md) ·
[Lean criterion](research/chapter15/unitslean/README.md)

Use Python 3 with assertions enabled, C++17, GMP, pkg-config and the
pinned Lean 4.30.0. Run from the repository root.

```sh
set -eu
d=research/chapter15
out=$(mktemp -d)
c++ -O3 -std=c++17 research/geometry/astra/two-run-excess/direct.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/direct"
python3 -B "$d/sign4/check.py" > "$out/short.txt"
diff -u "$d/sign4/seeds.txt" "$out/short.txt"
python3 -B "$d/terminal4/check.py"
python3 -B "$d/terminal4/law.py" > "$out/predictions.txt"
diff -u "$d/terminal4/predictions.txt" "$out/predictions.txt"
python3 -B "$d/terminal4/check.py" --driver "$out/direct" > "$out/seeds.txt"
diff -u "$d/terminal4/seeds.txt" "$out/seeds.txt"
python3 -B "$d/terminal4/recover.py" "$out/direct" > "$out/recover.txt"
diff -u "$d/terminal4/recover.txt" "$out/recover.txt"
sh "$d/unitslean/check.sh"
```

This covers the short starts, 55 archived sign comparisons, 4,950
formula checks, 56 decoder cases and the 52-theorem audit.
For longer checks see the [direct comparison](research/chapter15/sign4/README.md#checks-and-scope),
[343 pairs at ten and eleven](research/chapter15/joint4/README.md#replay)
and [integer ghost comparison and two tests at twelve](research/chapter15/terminal4/README.md#replay).
The predictions for level thirteen are formula values.


## Chapter 15 elliptic cycle three

[Contact and recovery](research/chapter15/projective3/README.md) ·
[Prefix proof](research/chapter15/contacts3/README.md) ·
[Independent quotient review](research/chapter15/ratio3/README.md) ·
[Lean increments](research/chapter15/incrementslean/README.md)

From the root use Python 3 with assertions enabled, C++17, GMP,
pkg-config and the repository's pinned Lean 4.30.0.

```sh
set -eu
d=research/chapter15
out=$(mktemp -d)
python3 -B "$d/contacts3/check.py"
python3 -B "$d/ratio3/check.py" > "$out/signs.txt"
diff -u "$d/ratio3/seeds.txt" "$out/signs.txt"
python3 -B "$d/projective3/restart.py" > "$out/restart.txt"
diff -u "$d/projective3/restart.txt" "$out/restart.txt"
c++ -O3 -std=c++17 research/geometry/astra/two-run-excess/direct.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/direct"
for check in seeds decode
do
  python3 -B "$d/projective3/$check.py" "$out/direct" > "$out/$check.txt"
  diff -u "$d/projective3/$check.txt" "$out/$check.txt"
done
sh "$d/incrementslean/check.sh"
```

This covers the new integer seed, six sign witnesses, weighted restart,
25 short windows, 72 decoder tests, 34 Lean dependency reports and
4,950 integer comparisons. See the [second ghost calculation](research/chapter15/projective3/README.md#replay),
[direct prefix comparisons through eleven](research/chapter15/contacts3/README.md#reproduction-and-scope)
and [complete sign replay](research/chapter15/ratio3/README.md#replay)
for the longer checks. The positive digit was tested through level
nine, the negative through thirteen.


## Chapter 15 elliptic cycle two

[Roadmap](research/chapter15/elliptic/ROADMAP.md#cycle-two) ·
[Independent review](research/chapter15/recheck/README.md) ·
[Range proofs](research/chapter15/rangeslean/README.md)

Run from the root with Python 3 assertions enabled and pinned Lean 4.30.0.

```sh
set -eu
d=research/chapter15
out=$(mktemp -d)
python3 -B "$d/derivative/check.py" > "$out/derivative.txt"
diff -u "$d/derivative/results.txt" "$out/derivative.txt"
for check in windows branches
do
  python3 -B "$d/recheck/$check.py" > "$out/$check.txt"
  diff -u "$d/recheck/$check.txt" "$out/$check.txt"
done
python3 -B "$d/gap/check.py" > "$out/seeds.txt"
diff -u "$d/gap/seeds.txt" "$out/seeds.txt"
python3 -B "$d/census13/forecast.py" > "$out/predictions.txt"
diff -u "$d/census13/predictions.txt" "$out/predictions.txt"
python3 -B "$d/census13/check.py"
sh "$d/rangeslean/check.sh"
```

The quick checks cover the restart, sign formulas, integer seeds,
frozen predictions and summaries, a 19-theorem dependency audit and 4,950 formula
comparisons. With C++17, GMP and pkg-config, regenerate the
[33 sign comparisons](research/chapter15/recheck/README.md#reproduction)
and [66 windows through twelve](research/chapter15/gap/README.md#replay)
separately. The [degree audit](research/chapter15/census13/audit.md)
covers the larger [level-thirteen run](research/chapter15/census13/README.md#replay).
Run `sh research/chapter15/census13/replay.sh` to regenerate the twelve
windows and compare cross multiplication with direct series division.

## Chapter 15 elliptic geometry

[15.5 roadmap](research/chapter15/elliptic/ROADMAP.md) · [Review](research/chapter15/elliptic/review.md)

From the root, use Python 3 with assertions enabled and pinned Lean 4.30.0.
The quick checks cover the integer seeds, archived measurements, both
recurrence comparisons and the 14-entry Lean audit.

```sh
set -eu
d=research/chapter15
out=$(mktemp -d)
python3 -B "$d/cartier/check.py" --archive
python3 -B "$d/one-point/check.py"
python3 -B "$d/derivative/check.py" > "$out/derivative.txt"
diff -u "$d/derivative/results.txt" "$out/derivative.txt"
python3 -B "$d/census12/census.py"
python3 -B "$d/elliptic/origin.py"
python3 -B "$d/elliptic/recovery.py"
sh "$d/cartierlean/check.sh"
```

For the complete two-engine replay use C++17, GMP and pkg-config.
Both drivers emit all coefficients through $8\cdot3^k$ inclusive at one.
The comparison checks the four readings and the digest of each of the
44 windows, including all eleven at twelve. The origin column uses the
C15.4 recurrence. The [pilot replay](research/chapter15/one-point/README.md#reproduce)
can also be run separately.

```sh
set -eu
d=research/chapter15/census12
out=$(mktemp -d)
for src in research/geometry/vela/two-run/ghosts.cpp research/geometry/astra/two-run-excess/direct.cpp
do
  c++ -O3 -std=c++17 "$src" $(pkg-config --cflags --libs gmp) -o "$out/engine"
  python3 -B "$d/census.py" --driver "$out/engine" > "$out/rows.txt"
  diff -u "$d/rows.txt" "$out/rows.txt"
done
```

## Chapter 15 baselines

The [opening example and targets](research/chapter15/README.md) use two pilot calculations. Run the preserved pre-cycle reconstruction check from the root with assertions enabled.

~~~sh
python3 -B research/chapter15/baseline/check_reconstruction.py
~~~

The checker constructs integral ghost components, checks each division and reduces modulo the prime. For $p=2,3,5,7$ the inclusive interior lengths start at one and end at $5,4,2,2$, respectively. Expect 268 words, 5,788 unordered same-length comparisons and distinct selected coefficient vectors at each fixed prime and length. A separate reversal through degree 39 inclusive checks the leading term $+t^{19644}$ of `11211112` minus `11112112`. The internal reversal uses exponent $3^9$ and the contact convention uses $3^9-1$, giving order 38. This is finite evidence for C15.1–2.

For C15.4 follow the [archived Cartier replay](research/cyclotomic/continuation/cartier.md#replay-without-switching-branches). It needs the historical Git object, a C++17 compiler and GMP. The 36 placements through $k=8$ include 16 eligible cases. The [cycle review](research/chapter15/review/README.md) distinguishes the new results from these pilots.

## Chapter 15 cycle one

Run the combined replay from the integrated repository root. The
[review](research/chapter15/review/README.md) records the four heads and
the evidence limits. Use Python 3.10+ with assertions enabled, the
[pinned Lean project](lean/README.md#build-and-audit), C++17, GMP and
`xargs`. Adjust `GMP_PREFIX` for your installation. Only the separate
historical pilot above needs an additional Git object.

~~~sh
set -eu
C=research/chapter15
T=$(mktemp -d)
export GMP_PREFIX="${GMP_PREFIX:-/opt/homebrew/opt/gmp}"
python3 -B check.py
python3 -B "$C/baseline/check_reconstruction.py"
(
  cd lean
  lake build
  lake env lean ../research/chapter15/formal/Audit.lean > "$T/audit.txt"
  diff -u ../research/chapter15/formal/audit.txt "$T/audit.txt"
  lake env leanchecker --verbose WittCarryAtlas.Geometry.Reconstruction
  lake env lean Audit.lean > "$T/historical.txt"
)
python3 -B "$C/contact/contact.py"
python3 -B "$C/contact/obstruction.py"
python3 -B "$C/review/check.py" "$C/contact/pairs.tsv"
python3 -B "$C/review/periodic.py"
python3 -B "$C/cartier/seeds.py"
python3 -B "$C/cartier/check.py" --archive
sh "$C/cartier/check.sh"
c++ -O3 -std=c++17 -I"$GMP_PREFIX/include" -L"$GMP_PREFIX/lib" \
  research/geometry/vela/two-run/ghosts.cpp -lgmp -o "$T/ghosts"
python3 -B "$C/review/centers.py" "$T/ghosts" "$C/cartier/rows.txt" > "$T/centers.txt"
diff -u "$C/review/centers.txt" "$T/centers.txt"
~~~

* [Reconstruction](research/chapter15/formal/README.md) has 11 public declarations
  in the chapter audit and a separate module kernel replay. The historical
  audit checks 2,055 declarations. Both file comparisons above should be silent.
* [Contact](research/chapter15/contact/README.md) checks 3,631 ledger rows
  and the 16-coefficient bound of 12. The [26-coefficient calculation](research/chapter15/review/residual.md)
  gives 754 initial states, 32,960 normalized readings and a bound of 28.
* [Cartier separation](research/chapter15/cartier/README.md) checks seeds
  through degree 145 and 45 placements through $k=9$. The [second engine](research/chapter15/review/cartier.md)
  compares the shared rows and reproduces 55 placements through $k=10$,
  using inclusive degree $8\cdot3^k$ at each center.

## Chapter 15 cycle two

Follow the [15.4 replay](research/chapter15/erasure/README.md#replay) with
Python 3.10+ and assertions enabled. The standard-library scripts reproduce
the [19-case search](research/chapter15/erasure/finite.txt), the binary and
ternary [prefix certificates](research/chapter15/erasure/bounds.txt) and
the [large-prime regression windows](research/chapter15/erasure/large-primes.txt).
The last checks sample the [algebraic proof](research/chapter15/erasure/bounds.md).
Run the root quick checks and the construction baseline above separately.

### Independent minima and prefix checks

From the root with Python 3.10+ and assertions enabled, use the [review](research/chapter15/minima/README.md) to interpret the scope.

~~~sh
set -eu
D=research/chapter15/minima
T=$(mktemp -d)
python3 -B "$D/minima.py" > "$T/minima.txt"
python3 -B "$D/prefixes.py" research/chapter15/erasure/bounds.txt > "$T/prefixes.txt"
cmp "$D/minima.txt" "$T/minima.txt"
cmp "$D/prefixes.txt" "$T/prefixes.txt"
~~~

### Ternary search and period

The [three-digit proof](research/chapter15/minima/ternary.md) uses Python 3.10+
with assertions enabled. The state and the cost have different return lengths.

~~~sh
set -eu
D=research/chapter15/minima
T=$(mktemp -d)
python3 -B "$D/prefix_three.py" > "$T/prefix_three.txt"
cmp "$D/prefix_three.txt" "$T/prefix_three.txt"
~~~

For the [five-digit exclusions](research/chapter15/minima/five.md) use
Python 3.10+ and Clang or GCC with C++17. The search uses four CPU threads
and can take several minutes. The binary input is generated in a temporary
directory. Compare both outputs before interpreting the exclusions.

~~~sh
set -eu
D=research/chapter15/minima
T=$(mktemp -d)
python3 -B "$D/five.py" "$T/rows" > "$T/five_input.txt"
cmp "$D/five_input.txt" "$T/five_input.txt"
c++ -std=c++17 -pthread -O3 "$D/five.cpp" -o "$T/five"
"$T/five" < "$T/rows" > "$T/five.txt"
cmp "$D/five.txt" "$T/five.txt"
~~~

## Chapter 15 cycle three

The [bounds review](research/chapter15/boundsreview/review.md) and
[six-bit construction](research/chapter15/boundsreview/README.md) need
Python 3.10+ with assertions enabled. The [independent binary review](research/chapter15/binaryreview/README.md)
also needs C++17. Allow several minutes. Run from the repository root.

~~~sh
set -eu
D=research/chapter15/boundsreview
T=$(mktemp -d)
python3 -B "$D/windows.py" > "$T/windows.txt"
cmp "$D/windows.txt" "$T/windows.txt"
python3 -B "$D/crosscheck.py"
python3 -B "$D/odd.py"
B=research/chapter15/binaryreview
c++ -std=c++17 -O3 -Wall -Wextra -Werror "$B/direct.cpp" -o "$T/direct"
"$T/direct" > "$T/direct.txt"
python3 -B "$B/check.py" "$T/direct.txt" "$D/windows.txt" > "$T/audit.txt"
cmp "$B/audit.txt" "$T/audit.txt"
~~~

The first check compares 144 earlier witnesses, verifies the ternary
three-digit classification and regenerates the binary table. The second
uses the earlier integral engine and binary polynomial arithmetic to check
247 sets. The odd-prime test covers 5, 7, 11 and 13. The independent
calculation checks the six-lag transition through level 381, the original
128-step witness lookup and the separate [64-step schedule](research/chapter15/binaryreview/audit.txt).
It checks every deletion on all 496 binary words of lengths 4–8.
See the [cycle-two replay](#chapter-15-cycle-two) for the earlier searches.

## Chapter 14 · Cycle 30

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-30-results--2026-12-29-utc) from the root with Python 3.9+ and Lean 4.30.0.

~~~sh
set -eu
d=research/chapter14
python3 -B "$d/rank30/check.py" | diff -u "$d/rank30/report.txt" -
python3 -B "$d/comparison30/check.py" | diff -u "$d/comparison30/report.txt" -
sh "$d/family30/check.sh"
sh "$d/formal30/check.sh"
~~~

These check 25,194 histograms, 154 formal factor configurations, the [independent switch calculation and two sieve grids](research/chapter14/family30/README.md) and [weighted parity identities](research/chapter14/formal30/README.md). Positivity on a growing family remains open.

## Chapter 14 · Cycle 29

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-29-results--2026-12-29-utc) from the root with Python 3.9+ and Lean 4.30.0.

~~~sh
set -eu
d=research/chapter14
python3 -B "$d/rank29/check.py" | diff -u "$d/rank29/report.txt" -
python3 -B "$d/comparison29/check.py" | diff -u "$d/comparison29/report.txt" -
sh "$d/family29/check.sh"
sh "$d/formal29/check.sh"
~~~

These verify local reading examples, parity statistics on archived panels, the [switch enclosure and two sieve grids](research/chapter14/family29/README.md) and [finite Lean implications](research/chapter14/formal29/README.md). The growing-family moment estimate remains open.

## Chapter 14 · Cycle 28

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-28-results--2026-12-29-utc) from the root with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0.

~~~sh
set -eu
d=research/chapter14
python3 -B "$d/rank28/check.py" | diff -u "$d/rank28/report.txt" -
( python3 -B "$d/comparison28/check.py" && python3 -B "$d/comparison28/check.py" 24000 ) | diff -u "$d/comparison28/report.txt" -
sh "$d/family28/check.sh" "$(command -v gp)"
sh "$d/formal28/check.sh"
~~~

The checks cover adaptive decisions, two sieve grids, archived and additional matrices, and the [Lean scope](research/chapter14/formal28/README.md). The [sieve argument](research/chapter14/comparison28/README.md) specifies the external numerical and arithmetic inputs.

## Chapter 14 · Cycle 27

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-27-results--2026-12-29-utc) from the root with Python 3.9+ and Lean 4.30.0.

~~~sh
set -eu
sh research/chapter14/family27/replay.sh
sh research/chapter14/formal27/check.sh
~~~

These check the 10,935 abstract forms, local arithmetic identities and exponents, all 781 archived rows, agreement of the two deletion models on 1,058 labeled graphs and the [Lean witness](research/chapter14/formal27/README.md). Cycle 26 gives the underlying PARI replay. The analytic sieve and occurrence of prime quotients are outside these checks.

## Chapter 14 · Cycle 26

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-26-results--2026-12-29-utc) from the root with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0.

~~~sh
set -eu
gp=$(command -v gp)
python3 -B research/chapter14/rank26/check.py
sh research/chapter14/comparison26/check.sh "$gp"
python3 -B research/chapter14/family25/check.py | diff -u research/chapter14/family25/report.csv -
sh research/chapter14/family26/check.sh "$gp"
sh research/chapter14/formal26/check.sh
~~~

These check the sharp radii, 10,935 abstract forms, 5,127 fresh fractions, four-panel comparisons and [Lean trust boundary](research/chapter14/formal26/README.md).

## Chapter 14 · Cycle 25

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-25-results--2026-12-29-utc) from the root with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0.

~~~sh
set -eu
sh research/chapter14/rank25/check.sh
python3 -B research/chapter14/comparison25/check.py
python3 -B research/chapter14/family10/bound.py
sh research/chapter14/family25/check.sh "$(command -v gp)"
sh research/chapter14/formal25/check.sh
~~~

These check the exact optimization certificates, factor-count filter, sieve constants, 5,140 eligible fractions, symmetric bound and Lean inequalities. See the [Lean trust boundary](research/chapter14/formal25/README.md).

## Chapter 14 · Cycle 24

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-24-results--2026-12-28-utc) with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0 from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank24/check.sh "$gp"
python3 -B research/chapter14/comparison24/check.py
"$gp" -q -f research/chapter14/comparison24/check.gp
sh research/chapter14/family24/check.sh "$gp"
sh research/chapter14/formal24/check.sh
~~~

The checks cover corrected lifts, sign orbits, parity models, the fresh 5,145 eligible rows, both order-four panels and the four-entry inequalities. Lean uses compiled evaluation for the exhaustive identity check.

## Chapter 14 · Cycle 23

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-23-results--2026-12-28-utc) with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0 from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank23/check.sh "$gp"
python3 -B research/chapter14/comparison23/check.py
sh research/chapter14/family23/check.sh "$gp"
sh research/chapter14/formal23/check.sh
~~~

The checks cover the original-row direction tests, repeated powers, sieve identities, 5,151 eligible fractions, 188 fresh order-four plane counts and the Lean deletion and line results. The actual growing-family mean remains open.

## Chapter 14 · Cycle 22

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-22-results--2026-12-28-utc) with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0 from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank22/check.sh "$gp"
dir=research/chapter14/comparison22
"$gp" -fq -s 512M "$dir/labels.gp" | sed -n 's/^LABEL,//p' | diff - "$dir/labels.csv"
python3 -B "$dir/check.py"
sh research/chapter14/family22/check.sh "$gp"
sh research/chapter14/formal22/check.sh "$gp"
~~~

The checks cover the pair scan, two 30-prime supports, all four side assignments for 196 labels, the supplied census, 3,201 new eligible rows, the sieve threshold and the Lean certificates. They require no external archive. The asymptotic arguments and arithmetic comparisons remain outside Lean.

## Chapter 14 · Cycle 21

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-21-results--2026-12-28-utc) with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0 from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank21/check.sh "$gp"
"$gp" -fq -s 512M < research/chapter14/comparison21/check.gp
sh research/chapter14/family21/check.sh "$gp"
sh research/chapter14/formal21/check.sh "$gp"
~~~

The checks cover the split support and ECPP proofs, local products, eight spacing windows and the supplied 24-coordinate inverse. The general sieve estimate and arithmetic comparisons remain outside Lean.

## Chapter 14 · Cycle 20

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-20-results--2026-12-28-utc) with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0 from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank20/check.sh "$gp"
dir=research/chapter14/comparison20
"$gp" -fq -s 512M "$dir/forecast.gp" | sed -n 's/^ROW,//p' | diff - "$dir/forecast.csv"
python3 -B "$dir/predict.py"
"$gp" -fq -s 512M research/chapter14/comparison19/baseline.gp
"$gp" -fq -s 512M "$dir/hits.gp" | diff - "$dir/hits.csv"
python3 -B "$dir/score.py"
sh research/chapter14/family20/check.sh "$gp"
sh research/chapter14/formal20/check.sh "$gp"
~~~

The checks cover eight marked progressions, 2,048 forecasts across two denominators, 194 hits, eight spacing windows and the supplied two-sided inverse. Hypothesis H remains an assumption.

## Chapter 14 · Cycle 19

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-19-results--2026-12-28-utc) with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0 from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank19/check.sh "$gp"
dir=research/chapter14/comparison19
"$gp" -fq -s 512M "$dir/baseline.gp"
python3 -B "$dir/report.py"
"$gp" -fq -s 512M "$dir/scan.gp" | sed -n 's/^ROW,//p' | diff - "$dir/roots.csv"
sh research/chapter14/family19/check.sh "$gp"
sh research/chapter14/formal19/check.sh "$gp"
~~~

The checks cover the prime scan through one million, the marked support and two ECPP proofs, 392 histories, eight dilation controls and the three earlier rows in Lean. The discovery searches and arithmetic comparison remain outside Lean.

## Chapter 14 · Cycle 18

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-18-results--2026-12-28-utc) with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0 from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank18/check.sh "$gp"
"$gp" -fq -s 512M < research/chapter14/comparison18/check.gp
sh research/chapter14/family18/check.sh "$gp"
sh research/chapter14/formal18/check.sh "$gp"
~~~

The checks cover both 26-prime supports and four ECPP certificates, two denominators at two nested bounds, eight harmonic windows and the Lean kernel and omission tests. The GP rank computation and arithmetic comparison remain outside Lean.

## Chapter 14 · Cycle 17

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-17-results--2026-12-28-utc) with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0 from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank17/check.sh "$gp"
"$gp" -fq -s 512M < research/chapter14/comparison17/check.gp
echo 'H17=20000000000; read("research/chapter14/comparison17/check.gp")' | "$gp" -fq -s 512M
sh research/chapter14/family17/check.sh "$gp"
sh research/chapter14/formal17/check.sh
~~~

The checks cover both ECPP certificates and the obstruction ranks, 196 histories at two nested numerator bounds, seven Fourier controls and both weighted planes in Lean. The prime-count asymptotic, general minimax comparison and arithmetic transport remain outside Lean.

## Chapter 14 · Cycle 16

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-16-results--2026-12-28-utc) with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0 from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank16/check.sh "$gp"
"$gp" -fq -s 512M < research/chapter14/comparison16/check.gp
sh research/chapter14/family16/check.sh "$gp"
sh research/chapter14/formal16/check.sh "$gp"
~~~

The checks cover both omitted primes and the full weight, projective covers and secant bounds, 5,700 local comparisons, Fourier energy controls and all 56 ordered coordinate pairs in Lean. The Lean replay compares its input to the earlier C14.134 rectangle. Arithmetic transport and asymptotic estimates remain external.

## Chapter 14 · Cycle 15

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-15-results--2026-12-28-utc) with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0 from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank15/check.sh "$gp"
"$gp" -fq -s 512M < research/chapter14/comparison15/check.gp
sh research/chapter14/family15/check.sh "$gp"
sh research/chapter14/formal15/check.sh
~~~

The checks cover both omitted primes, the full obstruction rank, 27,132 weighted plane tests, 3,200 sampling states, 486 determinants, 1,852 quadratic congruences, five Fourier controls and the Lean covering proof. Minimax, analytic estimates and the arithmetic comparison remain outside Lean.

## Chapter 14 · Cycle 14

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-14-results--2026-12-28-utc) with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0 from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank14/check.sh
"$gp" -fq -s 512M < research/chapter14/comparison14/check.gp
sh research/chapter14/family14/check.sh "$gp"
sh research/chapter14/formal14/check.sh
~~~

The checks cover the small gap classifications, archived rectangles, 80 nonzero weights, 324,480 ordered triples per start, six octic values, a synthetic short gap and the Lean Pfaffian game. The analytic estimates and arithmetic comparisons remain outside Lean.

## Chapter 14 · Cycle 13

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-13-results--2026-12-28-utc) with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0 from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank13/check.sh
"$gp" -fq -s 512M < research/chapter14/comparison13/check.gp
sh research/chapter14/family13/check.sh "$gp"
sh research/chapter14/formal13/check.sh
~~~

The replays cover 338 archived starts, exhaustive small decision games, 13,776 ordered root pairs per starting block, 166 local primes, three large-cofactor hits and the Lean adaptive lower bound. Analytic estimates and arithmetic transport require mathematical review.

## Chapter 14 · Cycle 12

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-12-results--2026-12-28-utc) from the root with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank12/check.sh "$gp"
"$gp" -fq -s 512M < research/chapter14/comparison12/check.gp
sh research/chapter14/family12/check.sh "$gp"
sh research/chapter14/formal12/check.sh
~~~

GP checks 2,712 observed subsets, 2,187 completions, 49 distribution formulas, 124,032 paths and ten combined determinant divisors. The parity replay includes C14.120 and the integral bound. Lean checks the normalized four-coordinate criterion. The asymptotic arguments and arithmetic transport remain outside Lean.

## Chapter 14 · Cycle 11

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-11-results--2026-12-28-utc) from the root with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank11/check.sh "$gp"
"$gp" -fq -s 512M < research/chapter14/comparison11/check.gp
sh research/chapter14/family11/check.sh "$gp"
sh research/chapter14/formal11/check.sh "$gp"
~~~

The checks cover 146 pairs of missing columns, 729 alternating completions, 599 primes, three ten-prime specializations, 1,528 sign comparisons, eight local determinants and the Lean rounding proof. The finite checks leave the sieve, twist count and density arguments to mathematical review.

## Chapter 14 · Cycle 10

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-10-results--2026-12-28-utc) from the root with Python 3.9+, PARI/GP 2.19.1 and Lean 4.30.0.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank10/check.sh "$gp"
"$gp" -fq -s 512M < research/chapter14/comparison10/check.gp
python3 -B research/chapter14/family10/bound.py
sh research/chapter14/formal10/check.sh "$gp"
~~~

These checks cover 50 deletion tests, 605 primes, four specialization matrices, the integral enclosure and Lean with warnings as errors. The Python check uses only the standard library. It verifies the numerical bound under the stated sieve function inequalities. The distribution, transfer and prime-density arguments require mathematical review.

## Chapter 14 · Cycle 9

Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-9-results--2026-12-28-utc) from the repository root with PARI/GP 2.19.1 and Lean 4.30.0.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank9/check.sh "$gp"
"$gp" -fq -s 512M < research/chapter14/comparison9/check.gp
sh research/chapter14/family9/check.sh "$gp"
sh research/chapter14/formal9/check.sh "$gp"
~~~

The checks cover eight five-factor supports, 186,624 scaled matrices, 651 primes, three exact-weight specializations, five forced-mark examples and the Lean proof with warnings as errors. The density and asymptotic sieve arguments require separate mathematical review.

## Chapter 14 · Cycle 8

Replay the [revised assignments](research/chapter14/ROADMAP.md#cycle-8-results--2026-12-28-utc) from the repository root with Python 3.9+, PARI/GP 2.19.1, a C++17 compiler and Lean 4.30.0.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/family8/check.sh "$gp"
"$gp" -fq -s 512M < research/chapter14/comparison8/check.gp
sh research/chapter14/rank8/check.sh "$gp"
sh research/chapter14/formal8/check.sh "$gp"
~~~

For the nine supplied witnesses alone, run `python3 -B research/chapter14/family8/certificates/audit.py`. The combined checks include all 318 elliptic certificate steps, the original retention replay, a new search at target 60, independent local checks, 45 six-prime matrix comparisons, Lean and exact trace counts. They do not evaluate either minimum-conductor moment or prove simultaneous prime values.

## Chapter 14 · Cycle 7

Use the [cycle 2 dependencies](#chapter-14--cycle-2) on macOS or Linux. Replay the [four assignments](research/chapter14/ROADMAP.md#cycle-7-results--2026-12-28-utc) from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank7/check.sh "$gp"
COMPARE_RANKS=1 "$gp" -fq -s 512M < research/chapter14/comparison7/check.gp
sh research/chapter14/formal7/check.sh "$gp"
"${FLINT_PYTHON:-python3}" -B research/chapter14/family7/check.py "$gp"
~~~

The rank check includes nine quartic map identities. The comparison checks the two marks through $k=12$. The formal check regenerates the supplied entries and runs Lean with warnings as errors. Allow several minutes for the last command, which runs separate GP processes with a 1,024 MB stack for both policies on both complete controls and two consecutive spans at the minimum. Neither full minimum moment is evaluated.

## Chapter 14 · Cycle 6

Use the [cycle 2 dependencies](#chapter-14--cycle-2) on macOS or Linux for the [cycle 6 results](research/chapter14/ROADMAP.md#cycle-6-results--2026-12-28-utc). From the root run

~~~sh
set -eu
gp=$(command -v gp)
sh research/chapter14/rank6/check.sh "$gp" --full
for n in 4 5 6; do
  "$gp" -fq -s 512M "research/chapter14/comparison$n/check.gp"
done
sh research/chapter14/formal6/check.sh "$gp"
"${FLINT_PYTHON:-python3}" -B research/chapter14/family6/paired.py "$gp"
~~~

The full class check certifies the invariants 4, 2, 2 at $s=6$. Omit `--full` for the fast witness checks. The projection replays include two vanishing projections and independent points at ranks two and four. The formal replay regenerates both matrices and checks five new axiom reports. Allow several minutes for the cache comparison. It regenerates both controls twice and tests restarts on a contiguous interval. Append `--adjacent` to run only that interval. No full minimum-conductor moment or large class group computation is included.

## Chapter 14 · Cycle 5

Use the [cycle 2 dependencies](#chapter-14--cycle-2) for the [four assignments](research/chapter14/ROADMAP.md#cycle-5-results--2026-12-28-utc). From the repository root run

~~~sh
set -eu
gp=$(command -v gp)
export FLINT_PYTHON="${FLINT_PYTHON:-python3}"
sh research/chapter14/rank5/check.sh "$gp"
"$gp" -fq -s 512M research/chapter14/comparison4/check.gp
"$gp" -fq -s 512M research/chapter14/comparison5/check.gp
sh research/chapter14/formal5/check.sh
sh research/chapter14/family5/check.sh "$gp"
~~~

Expect two signature controls, four local square-class tables, the earlier projection at $-2661$, two new rank-one projections and four new Lean axiom reports. The last script regenerates all 432 control accumulators and compares them to the archive. It runs a short prefix and five timing windows on the weight-one minimum. Allow several minutes. The timing estimates vary by host. No large class groups or full moments at the minimum are computed.

## Chapter 14 · Cycle 4

The [cycle 4 results](research/chapter14/ROADMAP.md#cycle-4-results--2026-12-28-utc) use the [cycle 2 dependencies](#chapter-14--cycle-2). Run from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
export FLINT_PYTHON="${FLINT_PYTHON:-python3}"
sh research/chapter14/rank3/check.sh "$gp"
sh research/chapter14/rank4/check.sh "$gp"
"$gp" -fq -s 512M research/chapter14/comparison4/check.gp
"$gp" -fq -s 512M research/chapter14/comparison3/check.gp
sh research/signed/excessone/check.sh "$gp" --full
sh research/chapter14/family4/check.sh "$gp"
sh research/chapter14/formal4/check.sh
~~~

The deterministic checks cover both weight-16 models, layer orders 50 and 90 in the new transfer, the 4720 control, 89 triples, a second search through the minimum and five new Lean axiom reports. The full replay regenerates the archived Fourier controls before comparing them. The budget script reads the saved files. No moment on the minimum triple was computed.

Separately, `sh research/chapter14/rank4/check.sh "$gp" --attempt` tries both independent rank calculations with a 512 MB stack and a 12-second GP alarm per call. Both returned `e_STACK` here. These attempts supply no rank certificate.

## Chapter 14 · Cycle 3

The [cycle 3 results](research/chapter14/ROADMAP.md#cycle-3-results--2026-12-28-utc) use the [cycle 2 dependencies](#chapter-14--cycle-2). Run from the repository root.

~~~sh
set -eu
gp=$(command -v gp)
export FLINT_PYTHON="${FLINT_PYTHON:-python3}"
sh research/chapter14/formal3/check.sh
sh research/chapter14/rank3/check.sh "$gp"
"$gp" -fq -s 512M research/chapter14/comparison3/check.gp
"$gp" -fq -s 256M research/chapter14/comparison2/check.gp
sh research/signed/lowerreview/check.sh
sh research/signed/excessone/check.sh "$gp" --full
"$FLINT_PYTHON" -B research/chapter14/family2/cost.py "$gp"
"$FLINT_PYTHON" -B research/chapter14/family3/moment.py
~~~

Expect three Lean axiom reports, eight cross entries, 16 supports, primitive norm 27 at 4720 and the 1474 and 6838 controls. The direct moment and lowered prefix tests both return trits 1, 1, 2, 0 on the controls. The integrated run regenerated and compared all four Fourier inputs before reading the saved accumulators. The first triple receives a cost estimate only.

## Chapter 14 · Cycle 2

The [four assignments](research/chapter14/ROADMAP.md#cycle-2-results--2026-12-28-utc) use PARI/GP 2.19.1 with up to a 1024M stack, Python 3.9+ with assertions for the 6838 replay, Python 3.13.9 with python-flint 0.9.0 for the interval checks and Lean 4.30.0. From the root set `FLINT_PYTHON` to the interval interpreter if different.

~~~sh
set -eu
gp=$(command -v gp)
export FLINT_PYTHON="${FLINT_PYTHON:-python3}"
sh research/chapter14/rank2/check.sh "$gp"
"$gp" -fq -s 256M research/chapter14/comparison2/check.gp
sh research/signed/lowerreview/check.sh
sh research/signed/excessone/check.sh "$gp" --full
"$FLINT_PYTHON" -B research/chapter14/family2/cost.py "$gp"
sh research/chapter14/formal2/check.sh
sh research/signed/hessepair/check.sh "$gp"
~~~

Expect 162 pair tests, raw orders and augmentation `[2, 4, -3]` at 1474, 11,088 edges at 6838, target trits 1, 1, 2, 0 and four Lean axiom reports. The integrated run regenerated all four Fourier controls. Omit `--full` to reuse their saved accumulators. Neither mode attempts the original triple's large Fourier sums.

## Signed nonvanishing, cubic Sha and primitive interpolation

The combined driver includes the [14.9.7 audit](research/signed/boundsreview/README.md), [14.9.8 specialization](research/signed/localrank/README.md), [14.9.9 ledger](research/signed/excess/README.md) and [lowered-level symbol](research/signed/lowered/README.md). For just these four checks, run

~~~sh
set -eu
for part in boundsreview localrank excess lowered; do
  sh "research/signed/$part/check.sh" "$(command -v gp)"
done
~~~

These checks cover six residual Frobenius lifts, 14,742 block partitions, four specializations with two marked primes, 18 exact Hesse rows, 11 prime-triple bounds, six quadratic base changes and the comparison of levels 526 and 6838. The manuscript index now includes 174 claims, including open questions.

For 14.9.10–12 the driver also checks [ten rational fibres](research/signed/retention/README.md), [two rank-two examples](research/signed/excessone/README.md), [section division](research/signed/sectiondivision/README.md) and [independent Manin relations](research/signed/lowerreview/README.md). To run only these checks with the dependencies below, use

~~~sh
set -eu
gp=$(command -v gp)
sh research/signed/retention/check.sh "$gp"
sh research/signed/excessone/check.sh "$gp" --full
sh research/signed/sectiondivision/check.sh "$gp"
sh research/signed/lowerreview/check.sh
~~~

Omitting `--full` reuses the saved Fourier accumulators for the two Zywina examples. The interval replay presupposes the stated period lattice. These tests do not certify the external arithmetic inputs.

Run `sh research/manuscript/check.sh "$(command -v gp)" --full` with PARI/GP 2.19.1, Python 3.10+ with `python-flint==0.9.0` and [Lean 4.30.0 with pinned Mathlib](research/cyclotomic/interpolationformal/README.md#replay). Use `FLINT_PYTHON` for the Python executable with FLINT and `LEAN_PROJECT` for an absolute populated Lean project if separate. Allow a 1024M GP stack.

This [manuscript replay](research/manuscript/README.md) checks the prime-triple examples, 320 Hecke cases and two cusp pairs, seven Hesse specializations, early dimensions, stable-rank certificates, [cubic values](research/signed/sha97/README.md) and the [13B–C checks](research/manuscript/evidence.md#verification-of-13bc). The latter replay 58,621 precision cases, 1,092 paired symbols by direct Fourier expansion and the five Lean modules with 115 named axiom reports plus 347 declaration checks. Omitting `--full` reuses the two cubic Fourier records. Both modes use the earlier rank data, which the previous full cycle below regenerates. The sieve, Iwasawa and global duality proofs require mathematical review.

## Sections 14.9.1–5, rank-three twists and signed reconstruction

Run `sh research/signed/fixedrank/cycle.sh "$(command -v gp)"` with PARI/GP 2.19.1, Python 3.10+, `python-flint==0.9.0` and the [pinned Lean dependencies](research/cyclotomic/quotientformal/README.md#replay). Set `FLINT_PYTHON` to a Python executable with FLINT and `LEAN_PROJECT` to the absolute path of a matching populated project when using separate environments.

The driver checks the [early dimensions](research/signed/earlylayers/README.md), [cubic rank and rigorous central-value intervals](research/signed/rank97/README.md#replay), [general transport](research/signed/generaltransport/README.md), [rank-two witnesses](research/signed/fixedrank/README.md#replay), [94 atlas rows](research/cyclotomic/atlasextension/README.md#replay) and 72 Lean axiom reports. Append `--full` to certify the degree-nine class number, regenerate 24.3 million Fourier coefficients and the analytic tables, and run the additional local unit check. Allow several minutes and a 3072M PARI stack. The infinite family uses a [separate prime argument](research/signed/fixedrank/primes.md).

## Chapters 14.9, 13.22 and 13.24 · Early layers, twist atlas and sharp precision

Run `sh research/signed/generaltransport/cycle.sh "$(command -v gp)"` with PARI/GP 2.19.1, Python 3.10+ and the [pinned Lean dependencies](research/cyclotomic/sharpformal/README.md#reproduce). Set `LEAN_PROJECT` to an absolute matching Lean project path if reusing a cache. This checks the [even](research/signed/evensign/README.md) and [odd](research/signed/oddsign/README.md) local blocks, [global obstruction maps](research/signed/earlylayers/README.md), [four transport examples](research/signed/generaltransport/README.md), the [88 arithmetic rows](research/cyclotomic/twistatlas/README.md) and 36 Lean axiom reports. Append `--full` for the independent degree-72 unit computation and regeneration of analytic inputs, allowing a 3072M PARI stack.

## Chapters 14.9, 13.21 and 13.23 · Selmer transport and universal carries

Prepare the [pinned Mathlib dependencies](research/cyclotomic/universalformal/README.md#reproduce) and run `sh research/cyclotomic/universal/check.sh "$(command -v gp)"`. The [combined replay](research/cyclotomic/universal/README.md#replay) uses PARI/GP 2.19.1 and checks both Hesse twists, the seven controls, six further twists, the 74 archived rank-two rows and 17 Lean axiom reports. Append `--full` for the GP rank, height and derivative tables, allowing a 3072M stack. The [14.9 replay](research/signed/selmertransport/README.md#replay) also runs separately.

## Chapter 14.1–14.3, 14.6 and 14.7 · Signed twists

Run `sh research/signed/check.sh "$(command -v gp)"` from the root with Python 3.10+, C++17, PARI/GP 2.19.1 and the pinned Lean toolchain. The [combined checks](research/signed/README.md#reproduce) include both cubic rank witnesses, all 38 quartic rows, independent low-layer checks, the original Lean certificates and [balanced moments and precision transport](research/signed/balanced/README.md). Append `--full` for the complete scan, height and analytic computations, cubic-character contact and [higher finite layers](research/signed/contact/README.md). Allow several minutes and a 4096 MB PARI stack. The [13.20–13.26 handoff](research/cyclotomic/continuation/README.md) links the separate historical checks.

The same commands include the [unit comparison](research/signed/units/README.md), [adaptive precision test](research/signed/criterion/README.md), [height tie and descent](research/signed/height323/README.md) and [second interval](research/signed/unit-tests/README.md). The short version recomputes 74 point regulators. The full version adds both 27-trit calculations and the new fourth moments. Each directory also has its own `check.sh`.

Run `sh research/signed/tower424099/check.sh "$(command -v gp)"` for [the new rank-six towers](research/signed/tower424099/README.md#replay), [degree 30](research/signed/degree30/README.md) and [cubic 3-descent](research/signed/selmerdescent/README.md#replay). Append `--full` for unconditional class certification, direct twist sums and the residual root check through layer ten.

Run `sh research/signed/cubictower/check.sh "$(command -v gp)"` for [14.2 and 14.7](research/signed/cubictower/README.md#replay). This checks degree 20, finite Selmer formulas, cubic searches and independent point reductions. Append `--full` for layer eleven on 1299163 and a direct PARI evaluation of the plus degree. These checks also run inside the signed driver at the corresponding depth.

Run the [14.2, 14.3 and 14.7 checks](research/signed/delays/README.md#reproduce) separately with `sh research/signed/delays/check.sh "$(command -v gp)"`. Append `--full` for the uncached character trace inputs, tenth log moments and independent PARI checks of the larger twists. Both modes are also part of the corresponding chapter command.

For the first [14.6 investigation on 1513](research/signed/sha1513/README.md#reproduce) alone, run `sh research/signed/sha1513/check.sh "$(command -v gp)"`. Append `--full` for the two 27-trit signed calculations, interval check, good-prime moments and class certification. The [continuation](research/signed/unit1513/README.md#replay) runs separately with `sh research/signed/unit1513/check.sh "$(command -v gp)"`. It includes both CM twists, the new good-prime table and the 70-trit comparison. Append `--full` to regenerate the complete sweep, real enclosure and analytic projection. The combined chapter script includes both parts. Full interval checks require `python-flint==0.9.0`. Set `FLINT_PYTHON` to that Python executable if needed.

## Chapter 13.19 · Discrepancy and inversion

Run `sh research/cyclotomic/character/check.sh "$(command -v gp)"` with Python 3.10+, `python-flint==0.9.0`, PARI/GP 2.19.1 and the pinned Lean toolchain. The [short replay](research/cyclotomic/character/README.md#reproduce) checks cubic Hilbert symbols in both orders, direction sums, 23 Lean results, finite group ring models and three saved split-prime tables. It recomputes all 40 point symbols at the new prime using PARI. Append `--full` to regenerate the new table through 59049 with C++17, threads and unsigned 128-bit integers. Set `FLINT_PYTHON` and `CXX` if needed.

## Chapter 13.18 · Root degrees and primitive directions

Run `sh research/cyclotomic/ninth/check.sh "$(command -v gp)"` with Python 3.10+, `python-flint==0.9.0`, PARI/GP 2.19.1 and the pinned Lean toolchain. The short checks cover local breaks, direction polynomials, supplied split symbols at two primes and 26 Lean results. Append `--full` to rebuild both split-prime transcripts through 6561 and 19683 using C++17 with threads and unsigned 128-bit integers. Set `FLINT_PYTHON` and `CXX` if needed. See the [reproduction notes](research/cyclotomic/ninth/README.md#reproduce).

## Chapter 13.17 · Complementary denominator reciprocity

Run `sh research/cyclotomic/polecarry/check.sh "$(command -v gp)"` with Python 3.10+, `python-flint==0.9.0`, PARI/GP 2.19.1, C++17 with threads and unsigned 128-bit integers, and the pinned Lean toolchain. Set `FLINT_PYTHON` or `CXX` if needed. The [combined replay](research/cyclotomic/polecarry/README.md#reproduce) checks four split symbols through 6561, simultaneous poles through 81, the exact tame root and corrected symbols through 243, and 26 Lean results. The arguments for descent and the distribution of primes are outside Lean.

## Chapter 13.16 · One-sided divisor reciprocity

Run `sh research/cyclotomic/inert/check.sh "$(command -v gp)"` with Python 3.10+, `python-flint==0.9.0`, PARI/GP 2.19.1, C++17 with unsigned 128-bit integers and the pinned Lean toolchain. Set `FLINT_PYTHON` and `CXX` if needed. This checks both auxiliary prime calculations through 729, the divisor sums through 243 and 26 Lean results. Append `--full` to include the inert calculation through 2187. The [scope and reproduction notes](research/cyclotomic/inert/README.md#reproduce) distinguish the residue checks from the global comparison.

## Chapter 13.15 · Corrected parent classes

Run `sh research/cyclotomic/compatibility/check.sh "$(command -v gp)"` with Python 3.10+, PARI/GP 2.19.1, `python-flint==0.9.0` and the pinned Lean toolchain. Use `FLINT_PYTHON` for the interpreter containing python-flint. This recomputes the rational tests, checks the Lean results and compares the saved field outputs through 243. Append `--fields` to regenerate the two local exponent sequences and compare all 52488 rows at the fourth parent. Use `--full` instead to also compare the truncated Robert calculation with the full series. See the [precision proof](research/cyclotomic/compatibility/precision.md) and [scope](research/cyclotomic/compatibility/README.md#reproduce).

## Chapter 13.14 · Descended norm and strict height

Run `sh research/cyclotomic/inverse/check.sh "$(command -v gp)"` with Python 3.10+, PARI/GP 2.19.1, `python-flint==0.9.0` and the pinned Lean toolchain. Set `FLINT_PYTHON` to the interpreter containing python-flint if needed. The [parallel replay](research/cyclotomic/inverse/README.md#reproduce) checks three norm classes by two local calculations and an independent height prediction, the first tower transitions, a rational recurrence through 61 trits and 33 Lean results.

## Chapter 13.13 · Inductive Artin lift

Run `sh research/cyclotomic/pivot/check.sh "$(command -v gp)"` with the 13.12 dependencies below. The [replay guide](research/cyclotomic/pivot/README.md#reproduce) covers two distribution lifts, 720 transfer rows, direct power tests through 81, a separate height comparison and 18 Lean results. Set `FLINT_PYTHON` if needed. The three computations run in parallel.

## Chapter 13.12 · Direct local Artin calculation

Run `sh research/cyclotomic/local/check.sh "$(command -v gp)"` with PARI/GP 2.19.1, the pinned Lean toolchain and `python-flint==0.9.0`. Set `FLINT_PYTHON` to an interpreter with that package if it differs from `python3`. The [replay](research/cyclotomic/local/README.md#reproduce) checks the Wiles trace, regenerates three local power tests, compares the results with the regulator, and runs the auxiliary determinant calculation and Lean checks.

## Chapter 13.11 · The divided pairing and 54 trits

Run `sh research/cyclotomic/numerators/check.sh` with Python 3.10+ and the pinned Lean toolchain. Add `--gp "$(command -v gp)"` for PARI/GP 2.19.1 at precisions 68 and 73, and `--moments` to regenerate the analytic row independently in Python. The [replay guide](research/cyclotomic/numerators/README.md#reproduce) separates the rational-point computation, finite comparisons and open norm identity.

## Chapter 13.10 · Points, Sha at 17 and the global bound

Run `sh research/cyclotomic/comparison/check.sh --gp "$(command -v gp)"` for the [full replay](research/cyclotomic/comparison/README.md#reproduce). The class number check uses PARI/GP 2.19.1 and `python-flint==0.9.0`. Set `FLINT_PYTHON` to the Python executable with that package. Without `--gp PATH` this runs the rational-point tests, Python symbols at 17, real interval bounds, 27-trit comparison from archived inputs and nine Lean checks.

## Chapter 13.9 · Unit and primary bounds

Use `sh research/cyclotomic/independent/check.sh --gp "$(command -v gp)"` for the [full replay](research/cyclotomic/independent/README.md#reproduce), including certificates, two second-layer checks and the 27-trit PARI comparison. Omitting `--gp PATH` retains the pure Python moment calculation, finite layers through 13, C++ sweep, conditional inequalities and 18 Lean checks. For a short calculation run `python3 -B research/cyclotomic/independent/check.py --trits 7`.

## Chapter 13.8 · Descent and signed carries

Run `sh research/cyclotomic/precision/check.sh` for the elementary witnesses, basis search, Lean recurrence and archived comparison. Run `sh research/cyclotomic/precision/check.sh --gp "$(command -v gp)"` to also certify the number field and class group for the 3-descent and recompute the 24-trit comparison. See the [scope and prerequisites](research/cyclotomic/precision/README.md#reproduce).

## Chapters 13.6–13.7 · Signed regulators

Run `sh research/cyclotomic/regulators/check.sh` for the arithmetic, convention checks, Lean certificate and comparison with archived GP inputs. With PARI/GP installed run `sh research/cyclotomic/regulators/check.sh --gp "$(command -v gp)"` for the [full replay](research/cyclotomic/regulators/README.md#reproduction), including the two new exact layers and the ten-trit derivative comparison.

## Chapter 13.3 · Cyclotomic carries

Run `sh research/cyclotomic/check.sh` from the root with the pinned Lean toolchain available. This [separate replay](research/cyclotomic/README.md#independent-replay) compares synthetic cases, exact modular symbols, the next-trit recurrence, the standalone integer certificate and a floating-point check of 9,840 inputs. It does not build the existing Lean project.

## Signed binomial cancellation

The [research note](research/arithmetic/astra/binomial/README.md) gives the hypotheses and precision of each finite test. From the repository root with C++17, GMP and Python 3.10+ run the following in a shell. Set the GMP include and library paths for your installation if needed.

~~~sh
(
  set -e
  out=$(mktemp -d)
  c++ -O3 -std=c++17 exploration/fast_suffix.cpp -I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib -lgmp -o "$out/ghost"
  python3 -B research/arithmetic/astra/binomial/check.py "$out/ghost" > "$out/checks.txt"
  diff -u research/arithmetic/astra/binomial/checks.txt "$out/checks.txt"
)
~~~

An empty diff reproduces the record. The largest $8/7$ example computes through degree 23,409 and compares the normalized powers through relative degree 81. Its reported order 163,377 includes the common monomial order.

## Explore the data

```sh
(cd ternary/pairs && python3 query.py 7,8 63,72 w=1011 w=1022)
(cd ratios/rational && python3 witt.py 8/7 63/40)
```

Keep digit strings as text when importing CSV files. In pairs243.txt, label 244 means any order strictly above 243. Two overflow labels cannot establish an equality.

## Check the symbolic calculation

With SymPy installed, run the weighted polynomial checks.

```sh
(cd ternary/divisibility && python3 blocks.py)
```

## Rebuild larger results

Use a disposable working copy for rebuilds, since some scripts regenerate tables or binaries. The [pair study](ternary/pairs/README.md) documents the longer C++ runs. The [divisibility study](ternary/divisibility/witt-divisibility.md) has its own graph rebuild. The [rational construction](ratios/rational/rational-witt.md) explains the additional GMP and SymPy requirements. Run each script from the directory containing it. The older case studies are preserved as their original archives under [prior](ternary/pairs/prior/).

## Research checkpoint 04c

The [Lean build instructions](lean/README.md#build-and-audit) and [audit record](lean/STATUS.md#verification) are separate from these experiments. From the repository root with assertions enabled, run

~~~sh
python3 lean/tools/zero_search.py
python3 exploration/next_pair.py
python3 exploration/block_identity.py
python3 exploration/descending.py --jobs 4
~~~

The first command reproduces the baseline of 349 words. The second checks the proposed 04d witnesses using integer ghosts. The third needs SymPy and tests the weighted identity for both signs. The last uses only the standard library, checks the incoming graph paths, and computes the discrepancy and the input conditions for 960 selected words. Set the worker count to match the available machine. To compare the full table without overwriting the published data, run

~~~sh
out=$(mktemp)
python3 exploration/descending.py --jobs 4 --csv "$out" && cmp "$out" exploration/descending.csv
~~~

See [sample construction and limitations](exploration/descending.md#how-we-selected-and-checked-the-words) before interpreting the output. These scripts do not rebuild the graph or check Lean proofs.

## Coefficient symmetry after 04e

From the repository root with Python 3.10+ and assertions enabled, run

~~~sh
python3 exploration/symmetry.py --jobs 4 --length 9
~~~

The [search](exploration/symmetry.py) strips the last two digits of each
selected word in `descending.csv` and recomputes the input coordinates.
It also enumerates all ternary prefixes from length zero through the
specified length, retaining leading and trailing zeros. It uses integer
ghost readouts and the proved zero identity to test the symmetry.
The separate predecessor check reconstructs four difference coordinates.
No graph label or symmetry assumption filters the exhaustive sample.
The script reports the first failures and raises an error on unresolved
precision. See [the scope of the tests](lean/STATUS.md#milestone-04e-results).

## Fourth coordinate and consecutive zeros

Run the following with assertions enabled from the repository root.

~~~sh
python3 exploration/block_identity.py
python3 exploration/fourth_coordinate.py --jobs 4
python3 exploration/zero_tail.py --jobs 4
~~~

The SymPy check compares the separate expansions for both signs before
checking the difference through weight 27. The two integer-ghost checks
use the 960 selected rows of `exploration/descending.csv`. They test
[the fourth coordinate](exploration/fourth-coordinate.md) and
[the first four zeros](exploration/silver-ratio.md), respectively.
The shared `difference_row` uses precision $3^k$ for $k$ supplied
coordinates to retain a digit after division by $3^{k-1}$. These finite
checks leave the all-word input inequalities open.

## Fifth coordinate and integral residuals

With SymPy installed, run the following at the repository root.

~~~sh
python3 exploration/block_identity.py
python3 exploration/fifth_coordinate.py --limit 20
python3 exploration/row_checks.py
~~~

The symbolic test now reaches weight 54. The [full sample instructions](exploration/fifth-coordinate.md#reproduce-the-checks) cover 960 recorded words, 80 additional descents and a separate 214-word probe. The [small integral checks](exploration/residuals.md#small-full-degree-checks) compare complete polynomials for primes 2, 3 and 5. They are independent of the Lean audit.

## Ternary coefficients after 05.1

Run these checks from the root with assertions enabled.

~~~sh
python3 exploration/scalar_bounds.py
python3 exploration/scalar_windows.py
python3 exploration/six_seven.py --limit 4
~~~

The [05.2 scalar test](exploration/scalar-bounds.md) checks the first two surviving terms at each index from 1 through 15, for each sign. The second command checks a different comparison involving the substitution $Z\mapsto Z^3$. The [full sixth- and seventh-coordinate instructions](exploration/six-seven.md#reproduction) include the optional accelerator and byte-for-byte reproduction of the 1,040-word CSV.
