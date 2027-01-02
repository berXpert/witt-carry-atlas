# Evidence and reproduction

[Results](README.md) · [Signed recurrence review](signed-review.md) · [Graph and label review](graph-review.md) · [Astra Lean handoff](lean-handoff.md)

The integration base is `7c91cbed57000bd261484ec819092edbd95a63ec`. The arithmetic starting point is [the zero-memory investigation](../astra-zero-memory/README.md). The 15 notes are stage reports. Their tables may describe earlier graphs. The archive preserves intermediate scripts and data, including historical copies of the notes. Use the current reviews for corrections and scope.

## Replay in isolation

From this directory, with Python 3.11 or later, NumPy and Bash, check the [bundle](Entropy-729-replay.zip) and extract into an empty temporary directory. Keep Python assertions enabled.

```bash
set -eu
python3 -c 'import hashlib,pathlib; assert hashlib.sha256(pathlib.Path("Entropy-729-replay.zip").read_bytes()).hexdigest()=="d6eb49f01866b6b52675ae0acc60aaa690171b387c87494e3de2721bceed515a"'
out=$(mktemp -d)
python3 -m zipfile -e Entropy-729-replay.zip "$out"
cd "$out"
bash runentropy.sh
```

The scripts call `python` and expect it to be Python 3. The default replay uses stored graph arrays, coefficient tests and search logs. It checks growth, the exact weighted inequalities, delay, finite hazards, signed graphs, endpoint controls, sample construction and label witnesses. To regenerate the large calculations in the extracted directory run `DEEP=1 bash runentropy.sh` with C++17 and GMP development libraries. Earlier stages have their own replay scripts. The deep mode is not a direct two-place census of all continuations.

| Check | Evidence | Limit |
|---|---|---|
| Signed leading terms | `familyproof.py`, `compare.cpp`, `diffs.py`, independent endpoint tests | Direct series through generation seven, induction uses the pair lemma |
| Polynomial columns | `entropy.py`, `shortentropy.py`, `checkwords.py` | Finite exponents and endpoint checks, no all-depth arithmetic equivalence |
| Strict graph | `build192.py`, `checks.py`, `census192.py` | 11,774 minimized states, 624 universal omissions at length 20 |
| Weighted waiting | `crossing.py`, `delay.py`, `hazard.py` | A fixed crossing and graph rejection statistics |
| Product decoder | `census729.py`, `labels729.cpp`, `upper729.py` | Sampled two-parameter classes supplied, separate labels at each place |

Astra Researcher reconstructed the reduced graphs. The independent graph review checked the spectral inequalities and rebuilt both width-six label searches. Astra Lean reviewed the formal boundary. No new Lean results are claimed. The full arithmetic bridge, uniform failure estimates and dimension one remain open.
