# C14.108 · Replay of the fixed-pair proposal

Vela · revised cycle 8, task 3 · `codex/vela-14-cycle8` · base `f4711f55c852cbb5c566cda2b901262e8594cd53`

**The supplied nine examples pass. A fresh search also reaches $k=60$.** This is finite evidence on the parent line. It leaves the uniform existence problem in [C14.70](../../OPEN-QUESTIONS.md#after-the-single-curve-and-specialization-audits) open.

## Arithmetic audit

The 28 December handoff supplied `C14.70-research.md` and `C14.70-replay.zip`. The [nine JSON files and verification scripts](certificates/audit.py) are extracted unchanged. The archive's SHA-256 was `042579a6ea534b25cfd324b4b1148e92d0d2b4e682a86f42b9d27bd0b4d14ea7`. The optional certificate builder and its search heuristics are unnecessary for verification.

* [The verifier](certificates/verify.py) checks the parameter constraints and the exact products $A_h=11p$, $B_h=23q$ by Horner evaluation. The four primes must be distinct. The [second evaluation](certificates/progression.py) uses expanded polynomials. Six fixed-progression files also pass the ternary lift and progression membership checks. The first three files use separate parameters and need only the parent-line tests.
* The 18 primality chains contain **318 elliptic steps**. At each step an affine point on a curve of unit discriminant modulo $N$ is killed by the next recursively certified prime $r$. Every denominator is checked to be a unit. Reduction modulo any prime divisor preserves the operations and the point is nonidentity. For composite $N$ choose a prime divisor at most $\sqrt N$. Hasse bounds the order there by $(N^{1/4}+1)^2\le4\sqrt N<r$, a contradiction. The leaves below $2^{32}$ use exhaustive trial division.
* The [transcript](certificates/results.txt) gives the parameters and individual weights. The labels specify lower targets. In particular $k=24$ gives $3^{25}+3$. The largest supplied example at $j=44481$ gives $3^{30}+3=205891132094652$. An additional discovery check screened each of the six fixed progressions from zero through its archived index with python-flint 0.9.0 `is_probable_prime` on both quotients. All six appear, sometimes after earlier candidates. The witness checks make no minimality claim.

## Independent extension

[extra.gp](extra.gp) lifts by trying successive digits and solves the two residue conditions by stepping. At target 60 it scans $0\le j\le100000$, stopping at the first pair passing PARI `isprime` after a probable-prime screen. It [returns](extra.txt)
$$
j=13131,\qquad s=\frac{443220296811771183010542367326}{73870049240616668865469359619},
\qquad H=3^{60}+3=42391158275216203514294433204.
$$
The [independent arithmetic review](../comparison8/README.md) checks the local inputs. The [C14.71 replay](../../signed/retention/README.md#parameters-and-the-rank-test) gives an invertible two-coordinate minor at these residues, so $2\le r\le\dim\mathrm{Sel}_3\le4-2$. The [transfer](../../signed/excess/README.md#a-reduction-to-unchanged-rank-on-explicit-surfaces) gives both signed degrees equal to $H$. These deductions use Atlas research arguments. [Lean](../formal8/README.md) checks the matrix and conditional dimension step. Neither the primality chains nor the analytic inputs are Lean theorems here.

## Separate trace count for the minimum

The weight-one [minimum](../family4/README.md) asks for two trits on one curve. Its evaluation cannot supply an unbounded sequence. The handoff's C++17 counts reproduced exactly. [exact.cpp](exact.cpp) extends that sieve using a [GP mask](cofactors.gp) to resolve all previously uncertain cofactors.

Let $K=1183119250257$, $D=\lfloor\sqrt K\rfloor=1087712$ and cache every trace through $D\le T\le K$. An index has at most one prime divisor $p>T$, of exponent one. With ascending factor order and early exit, the [C14.96 kernel](../family5/segmented.gp) calls for this trace at $mp$ precisely if $3\nmid m$ and $a_m\ne0$. The cold pass plus the all-residue prefix therefore needs
$$
\pi(T)+\sum_{1\le m\le D,\ 3\nmid m,\ a_m\ne0}
\max(0,\pi(\lfloor K/m\rfloor)-\pi(T)).
$$
Every cached prime occurs as its own index, including 3 only via the prefix. Subtract one without that prefix. Probes, restarts and verification are excluded. The quotient sieve updates counts in descending argument order. Its two arrays contain every needed smaller quotient since $\lfloor\lfloor K/i\rfloor/p\rfloor=\lfloor K/(ip)\rfloor$. The mask agrees with the direct character-sum zero tests through 3000 and all their propagated exclusions. [Both controls](controls.gp) use all residues and $T=100000$. The formula with no unit restriction matches the [measured](../family7/README.md) 1,044,778 and 1,736,026 calls.

| Cache ceiling | Trace calls including prefix | Bytes for packed 32-bit trace values |
|---|---:|---:|
| $D$ | 505,707,366,781 | 339,284 |
| $\lfloor K/256\rfloor$ | 171,960,391,470 | 871,919,988 |
| $\lfloor K/2\rfloor$ | 44,214,567,545 | 90,784,795,772 |

[Full counts](exact.txt) use 651,478 active cofactors. The exact baseline lies within the supplied interval 292,880,234,451–506,084,471,038. Above $K/2$ each prime occurs once, so the final row attains perfect reuse. The payload assumes prime indexing. A real cache also needs an index, validity bits and workspace. Calls vary in cost by prime size. These counts give no measured speedup or revision to the [450-day estimate](../family6/README.md). No full minimum run was launched.

## Replay

Run from the root with Python 3.9+, PARI/GP 2.19.1 and a C++17 compiler.

```sh
python3 -B research/chapter14/family8/certificates/audit.py
sh research/chapter14/family8/check.sh "$(command -v gp)"
```

The first command uses only the standard library. The second includes the first, the archived retention check, the fresh search and both call-count tests.
