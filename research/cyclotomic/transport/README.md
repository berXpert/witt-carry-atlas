# 13.8 · A ternary recurrence for signed cancellation

Astra Lean · `codex/lean-13-8` · fetched base `fbad094348bf6ee1baacd4371e45fe3d5f1919c1`

[Carry.lean](Carry.lean) proves an all-precision equivalence for coherent integer lifts. For the first trits of $E_{34}$ it predicts **one specific next analytic minus digit** from the other inputs. Matching this prediction to the actual analytic digit at every level remains an arithmetic problem. The finite replay uses the [13.7 data](../regulators/README.md).

## The carry

At precision $n \ge 1$ write $m=3^n$, $p_n=(a,b,x,y)$ with $A=(a,b)$ and $R=(x,y)$, plus first. In a coherent stream $p_{n+1}=p_n+m d_n$ where $d_n=(i,j,k,l)$. Integer representatives can be signed. For canonical representatives the four digits lie in $\{0,1,2\}$. Set $\Delta(p)=ay-bx$ and $L(p,d)=iy+al-jx-bk$. Direct expansion gives

$$
\Delta(p_{n+1}) = \Delta(p_n) + mL(p_n,d_n) + m^2(il-jk).
$$

Suppose cancellation holds through $n$ and write $C_n=\Delta(p_n)/m$. Then cancellation holds through $n+1$ exactly when

$$
C_n+L(p_n,d_n)\equiv0\pmod 3.
$$

The new carry is computed by **exact integer division**

$$
3 C_{n+1} = C_n + L(p_n,d_n) + m(il-jk).
$$

The quadratic term drops out of the one-digit test. It still contributes to later carries. Likewise, $C_n$ depends on the representatives. The success or failure of the test is invariant when the lifts describe the same residues at both precisions, by the expansion and [13.7 lift lemma](../cancellation/README.md).

## All-precision statements

* `all_iff` proves that cancellation at every level is equivalent to the first-level test and every one-digit test. Induction starts with $3\mid\Delta(p_1)$. At each step, divisibility already established makes the carry an exact quotient. The converse follows by reducing the expansion at each level.
* `recurrence` gives a second equivalent certificate. It requires integers $C_n$ with $3C_1=\Delta(p_1)$ and the displayed update for every $n\ge1$. Induction then gives $3^nC_n=\Delta(p_n)$ exactly. In particular the certificate needs no determinant evaluation above level one.
* `signed_iff` specializes to the first trits $(2,0,1,0)$. The base case holds automatically and these trits persist under lifts. Thus $L\equiv 2l-j\pmod3$. The criterion becomes

$$
\boxed{j\equiv C_n+2l\pmod3.}
$$

* `sharp` proves that, with the other three digits fixed, this unique choice modulo 3 succeeds and increasing it by one modulo 3 fails. The plus digits can affect subsequent carries. No finite prefix forces exact cancellation.

For streams representing elements of $\mathbb Z_3$, zero at every precision is equality to zero in the inverse limit. Lean treats the integer congruences. Identifying a stream with the analytic and height constructions requires additional input.

## Finite checks and controls

At four trits $p_4=(47,69,64,75)$ gives $C_4=-11$. The actual fifth digits $(0,0,1,1)$ pass because $-11+2\equiv0\pmod3$. Ignoring the carry would reject these digits and accept the failing zero extension (`fifth`).

[replay.py](replay.py) reconstructs the minus coefficient by the recurrence from $A^+,R^+,R^-$ and $b_1=0$, then compares it with the archived $A^-$. The ten canonical carries are

$$
0,\ 0,\ 10,\ -11,\ -11,\ -11,\ -399,\ -2586,\ 0,\ 0.
$$

It recovers $44538\bmod 59049$. Omitting the quadratic term in the update predicts $555$ instead of $69$ modulo $729$, the first disagreement at trit six. This reuses the same data and supplies no new precision. The [exact symbol computation](../regulators/README.md) reaches five trits. The remaining five come from overconvergent calculations.

Even cancellation at every precision together with the observed ten-trit prefix cannot force the exact scalar 2. For $R=(3304,22269)$ take $A=(2+3^{10})R$ as integers. The determinant is exactly zero and the ten-trit residues agree with the archive, yet the plus coordinate differs from $2R^+$ modulo $3^{11}$ (`alternate_scalar`). This logical control leaves the next trit of the curve open.

## Reproduction

From the repository root run

```sh
(cd lean && lean --version && lean -DwarningAsError=true ../research/cyclotomic/transport/Carry.lean)
python3 -B research/cyclotomic/transport/replay.py
```

The standalone file imports only `Std`. With the repository pin Lean 4.30.0, all 16 `#print axioms` checks used at most `propext`, `Classical.choice` and `Quot.sound`. The existing Atlas Lean project is unchanged.
