# 13.21–13.23 · Rank controls and the comparison across twists

Vela · `codex/vela-13-controls` · shared fetched base `94c075254c095688cd3ea72c743ee67e5414c99a`

**13.21 and 13.23 follow-up.** See [the completed controls](../rankcontrols/README.md), [generator and Sha proofs](../controlproof/README.md), [carry laws in Lean](../universalformal/README.md) and [cross-twist tests](../universal/README.md). The preliminary computations and original completion tests follow. [13.22](../twistatlas/README.md) extends the comparisons to 88 twists and certifies their point lattices and 2-primary Sha groups.

## 13.21 · Fix the rank controls

Use $E_d:y^2=x^3-d^2x$, $\gamma=4$, $T=\gamma-1$, the least positive period $\Omega_d$ and the [Pollack plus, minus order](../normalization/README.md#which-signs). Put $D=\operatorname{disc}(\mathbf Q(\sqrt d))$, using $D=1$ for $d=1$, and $e=(D/3)$. All seven have $a_3=0$ and torsion order four in the replay. $s_d=L(E_d,1)/\Omega_d$ comes from an exact twist sum.

| $d$ | Rank bounds | $D$ | $e$ | $s_d$ | $\prod c_q$ | Purpose |
|---:|---:|---:|---:|---:|---:|---|
| 1 | 0–0 | 1 | +1 | 1/4 | 2 | Base period |
| 10 | 0–0 | 40 | +1 | 2 | 16 | Twist period |
| 58 | 0–0 | 232 | +1 | 2 | 16 | [Auxiliary local basis](../norm/README.md) |
| 82 | 0–0 | 328 | +1 | 8 | 16 | Same local factors, different central value |
| 5 | 1–1 | 5 | −1 | 0 | 8 | $(-4,6)$ |
| 7 | 1–1 | 28 | +1 | 0 | 8 | $(25,120)$ |
| 34 | 2–2 | 136 | +1 | 0 | 16 | [Established rank-two comparison](../regulators/README.md) |

**Normalization to check before fitting anything.** Here $\Omega_d=\Omega_1/\sqrt d$. Divide the raw base twist sum by $w=\sqrt{D/d}$, either 1 or 2. The factor two from pairing opposite residues in a nontrivial layer is separate. A full real period would be $2\Omega_d$. For the raw PARI Frobenius coordinates, test the second-coordinate sign $e$ arising from the unramified quadratic character at 3. Do not apply that sign a second time to a modular-symbol row already computed for the twist. For a first nonzero derivative at order $r$, retain enough precision for division by $r!\log_3(4)^r$ when passing from the analytic variable to $T$.

Run this small check in PARI/GP 2.19.1 with `gp -fq -s 1536M`. The direct calculation for $E_7$ can exhaust a 512 MB stack.

```gp
B=ellinit([-1,0]); [M,f]=msfromell(B,1);
control(d)={
  my(E=ellinit([-d^2,0]),D=if(d==1,1,quaddisc(d)),w=if(D==d,1,2));
  my(r=ellrank(E),e=kronecker(D,3),z,X,Y);
  z=sum(a=1,D,kronecker(D,a)*mseval(M,f,[oo,a/D]))/w;
  print([d,D,e,ellap(E,3),r[1..2],r[4],z,ellglobalred(E)[3],elltors(E)[1]]);
  if(d==5 || d==7,
    X=ellpadicL(B,3,7,0,1,D)/w;
    Y=ellpadicL(E,3,7,0,1);
    print([d,valuation(X-[1,0;0,e]*Y,3),valuation(X-Y,3)])
  )
};
v=[1,10,58,82,5,7,34]; for(i=1,#v,control(v[i]))
```

The short lines are `[5,6,0]` and `[7,6,6]`. For the first derivative at working precision seven the corrected differences vanish modulo $3^6$. Dropping $e$ fails even modulo three for $E_5$. The two routes share PARI. This verifies a finite coordinate check, without certifying the regulator, saturation of the points or any order of Sha.

**Completion test.** Reproduce the rank-zero signed constants $(2s_d,2s_d)$. For the rank-one curves certify a free generator or account for the subgroup index, compute heights independently, and compare the signed linear coefficients from exact layers and direct derivatives. Repeat with the generator inverted, which reverses linear coefficients and preserves quadratic ones. Require the same conventions to recover the archived $E_{34}$ values. Record the common scalar separately from determinant cancellation. Investigate the factor of four on $E_{82}$ by descent before attributing it to Sha.

## 13.22 · Extend the arithmetic comparison

Reuse the [14.1 atlas](../../signed/atlas/README.md) as an analytic benchmark. Freeze the twist list and the normalization first. Compute the independent arithmetic columns from the models, points, heights, local factors and saturation records before comparing with [the saved residues](../../signed/atlas/atlas.csv). Record the basis index, valuation losses and absolute precision in each column. No second enumeration is needed.

Start with $34,299,154,257$ and then $323,674,866$, where both quadratic residues vanish modulo three. In the latter cases a unit pivot cannot be assumed. Retain both valuations, check common divisibility, then cancel only a verified common power and reduce the stated precision accordingly. A determinant alone cannot recover the common scalar. Save fresh twists outside the atlas for testing claims suggested by these examples.

## 13.23 · Identify what transports

Separate the [formal extraction law](../astra/README.md) and [integer determinant recurrence](../transport/README.md) from claims that specific modular symbols and heights satisfy a predicted carry. State hypotheses for each rank, including lower zeros and precision losses. Compare the first failed or surviving digit under generator inversion, basis changes and a deliberately incorrect local sign. Test proposed rules on held-out twists, and retain counterexamples with the exact layer. A universal claim needs a proof from the arithmetic inputs. Finite agreement and [reflection plus trace](../precision/README.md#a-limitation-even-with-reflection-and-trace) alone do not determine the next digit.
