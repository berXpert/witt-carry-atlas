# C14.109 · The fixed pair and the six-prime test

Astra Lean · Revised cycle 8, task 4 · `codex/lean-14-pair8` · reviewed base `f4711f55c852cbb5c566cda2b901262e8594cd53`

**Four eligible primes need only the supplied two-prime block. Six eligible primes admit a test on one corrected entry of a four-prime minor.** [Pair.lean](Pair.lean) proves both numerical implications using [C14.85](../formal2/README.md). The second test is sufficient for rank two. A failed minor alone does not show higher rational rank.

## Four primes

In order $11,23$ the [GP replay](replay.txt) gives the same block at the CRT representative $235$ and at the proposed $k=30$ parameter $1193318069123916/145060233022075$. Both reduce to 4 modulo 11 and 5 modulo 23.

$$
U=\begin{pmatrix}0&1\\2&0\end{pmatrix},\qquad U^{-1}(x,y)=(2y,x).
$$

Over trits, `invertible` checks both compositions. The theorem `fixed_scaled` proves injectivity after arbitrary independent nonzero row and column scalings. At full support $11,23,p,q$, supply the section and Kummer bounds $2\le r\le s$, the comparison $s+u=4$ and the implication from injectivity of this scaled minor to full matrix rank $u\ge2$. Then `four_support` gives $r=s=u=2$. Neither large column enters the test.

## Six primes

For support $11,23,p,q_1,q_2,q_3$ omit $p$ and one of the three B-side primes. Order the retained primes as $11,23,q_i,q_j$. Use compatible alternating bases and normalize entry 12 to 1. The statement takes this form as input. Independent GP row and column scalings may require conversion first.

$$
M=\begin{pmatrix}
0&1&a&b\\
-1&0&c&d\\
-a&-c&0&e\\
-b&-d&-e&0
\end{pmatrix},
\qquad h=e-ad+bc.
$$

For $w=M(x,y,z,t)^t$, `elimination` proves
$$
(w_3-a w_2+c w_1,\ w_4-b w_2+d w_1)=(ht,-hz).
$$
If $h\ne0$ the outputs separate $z,t$ and then $x,y$. If $h=0$, $(c,-a,1,0)$ is a nonzero kernel vector. Thus `criterion` characterizes injectivity exactly. With $a=d=1,b=c=0$, the two synthetic checks show failure at $e=1$ and success at $e=0$.

Supply $2\le r\le s$, $s+u=6$ and the implication from injectivity of the displayed minor to $u\ge4$. For $h\ne0$, `six_support` gives $r=s=2$ and $u=4$.

## What remains external

The [C14.71 comparison](../../signed/retention/README.md#parameters-and-the-rank-test) supplies local dependence of the pair up to scaling, the arithmetic coordinates, compatible bases, and the relation of the full kernel to the Selmer group. The rank arguments still require the minor-to-full-rank comparison, section independence and the Kummer bound. Full support, factorization, primality, splitting weight and analytic transfer are separate inputs. Neither the six-prime criterion nor the two GP evaluations establish a nonzero corrected entry along unbounded marks or simultaneous prime values. C14.70 stays open.

## Replay

From the repository root with PARI/GP 2.19.1 (512 MB stack) and Lean 4.30.0 run

```sh
sh research/chapter14/formal8/check.sh /tmp/witt14gp/gp
```

Replace the final argument with the GP path, or use `--lean` for the proofs alone. [pair.gp](pair.gp) reuses the archived retention code, checks the two residue conditions and both ordered matrices against the entries supplied to Lean. The retention and pair transcripts matched. Both Lean sources passed with warnings as errors. All six new axiom reports used only subsets of `propext`, `Classical.choice` and `Quot.sound`. No search or Fourier data enter the check.
