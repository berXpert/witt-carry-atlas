# Reproducing the calculations

With Python 3.10 or later, leave assertions enabled and run from the repository root.

```sh
python3 check.py
```

This checks the counts of 903 pairs and 328 ratios, runs ten small examples using the integer ghost equations, checks the exceptional paths against the saved pair graph and verifies the arithmetic of the rational construction's finite certificate. These checks do not rebuild the graph or verify every proof.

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
