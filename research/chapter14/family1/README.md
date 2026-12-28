# Cycle 1 · Task 3 · Where simultaneous excess three occurs

Vela · `codex/vela-14-cycle1` · reviewed base `e3e891459c6ff0aee17ff70e0726c35a382574c0`

Write $e_s=\lambda^s-H$ with the full split weight. Only the first of the two
[C14.75 examples](../../signed/excessone/README.md#two-exact-examples-in-the-full-family)
attains $(e_+,e_-)=(3,3)$. Neither is a [prime triple](../../signed/fixedrank/README.md#an-infinite-rank-two-family).

## Implications

```text
Smooth rational F_T, good trace zero at 3
  ├─ C14.76 → κ_s ≥ H+1, strengthened to H+2 when v₃(T+16)=6
  ├─ C14.77 → outside finitely many parameters, κ_s ≤ H+1
  │           requires eligible primes >5 over both T=0 and T=−25
  ├─ original triples → independent unramified classes at the rational level
  │    → κ_s ≥ H+2 → full image and signed comparison → λ^s ≥ H+2
  │    → even degrees and odd H → odd e_s ≥ 3 (C14.74)
  └─ two other parameters → descent and reduction → rank two
       → with period lattice and signed row certificates → C14.75
```

For the triples the local tests at 2 and 3 separate the two sections,
and the auxiliary multiplicative prime of type I₁ supplies the image input.
In [C14.76–77](../../signed/sectiondivision/README.md) the bounds are
algebraic. Passing to the analytic inequalities uses full 3-adic image.
The two-fibre necessity concerns excess **at most one**. It does not
exclude excess three with a single mark.

## Parameter and sign checks

For $T=729c/N-16$ both numerators $729c-16N=4\ell^3$ are positive
and both denominators negative. The triples require $T=\ell^3p/n^2>0$.
Both examples have $v_3(T+16)=6$, a single eligible split prime of type
$I_3$ and no other rational Tamagawa 3-part.

| $(c,N)$ | Conductor | $\ell,H$ | Layers $(+,−)$ | Raw orders minus opposite degrees $(+,−)$ | Excess |
|---|---:|---|---|---|---|
| $(4,-367)$ | 602329208 | 13, 1 | 3, 2 | $10-6=4,\ 6-2=4$ | (3,3) |
| $(100,-8107)$ | 232530200 | 37, 3 | 3, 4 | $12-6=6,\ 30-20=10$ | (3,7) |

The reduction probes at (23,37) and (23,53) respectively give independence
modulo three. The two isogeny descent images each have dimension at most
two by the tests modulo 1024 and 625, giving rank at most two.
The four orders are below their respective precisions (20,6) and (20,60).
Their interpretation uses the [period argument](../../signed/excessone/README.md#certifying-the-surviving-units),
including Chi–Liu–Nie v2 on the optimal Manin constant and the isogeny
bound justifying the doubled integer grid. The direct analytic calculation
does not need equality with the signed Selmer dimension.

## Replay and remaining test

With PARI/GP 2.19.1, Python 3.13.9 and python-flint 0.9.0, from the root
with those executables on PATH, run

```sh
sh research/signed/sectiondivision/check.sh "$(command -v gp)"
FLINT_PYTHON=python3 sh research/signed/excessone/check.sh "$(command -v gp)" --full
```

Both matched without discrepancy. The short excess replay also passed
using saved Fourier accumulators. The full replay regenerated all four
with the 1024M stack and cutoffs $3^{n+1}B$, $B=98170,60996$ respectively.
It checked all eleven dyadic rows through $H=4782969$. The division replay
checked the four degree-nine specializations at $a=2$, elimination and
descent on the auxiliary curve. The discovery scan was skipped. The
period input and the geometric finiteness proof remain outside these checks.

For arbitrarily large $k$, is there an original triple with $H\ge3^k$
and a nonzero coefficient at $H+3$ in **each** signed reduction?
C14.74 already excludes all earlier degrees. A finite test must reach
strictly past that index in each sign. A missing coefficient beyond the
precision cutoff gives no evidence of vanishing.
