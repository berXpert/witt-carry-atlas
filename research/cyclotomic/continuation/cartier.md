# 13.20 · Resume Cartier separation

Astra Researcher · `codex/astra-13-cartier` · fetched base `94c075254c095688cd3ea72c743ee67e5414c99a`

**Open.** The separate `codex/vela-elliptic` pilot is at `153a4ee40218205bfbee8221e78ccc047bd9078d` under `research/geometry/vela/elliptic/`. This note records how to resume that branch. Its code remains on the pilot branch. This finite-field question is independent of the BSD scalar.

## Target and units of order

Use $E:y^2=x^3-x$ over $\mathbf F_3$, $\omega=dx/y$, and $T_a=(a,0)$ for $a=0,-1,1$. Let $A_w(x)$ be coordinate $|w|+1$ of the Witt sum $(1,w,0,\ldots)+[x]$. Read $w=1^{2h}2\,1^{2(k-h)}2$ from low to high, with $1\le h<k$ and $k\equiv0,1\bmod3$. At $T_a$ put $s=x-a$. Then $s^3-s=y^2$, $s=-y^2+\cdots$ and $\omega=dy$. By [G4](../../geometry/two-run-excess-review.md#equality-criterion), $A_w(a+s)$ has order $m=4\cdot3^k$ at all three centers, so $A_w\omega$ has order $2m$ on the curve.

Write $\mathcal C(A_w\omega)=Q_w\omega$ for Cartier on meromorphic differentials. For $p_i=[s^i]A_w(a+s)$, $p_{-1}=0$, put
$$
 c_a=\operatorname{ord}_s Q_w(a+s)
     =\min\{j\ge0:p_{3j-1}\ne p_{3j+1}\}.
$$
Indeed $\omega=(s^3-s)ds/y^3$, so Cartier extracts $[s^{3j+2}]\big((s^3-s)A_w(a+s)\big)$ and takes $1/y$ outside. The new order on the curve is $2c_a$. By [reflection](../../../geometry/three-points.md), $A_w(1+s)$ is even and $Q_w(1+s)$ is odd. Thus $c_0=c_{-1}$. **Prove $c_0<c_1$ or give a counterexample with both first unequal pairs.**

## Evidence and limits

The census covers all 36 placements $1\le h\le k\le8$. All 16 eligible cases pass. For $k=3,4,6,7$ the observed minimum gaps $c_1-c_0$ are $5,23,167,527$. The pilot computes both centers through degree $8\cdot3^k$ inclusive and compares pairs only through $\lfloor(8\cdot3^k-1)/3\rfloor$. Its second implementation expands two words at all three points through $(y^2)^{163}$ inclusive. The replay below matched the archived output using the original implementations. This is a repeat run, with no independent proof or Lean certificate.

| Word | $(c_0,c_1)$ | Lesson |
|---|---|---|
| `11211112` | $(47,53)$ | At zero the pair $(1,1)$ at $j=46$ cancels, then $(0,2)$ survives. |
| `11112112` | $(46,51)$ | Moving the first 2 changes the survivor even at fixed $k=3$. |
| `1122` | $(6,5)$ | An empty second run reverses the inequality. |
| `112112` | $(17,17)$ | At $k=2$ the original orders are unequal and the new orders tie. |

## Next reduction

Remove the common power first. Write $A_w(a+s)=s^m U_a(s)$ with $m$ as above. Since $3\mid m$, the coefficient rule gives
$$
 Q_w(a+s)^3=s^m\big(-U_a'(s)-(s^3-s)U_a''(s)\big).
$$
This follows by taking half the second derivative of $(s^3-s)A_w(a+s)$ in characteristic three. Compare the two bracket orders for $h=1,2$ and $3\mid k$ first. A boundary $j$ where the zero-center residual pair differs and every one-center residual pair through $j$ agrees suffices. Preserve the cancellation between the two terms. A vanishing prefix alone gives only a lower bound.

For a next numerical check, $k=9$ allows $h=1,\dots,8$. The previous window would require degree $157464$, above the [driver](../../../geometry/three_points.cpp) limit $65535$. Audit convolution bounds or use truncated local computations before extending. Keep the full sign pairs and inclusive cutoffs.

## Replay without switching branches

From the repository root with Python 3, C++17 and GMP, run the following in a shell with pipeline failure checking. Omit the Homebrew paths if GMP is on the default search path. The historical object must be available locally. The first comparison guards against a changed driver.

```sh
set -eu
set -o pipefail
p=153a4ee40218205bfbee8221e78ccc047bd9078d
dir=research/geometry/vela/elliptic
out=$(mktemp -d)
echo "$out"
git diff --exit-code "$p" HEAD -- geometry/three_points.cpp exploration/fast_suffix.cpp
c++ -O3 -std=c++17 -I/opt/homebrew/opt/gmp/include -L/opt/homebrew/opt/gmp/lib geometry/three_points.cpp -lgmp -o "$out/points"
git show "${p}:$dir/cartier.py" | python3 -B - --driver "$out/points" > "$out/replay.txt"
git show "${p}:$dir/results.txt" | diff -u - "$out/replay.txt"
wc -l "$out/replay.txt"
```
