# 13.23 · What a signed carry predicts

Vela · `codex/vela-carry-laws` · fetched base `8bc0bc51c0b0faeafdf96f6c5669141868a5282b`

**Given a primitive regulator pair and one analytic coordinate, cancellation determines every digit of the other coordinate.** It does not determine the common scalar from the regulator alone. In the six additional twists below, the local prefactor predicts both coordinates through six trits. The same prediction already fails in the second trit on the rank-zero control 82. All statements about the analytic data here use the [13.21 conventions](../rankcontrols/README.md).

## Two different inputs

1. **From layers to one coefficient.** Fix the order $r$ and require all lower coefficients of the chosen signed series to vanish. Take a compatible representative $P$ modulo the whole product $D$ of the same-parity factors and write $d=D(0)$. Starting at $j=0$, put $v_j=P_j-\sum_{i=1}^j D_i q_{j-i}$. For $j<r$ require divisibility by $d$ and set $q_j=v_j/d$. Return $v_r\bmod d$ without dividing it. The [Lean proof](../universalformal/README.md) works with power series. The [precision analysis](../astra/README.md#precision-for-any-degree) accounts for input trits before division. In particular a canonical quadratic remainder can require an extra constant trit. A new level needs new data. Even $F$ and $F+DT^r$ have the same old representative and distinct next trits.
2. **From a line to a missing coordinate.** Suppose the signed analytic and regulator vectors $A,R$ are known to precision $3^h$ and have the same content $3^s$, $s<h$. Compute $s$ from $R$, divide both by $3^s$, and use a unit regulator coordinate first, choosing plus in a tie. Write these primitive pairs as $(a,b),(x,y)$. For cancellation require $ay-bx=0\bmod 3^{h-s}$. This is equivalent to $b=ay/x$ there. It also recovers a unit $u=a/x$ to exactly that precision. Testing the original determinant only modulo $3^h$ would generally lose an additional $s$ trits. For example $(3,9),(3,0)$ pass the determinant test modulo 27, yet no scalar matches the second coordinate there.

At a partial lift let $m=3^n$, $C=(ay-bx)/m$, and let $(i,j,k,l)$ be the incoming digits in order. Solve
$$
 j(x+mk)\equiv C+iy+al-bk+mil\pmod3.
$$
This is the [determinant recurrence](../transport/README.md) solved for one unknown. Starting at zero with $m=1$ retains the quadratic term for the first step. Update $C$ by exact division as in that recurrence. The predicted digit is unique at every step because $x+mk$ is a unit. The [test](test.py) receives only the pivot stream and the two arithmetic streams for this calculation. It compares the reconstructed coordinate with the saved target afterwards. A failed trit rules out the line at that precision. Success is conditional on cancellation as a prediction rule.

Inverting the generator replaces $T$ by $-T/(1+T)$, multiplying the leading term by $(-1)^r$. The regulator changes by the same factor through $\log_3(4)^{-r}$. A point basis change $U$ scales both regulator coordinates by $\det(U)^2$ by bilinearity and the determinant law, so a unimodular basis change preserves both. Flipping only the second analytic sign instead replaces the primitive determinant, up to sign, by $ay+bx=2ay$ modulo the available power. Its valuation is that of the nonpivot primitive regulator entry when the pivot and scalar are units. This gives the first failed trit **before** the wrong coordinate is supplied.

## Six additional twists

These are tests outside the seven controls and two rank-two samples. We selected small additional ranks zero and one with both signs and searched squarefree $d>2000$, $d\equiv1\bmod4$, prime to 3 for rank-two examples of both signs. No census claim is made. For $E_d:y^2=x^3-d^2x$, take $f=\prod c_q/8$. The prediction $A=fR$ uses the displayed point lattices and ignores possible further arithmetic factors. Each entry is in plus, minus order.

| $d$ | Rank | $(D/3)$ | $f$ | $R\bmod729$ | $A\bmod729$ | Exact levels 1, 2, 3, 4 | Wrong-sign first failure |
|---:|---:|---:|---:|---|---|---|---:|
| 2 | 0 | −1 | 1/2 | (2,2) | (1,1) | 1,1,1,1 | 1 |
| 19 | 0 | +1 | 1 | (2,2) | (2,2) | 2,2,2,2 | 1 |
| 13 | 1 | +1 | 1 | (150,685) | (150,685) | 0,1,6,1 | 2 |
| 14 | 1 | −1 | 2 | (125,633) | (250,537) | 1,0,7,6 | 2 |
| 2113 | 2 | +1 | 1 | (164,462) | (164,462) | 2,0,2,3 | 2 |
| 2201 | 2 | −1 | 4 | (245,595) | (251,193) | 2,1,8,4 | 1 |

[GP](fresh.gp) obtains rank bounds, local factors and points first. It checks saturation at primes below seven, without claiming full saturation. It computes the regulators at working precision 16, repeating after point negation or $(P,Q)\mapsto(P+Q,P)$. It then computes the twisted derivatives at precisions 14 and 17, including the lower zeros modulo 729. The [saved rows](fresh.txt) are the six arithmetic records $[d,r,\prod c_q,R,\text{points}]$ followed by the six $[d,A]$ records. Precision checks apply after division by $r!\log_3(4)^r$ and the period factor, with the factor 3 restored in the derivative conversion. One 1024M stack was insufficient for the derivative sweep. Use 3072M.

The Python replay recomputes the [Bernardi heights](../../signed/unit-tests/README.md#the-height-tie-on-both-samples) independently, using multiplier four, 14 absolute trits before the divisions and binomial index three for six trits of the Frobenius unit. For rank one it uses the [linear formula](../rankcontrols/README.md#arithmetic-calculation-at-rank-one). It also solves the level-32 Manin relations and twists at conductors $9,27,81,243$ for levels 1–4. These give plus, minus modulo three and then plus, minus modulo nine. The lower zeros use the exact central sum at positive rank and [even reflection](../vela/README.md#why-the-double-zero-holds-at-all-levels) at rank two, with root number checked in GP. In each orientation the replay divides out the opposite factors, checks extraction, divides the change of representatives by the old product and checks the [new digit](../astra/README.md#one-more-layer) for steps $1\to3$ and $2\to4$. For 14 a sign mistake on the minus coordinate is invisible at level 2 and changes 6 into 3 at level 4.

## The two older samples

On all [74 rank-two rows](../../signed/unit-tests/README.md) we use archived six-trit analytic pairs and recompute the regulators from points, including interchange and negation. We separately test $u=f$, allowing the previously established [fourfold correction on 1513](../../signed/sha1513/README.md). The [seven controls](../rankcontrols/README.md) are also reduced to six trits for this test. They share 34 with the 74 rows. On 82, $fR=(4,4)$ versus $(16,16)$ fails modulo nine despite determinant zero. The [descent](../controlproof/README.md) independently identifies a 2-primary contribution of order four.

| $s$ | Plus pivot | Minus pivot | Trit precision after division |
|---:|---:|---:|---:|
| 0 | 47 | 18 | 6 |
| 1 | 4 | 3 | 5 |
| 2 | 2 | 0 | 4 |

The nine simultaneous delays require the last two rows. After division the deliberately wrong sign first fails at trits 1, 2, 3, 4, 5 on 37, 27, 7, 1, 2 twists respectively. On 1154 and 1561 it survives **four** primitive trits. The [transcript](replay.txt) reports $s$, pivot index (0 plus or 1 minus), and valuation (one less than the first failed trit). The experiments do not prove an arithmetic law for all twists or the exact scalar on 34.

## Replay

From the root use Python 3.10+, PARI/GP 2.19.1 and the [pinned Lean and Mathlib setup](../universalformal/README.md).

~~~sh
sh research/cyclotomic/universal/check.sh "$(command -v gp)"
sh research/cyclotomic/universal/check.sh "$(command -v gp)" --full
~~~

Both commands include 13.21, the six descent checks, the cross-twist replay, [14.9](../../signed/selmertransport/README.md), the earlier Hesse comparison and the new Lean proofs. The full version regenerates both new GP tables. The older rank-two analytic pairs are archived inputs in both modes. To regenerate those use the [original](../../signed/quartic/README.md) and [second interval](../../signed/unit-tests/README.md) instructions.
