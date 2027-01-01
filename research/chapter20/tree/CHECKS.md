# Reproduce the arithmetic tree checks

Base `2131bbe633af15925602d6932e2a8b29bc2cec40`. From the repository root on 64-bit Linux, use Python 3.11+, NumPy, Node, Bash, g++ with OpenMP and GMP development headers. Keep assertions enabled.

```sh
cd research/chapter20/tree
lean lean/AddressKernels.lean
bash replay/run.sh
bash replay/run.sh full
```

## Additional F9 replay for 35

Use the [separate zero-pattern checks](astra-zero-memory/CHECKS.md) to regenerate the arithmetic graphs, the uniform and typical-mask estimates, and the finite comparisons at both centers. They start from `ff62d4bd`. The [review record](astra-zero-memory/review.md) specifies what remains conditional. The default replay below still tests the earlier graph.

## Original arithmetic tree replay

The default run leaves generated tables and executables in a temporary directory and removes it on exit. The full run repeats those checks and regenerates the large tables, which can take tens of minutes. Use Lean 4.30.0 separately. See [formal scope](lean/README.md).

| Evidence | What the check establishes |
|---|---|
| `ringcheck.py`, `pagecheck.js` | All pairs of slopes at each width through five by series substitution, plus the 81-wide interactive application with a simulated DOM. This does not test visual layout. |
| `certify.py`, `discr.py`, `checkswitch.py` | Reproduce [all 81 rows](replay/certified.csv), the two matrix orders for zero and sample phase transitions. The matrix-power and arbitrary-switching arguments are in [sections 2–3](35-inside-35.md). |
| `unit.cpp`, `unit1.cpp`, `limits.cpp` | Print the two local base checks, the first programmed step and finite residual comparisons. The convergence argument in section 4 is analytical. Relative offsets from the programs use ordinary units. |
| `bound.py`, `check_graph.py`, `maskcert.py` | Check the 48/39/43 packing, the exact vector inequality with 160 iterations and the [mask output](replay/newmasklog). The labeled transition graph `latest.npz` is an input. Each row of A gives successors on 0, 1, 2 with −1 for a missing edge. z is the entry. These checks do not establish the local lemmas or reconstruct the graph from Witt coordinates. |
| `detector.cpp`, `small.cpp` | Check the polynomial detector for k=6 through 12 and reproduce the 9,459 reduced words by SHA-256. The bounds in section 6 justify reducing arbitrary suffixes. The joint sentinel (156,126) is a precision cutoff. |
| `long.cpp`, full run | Generate the two orders for every word, shortest first, with a dash for the empty word. Verify the depth-13 table for 737 by SHA-256 and check every pair. The historical depth-12 overlap was compared separately during [review](gold-review.md). |

See [Astra's review](astra-review.md) for the independent recurrence and [the guide](README.md) for earlier historical experiments. Scripts named in historical field notes may belong to the original exploratory bundles. The commands above are the supported replay scope for this integration.

## Endpoint agreement through eleven

The full run also generates profiles for four-trit seeds 4, 16, 22, 5, 7 and 35, and seven-trit seeds 730 and 947. Each of 265,720 rows includes the same extension in both runs. Compare successful multipliers exactly as fractions, regardless of earlier failures. The intersection keeps a label only if both operands succeed with the same multiplier.

| Target | Intersection | Successful labels | Differences |
|---|---|---:|---:|
| 22 | 16 and 5 | 247,944 | 0 |
| 22 | 16 and 7 | 247,944 | 0 |
| 35 | 730 and 947 | 153,270 | 0 |

Every success of 4 also occurs with the same label at 22. This extends the earlier endpoint experiments by one digit. No induction or identification with the strict tree is assumed.
