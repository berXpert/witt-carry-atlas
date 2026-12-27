# 18.7 · Four shortest violations

Base `92ef1aaefcf28d789741f2bdb8f623becc19fad2`.
[Forecast](forecast.md) at `51c497e` · [Replay output](expected.txt) · [Family proof](../entrance/README.md)

**Finite exhaustive result.** All 797,160 nonempty ternary words of
length at most twelve give 112 words with $7e=8d$. Four violate
$63J\le d$ for the matching sign. They all have length twelve,
$(d,e)=(378,432)$ and $J=8$. All other signed comparisons obey the bound.

| Word | $\alpha$ | $\beta=\lambda$ | First term of $B^7-\lambda A^8$ |
|---|---:|---:|---|
| 102110220011 | 1 | −1 | $+t^{3032}$ |
| 102110220022 | 1 | 1 | $-t^{3032}$ |
| 201220110011 | −1 | −1 | $+t^{3032}$ |
| 201220110022 | −1 | 1 | $-t^{3032}$ |

The forecast held in its original window of eleven digits. The
extension to twelve, after Astra reported the first examples, refutes
the general prediction. This establishes minimum **word length** for
both signs. Longer words at smaller depth require a separate argument.

## How the search covers all endings

[scan.cpp](scan.cpp) follows every digit from the root, including
initial and terminal zeros. It does not assume safety, the proposed
entrance classification, a pair graph or divisibility of the scale.
For position $i$ the earlier coordinates contribute the polynomial

$$
S_i=\sum_{j<i}3^j z_j^{3^{i-j}}.
$$

Start with $z_0=1+t$. In positive degree $k$ the next digit of the
sum is the reduction of $([k=3^i]-[t^k]S_i)/3^i$ modulo three.
The constant coefficient is the chosen input digit. Contributions
from shared prefixes are saved and restored on descent. Each cubing
raises 3-adic precision by one, so the $r$th power step uses modulus
$3^{r+1}$. A zero digit gives the current readout $A$, and a further
zero gives $A+B$. At leaves the last future sum can be skipped
whenever the first depth alone excludes the current target window.

We tested the following nested windows, with inclusive degree caps.

1. For $d=7g$, $1\le g\le90$, one needs $e=8g$ and relative degree
   $\lfloor g/9\rfloor$ to decide the inequality. Cap 730 covers
   all these terms. A zero through that degree flags a strict violation.
   The scanner uses coefficient zero as a sentinel for that lower
   bound. The first run through length eleven reached 265,719 words.
2. At length twelve, retain **every** word with $d>630$, including a
   vanishing first window. Revisit all 34,424 such words with
   $g\le216$ and cap 1752. None has depth above 1512 or hits the
   ray. The subset run checks its visit count. No depth is unresolved.

[check.py](check.py) remeasures all 112 hits and both signs with
[fast_suffix](../../../exploration/fast_suffix.cpp) through 730 and
packed polynomial powers. The two programs share the ghost equations
and the GMP multiplication routine. For all four violations a separate
[Python implementation](../arcs/check.py) also checks through 440.
Here $A=\alpha t^{378}(1-t^8+O(t^9))$ and
$B=\beta t^{432}(1+O(t^9))$. When $\alpha=-1$, replacing $A$ by
$-A$ leaves $A^8$ unchanged. These finite data supply the hypotheses
of the [conditional Lean calculation](../formal2/README.md).

## Replay

Run `bash research/chapter18/screen/run.sh` from the root with Python
3.9+, C++17 and GMP. Keep assertions enabled. The driver checks the
output by exact comparison. Allow a few minutes.
