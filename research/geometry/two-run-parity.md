# Two-run parity: a much smaller exception class

Baseline: 09a34950224bb718a14eb4dfaad9b80845bf3e57. Astra Researcher derived the bounds below; Vela reviewed the reductions and replayed the capped census separately. This is a research argument, not a new Lean result.

For \(w=1^a2\,1^b2\), let \(d_c=\operatorname{ord}_s A_w(c+s)\). [Reflection](../../geometry/three-points.md) makes the first orders at 0 and \(-1\) equal, so the question is whether \(d_0=d_1\).

The [completed classification](two-run-excess-review.md#equality-criterion) resolves the remaining class in this earlier reduction.

## The centered run bound

Let \(b_i\) be the constant output at \(t=1\), \(q_i(s)\) the output minus its constant, and \(D_j\) the scalar ghost difference of [the three-point derivation](../../geometry/three-points.md#center-an-all-ones-input). Then the consecutive centered ghost subtraction gives \(q_i\equiv G_i(0)\) with
\[
G_i(j)=D_{i+j-1}(1,s)-D_{i+j-1}(-1,s)
-\sum_{1\le u<i}D_{i+j-u-1}(b_u,q_u).
\]
In particular \(G_{i+1}(j)=G_i(j+1)-D_j(b_i,q_i)\), the run-phase update. By the scalar first-term bounds \(G_1(j)\) has weight \(H(j+1)\), phase \(-1,+1\) on even, odd \(j\), where \(H(2k+1)=2\cdot3^k\), \(H(2k+2)=4\cdot3^k\). This is the leading phase of an initial virtual digit 1. The balanced carry at \(t=1\) gives \(b_1,\ldots,b_{|w|}=(-1)^a,0,1^b,-1\), where the exponent denotes repetition. Applying the same leading-weight induction as for the origin to the two virtual runs therefore gives
\[
d_1\ge H(a+1)H(b+1).
\]
Write \(C=(1,(-1)^a)\) and \(D=(1^b,-1)\) in repetition notation, and let \(\lambda\) be the [run multiplier](../../ternary/orders/run-law.md). The coefficient at the centered bound is
\[
\lambda(C)^{H(b+1)}\lambda(D).
\]
The second run raises the entering coefficient to an even power. For \((a,b)=(0,0)\) the two multipliers are \(-1,+1\), giving \(+1\) at degree four. This [sign correction](astra/g4-g5/README.md) preserves the nonvanishing test.

The origin has one run with weight \(H(a+b+2)\). If at least one length is odd, the centered bound is \(4/3\) times the origin weight. Thus any odd-run equality requires the origin coefficient at its weight to cancel.

At odd total word length, the origin multiplier is minus the first digit and cannot cancel. For both runs odd, write \(m=(a+b+2)/2\), \(h=(a+1)/2\) and \(q=3^{m-1}\). The origin multiplier is \(1-(m-4)=5-m\) because the two digits 2 both occupy even positions. Consequently \(m\equiv2\bmod3\) is necessary.

## One term farther than the canceled coefficient

In this last class the earliest possible next term at the origin is
\[
[t^{14q/3}]A_w=h \pmod3.
\]
For the coefficient calculation, use \(x_i=w_{2i}\) and \(\mu_i=1-\sum_{\ell\le i}x_\ell\). An odd prefix of length \(2j-1\) starts with \(-t^{2\cdot3^{j-1}}\). Its first possible correction, at \((8/3)3^{j-1}\) for \(j\ge2\), comes from the internal even/odd and odd/even splits and has coefficient \(K_j=\sum_{i<j}(x_i-\mu_i^2)\); \(K_1=0\). The direct scalar term for the full odd prefix has no intervening degree (the scalar second-exponent bound). At even length \(2m\), only odd/odd splits transmit those corrections at \(14q/3\); Frobenius and the squaring coefficient give \(-\sum_j x_jK_j\). The direct next degree is at least \(5q\); the other splits cost at least \(16q/3\), so there is no contribution between the canceled weight \(4q\) and \(14q/3\). With \(\mu_m=0\), reversing the order of summation gives
\[
-\sum_{i<m}(x_i-\mu_i^2)\mu_i
=\sum_{i<m}(1-x_i)\mu_i=h .
\]
Only \(i=h\) contributes in the last sum, and \(\mu_h=-h\) in \(\mathbb F_3\).

It follows that if \(h\not\equiv0\bmod3\), then \(d_0=14q/3<16q/3\le d_1\). The only odd-length possibility left is \(a\equiv5,\ b\equiv3\bmod6\). In this class the virtual run multipliers are \(1+h\) and \(h-m\): the first run's even digits are all \(-1\), and the second run's even sum is \(m-h-2\). Both multipliers equal \(+1\), so \(d_1=16q/3\) with sign \(+1\). The task is now a **strict upper bound** for \(d_0\) in this one class, not a search over all words.

## Checks and boundaries

Run `node research/geometry/two-run-parity.mjs` for Vela's replay: 66 pairs \(a+b\le10\), inclusive through degree 730, independently centered and checked for exact ghost division. Both orders are measured for 52 pairs. For three one-sided censoring cases, the measured order is below the other's cutoff, proving inequality. The 11 pairs on the \(a+b=10\) shell are unresolved **by that replay**. Eleven measured equalities all have even runs; five are new versus the earlier 28-pair census. Some equalities have opposite leading signs; the claim concerns orders only.

Astra used cutoff 1700 to resolve the full triangle through \(a+b=10\), finding one more equality \((0,10)\), with leading terms \(+s^{972}\) and \(-s^{972}\). Vela's [second replay](two-run-parity-extended.mjs), with rolling ghost powers and all divisions checked, confirmed all 66 decisions, all 12 equalities, and the three eligible cases on the first two shells:
 
| \((a,b)\) | leading term at 0 | leading term at 1 |
|---|---:|---:|
| \((5,3)\) | \(-s^{411}\) | \(+s^{432}\) |
| \((5,9)\) | \(-s^{10953}\) | \(+s^{11664}\) |
| \((11,3)\) | \(-s^{10953}\) | \(+s^{11664}\) |

Run `node research/geometry/two-run-parity-extended.mjs --targeted` to include the three eligible cases. The last two use inclusive cutoff 11664. In this narrowed class the first unchecked shell is \(a+b=20\). The two nontrivial shells suggest testing a coefficient just above \(5q\), rather than immediately expanding the entire next shell. That pattern is a lead, not a bound.

Parity is still only a proposed necessary condition; \((2,2)\) already disproves sufficiency.
