# 15.1 · Reconstruction at infinity

[Chapter plan](../README.md#151-reconstruction-at-infinity) · [Lean proof](../../../lean/WittCarryAtlas/Geometry/Reconstruction.lean) · [Declaration map](../../../lean/STATUS.md#milestone-151-results) · [Signatures and axioms](audit.txt)

Astra Lean started `codex/lean-15-1` at fetched `origin/main` revision `ab77e8d99a9894a47e1c21fc389733509bce8e9e`. The proof and audit are in `7dc53542cc97bc3f18d59dccf8390eb1865f7679`. The namespace is `WittCarryAtlas.Geometry.Reconstruction`.

## What is proved

Let $p$ be prime and let $w,v$ be words of the same length $m=n-1$ over $\mathbb F_p$. A list index $k$ corresponds to Witt slot $i=k+1$. Set $D=D(p,n,i)=p^n-p^i-(p-1)(n-i)$ and $\Delta=A_w-A_v$. If the words agree below $i$, then
$$
\deg\Delta\le D,\qquad [t^D]\Delta=(-1)^{n-i}(w_i-v_i).
$$
Lean uses `natDegree` in the bound, so it also covers $\Delta=0$. At the first unequal digit, `first_difference` proves nonvanishing and exact degree $D$. With $N=p^n-1$, `infinity_order` proves that $u^N\Delta(1/u)$ has order $p^i-1+(p-1)(n-i)$.

For the next digit, use any reference word of the same length with the recovered prefix and a zero at that digit. The theorem `recover_digit` gives
$$
w_i=(-1)^{n-i}([t^D]A_w-[t^D]A_v).
$$
This works even for $w_i=0$. The selected degrees strictly decrease in $i$. The map from $m$-tuples of letters to $m$-tuples of selected coefficients is bijective, including $m=0$. Any injective transcript of $q$ field elements on those inputs requires $q\ge m$, by counting. These are exact fixed-length statements. They impose no runtime bound for computing the reference responses or accessing a coefficient.

## Proof checks

Lift digits to their least nonnegative representatives. In the integral ghost equation write $X_j,Y_j$ for the two output coordinates and $\delta_j=X_j-Y_j$. At $j=i$, locality gives the constant digit difference. At every $j\ge i$, the individual polynomials have degree $d=p^j-1$ and leading coefficient $-1$. Given $\deg\delta_j\le e$, telescoping the difference of $r$th powers bounds its degree by $(r-1)d+e$ and gives coefficient $r(-1)^{r-1}[t^e]\delta_j$ there. This identity also handles a vanishing boundary coefficient.

For $r=p^{n-j}$ and $e=D(p,j,i)$, the loss below $D(p,n,i)$ is $p^{n-j}-1-(p-1)(n-j)$. It is positive for $j\le n-2$. After the common strict prefix cancels, only $j=n-1$ and the diagonal contribute at the target degree. Cancelling $p^n$ over $\mathbb Z$ gives multiplier $-(-1)^{p-1}$ per step. Replacing this integral multiplier by $-1$ for every prime would fail at $p=2$. Reduction gives $-1$ in every prime field, since $(-1)^{p-1}=1$ there.

[Audit.lean](Audit.lean) specializes the theorems to empty words, the binary pair `0` and `1`, the ternary pair `10` and `12`, and the shared example. For `11211112` minus `11112112` it proves degree 19644, coefficient $+1$ and order 38 at common endpoint 19682. The baseline's endpoint 19683 adds one to that order. The formal results have no finite cutoff and use neither of the parallel research investigations.

## Replay

Use the [pinned toolchain](../../../lean/README.md#build-and-audit). Run from the repository root with Python assertions enabled.

```sh
python3 check.py
python3 research/chapter15/baseline/check_reconstruction.py
cd lean
lake build WittCarryAtlas.Geometry.Reconstruction
lake build
lake env leanchecker --verbose WittCarryAtlas.Geometry.Reconstruction
lake env lean ../research/chapter15/formal/Audit.lean > /tmp/witt-15-1-audit.txt
cmp ../research/chapter15/formal/audit.txt /tmp/witt-15-1-audit.txt
lake env lean Audit.lean
```

The module build passed with 1,934 jobs and the full default build with 2,420 jobs. The module kernel replay passed. The chapter audit covers one definition and ten theorems. Only `propext` occurs for `D`. Each theorem has exactly `propext`, `Classical.choice` and `Quot.sound`. The output matched [audit.txt](audit.txt) byte for byte. The separate historical audit passed for the existing 2,055 declarations. Regenerating all 2,066 signatures from the umbrella import matched the [status file](../../../lean/STATUS.md#exact-signatures) after removing blank separators. The new proof and audit passed the shortcut scan. The root quick checks passed with Python 3.9.6 and 3.13.9.

The separate [finite baseline](../baseline/check_reconstruction.py) passed for 268 words and 5,788 same-length pairs. It uses complete responses through lengths 5, 4, 2 and 2 for primes 2, 3, 5 and 7 respectively. For the shared example it uses the reversed coefficients through degree 39 inclusive. With Python 3.13.9, the five further [library regressions](../../../lean/README.md#build-and-audit) also passed, including the 1,456 nonzero extensions.
