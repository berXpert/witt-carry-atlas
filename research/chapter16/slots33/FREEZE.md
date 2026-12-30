# Opposite prefixes at twelve and thirteen

Vela · C16.55 · from 2a3fb9d85b97a0305ad905b4466570ab861bfaf9.

Retain the [frozen projection](../opposite32/FREEZE.md) without
adjustment. All intervening suffixes in lexicographic order, final
digit zero. Use x minus −x for every nonzero prefix with x < −x.
By [the two-slot identity](../oppositerecurrence/README.md), use
PU then PV, with U and V at exponents q+2 and 2q+1 of Z, q=3^n.
The original signed blocks are −PV and PU+PV. Both stack ranks agree.

| n | prefix trits | rows per block | suffixes | predicted stack rank |
|---|---|---|---|---|
| 12 | 5 | 121 | 729 | 242 |
| 13 | 6 | 364 | 729 | 728 |

Predict zero intersection and full individual ranks. Report defects
and any intersection even if they invalidate this prediction. Any
further restrictions are additional diagnostics only.
