# D13 direct measurement: current even code cannot be linearly shortened

**Status:** exhaustive projective line obstruction on an exact 320-word subpopulation; no Lean proof claim, no result about all possible six-row forms on raw X.

- Atlas commit: e11205190e3b1454f0d5f5bb19f906445ddb5986.
- Target: [D13 direct eight-measurement result](https://github.com/berXpert/witt-carry-atlas/blob/e1120519/research/chapter18/duality/review13/README.md). Existing seven even linear forms even.txt, odd square bit b=(X659−X671)^2. The original 1,024-class dataset has inferred bin sizes 364 and 660, each ≤729; capacity does not prohibit six even forms and the same bit.
- External motivation: [Family 389 VII.B §1](https://github.com/openai/math/blob/a2bbc6fd79ca/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.B/paper.tex#L135-L181), distinctions hidden by total rank. Its actual specialization theorem does not apply here.

## Exact obstruction

Regenerated the first 80 initial-zero counts z=0..79 with all four published suffixes (320 actual representative words), using pinned [orbit6/rows.cpp](https://github.com/berXpert/witt-carry-atlas/blob/e1120519/research/chapter18/duality/orbit6/rows.cpp), [D10 scan](https://github.com/berXpert/witt-carry-atlas/blob/e1120519/research/chapter18/duality/review10/verify.py), [D11 canon](https://github.com/berXpert/witt-carry-atlas/blob/e1120519/research/chapter18/duality/review11/generate.py) with its imported functions, and [D13 even forms](https://github.com/berXpert/witt-carry-atlas/blob/e1120519/research/chapter18/duality/review13/even.txt). The bounded generator does not need the full 968-count fixed-tail audit, which is a separate result in the Atlas.

| Square bit | Actual rows | Covered projective directions |
|---|---:|---:|
| 0 | 118 | 1061 |
| 1 | 202 | 1093 |
| Combined | 320 | 1093 of 1093 |

There are 27,204 unordered pairs within bins. The 320-row output has all distinct (seven even readings, bit) combinations. For each same-bit pair, subtract its even code vectors in F3^7 and normalize the first nonzero coordinate to one. Every projective point in F3^7 (there are 1093) occurs, even in the b=1 bin alone. Every linear map F3^7→F3^6 has a nonzero kernel and contains at least one of these lines. Choose its witnessed pair: their six projected even readings agree and their unchanged b agrees. Thus no rank-six linear postprocessing of the existing seven even outputs succeeds on the full D11 family, since it already fails on this subset. This rules out affine postprocessing too. It does **not** rule out new six even forms on raw X or nonlinear recoding. The direct seven-form D13 problem remains open.

The normalized sample SHA256 (row-major uint8, ordered by z and the published silent suffix order) is a1ea40a69ffb201153aad9b3b4654b293f927162313aa6e70679c9fc2caae155. The certificate stores each labeled even code and bit and a pair witness for all 1093 lines. A second implementation verify_d13_certificate.py checks each pair and independently enumerates both bins using only stdlib, independent of NumPy and original generation.

## Replay

Run python3 verify_d13_certificate.py.

For regeneration from the pinned repo checkout, modify a *copy* of orbit6/rows.cpp so the outer loop stops after z=79 and returns normally; all arithmetic stays unchanged. On a machine with C++17/GMP and NumPy, use:

```sh
ROOT=$(git rev-parse --show-toplevel)
TMP=$(mktemp -d)
python3 - "$ROOT" "$TMP" <<'PY'
import sys
from pathlib import Path
root,tmp=map(Path,sys.argv[1:])
s=(root/'research/chapter18/duality/orbit6/rows.cpp').read_text()
s=s.replace('z<2000','z<80').replace('    return 1;\n}', '    return 0;\n}')
(tmp/'bounded.cpp').write_text(s)
PY
c++ -std=c++17 -O3 -pthread -I"$ROOT/exploration" "$TMP/bounded.cpp" $(pkg-config --cflags --libs gmp) -o "$TMP/rows"
"$TMP/rows" > "$TMP/rows.txt"
python3 -B d13-kernel.py --repo "$ROOT" --rows "$TMP/rows.txt" --max-z 80 --certificate "$TMP/actual.json"
python3 verify_d13_certificate.py "$TMP/actual.json"
diff -u d13-certificate.json "$TMP/actual.json"
```

The d13-kernel.py script also accepts the fully generated D11 X.npy via --npy for a fresh full-domain check. For full X it checks the prior D11 parity counts, D13 894 even codes and 1684 presquared signed codes, and derived bin sizes.

**Next:** use the already published D12 descending allocation with six **new** even forms on the raw X coordinates and require distinct codes only within each square-bit bin. The projective obstruction means at least one genuinely new raw direction is needed; merely recombining the seven existing even forms cannot work.
