# External knowledge KJ1 · a joint differential cancellation

**Follow-up [KJ2](kj2/README.md).** The sharp common cut is 300.
H and A suffice with either orientation. A simultaneous triple
collision at 299 proves necessity.

## Completed investigation

The [full census](population/README.md) refutes the original order
decoder with three identical Q,N heads and three different depth pairs.
The [sign-adjusted test](signed/README.md) recovers both signed
children on all 245760 parents, allowing either orientation. It uses
the supplied signs, a band of the projected H order and the first
term through degree 108 of $F=1+s h a^5/e^6$ on the measured bands.
[Independent integer ghosts](review/README.md) reproduce all 21 lookup
rows. [Lean](../formal-kj1/README.md) verifies the underlying transport
results separately. See the [roadmap](../ROADMAP.md#kj1--joint-differential-contact).

## Original five-word study

**Result:** an exact, division-free common-parameter covariant and a
five-word replay of its distinguishing orders. Research argument plus
finite certificates; no Lean proof claimed. This supplements Cycle 39,
not a replacement for the later orientation and sharp-window results.

## Source and what was transferred

The knowledge-index experiment retrieved the anonymous GLN repository
at [2e2c0bfdd88e](https://github.com/constantterm/gln/tree/2e2c0bfdd88e),
specifically [JetFiltration, d, m, pos and comp](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/Results/Clauses/Shtukas/Defs.lean#L12-L75).
The useful analogy is to compare two filtrations under one transport
and then measure a joint change in their vanishing. GLN has abstract
characteristic-zero linear filtrations, not these F3 Witt arcs.
No GLN theorem or unverified classification is used in the derivation.

Atlas source: [contact39](../contact39/README.md#what-simultaneous-substitution-retains),
[contact40](../contact40/README.md) and [contact41](../contact41/README.md).
The source-reading experiment pinned Atlas commit
`30aaca2933a585686b52e5520ab3a6c58d940ffb`.
The first two words were already separated in Cycle 39 by individual
derivative quotients. The new object is their composite cancellation,
with a polynomial form that avoids division.

## The joint measurement

Work over a field of characteristic three. Let H, E, A be the graph,
discrepancy and first response, and write h=H', e=E', a=A' for their
ordinary formal derivatives. Assume these are nonzero when dividing.
The two quotients R=h/e and S=h/a have orders 1620 and 1944
on the Cycle 39 controls. Their least positive common multiple is
9720 (6 times 1620 and 5 times 1944). Define

$$
 Q=R^6+S^5,\qquad N=h a^5+e^6.
$$

The polynomial identity is

$$
 Q=\frac{h^5 N}{e^6 a^5}.
$$

This is useful because N uses only multiplication and addition, although
it still needs all three derivative inputs. For any invertible formal
change of parameter $\phi(t)=\alpha t+\cdots$, the chain rule gives
$h_\phi=(h\circ\phi)\phi'$, and analogously for e and a. Both
monomials defining N have differential degree six. Therefore

$$
 Q_\phi=Q\circ\phi,\qquad N_\phi=(N\circ\phi)(\phi')^6.
$$

As $\alpha\ne0$, the factor $(\phi')^6$ is a unit. The orders of
both Q and N are invariant under one common invertible substitution.
The first coefficient of Q scales by $\alpha^{\operatorname{ord}Q}$;
that of N scales by $\alpha^{\operatorname{ord}N+6}$.
Over F3 these leading coefficients are invariant at even orders,
including the distinguishing order below. This sign assertion is
not made for arbitrary odd orders. Differentiation annihilates the
discarded cube degrees, so the measurement is defined on the three
projected inputs. Separate substitutions on the inputs do not give
the common chain factor.

For the two words in Cycle 39,
$$
 R=t^{1620}(1+t^{54}+u t^{72}+O(t^{73})),\qquad
 S=t^{1944}(2+u t^{72}+O(t^{73})),\quad u=1,0.
$$

In characteristic three, R to the sixth power has no correction
before offset 162; S to the fifth power has constant 2 and its
offset-72 coefficient is $5\cdot2^4u=2u$. Hence the constants
cancel and

$$
 Q=2u\,t^{9792}+O(t^{9793}).
$$

In the same pair $\operatorname{ord}h=2457$,
$\operatorname{ord}e=837$ and $\operatorname{ord}a=513$.
The two terms of N meet at order 5022. The identity above proves
$\operatorname{ord}Q=9720+(\operatorname{ord}N-5022)$.
Thus the first word gives N at degree 5094 with coefficient one,
whereas the second is zero through 5094. This represents the same
contact information without dividing formal series.

## Replay from the actual Witt words

The earlier index only exponentiated the reported expansions.
Here [replay.py](replay.py) executes the repository's integer-ghost
solver via the Cycle 38 wrapper, independently reconstructs
$E=sB-A^2$ and $H=A^5B+E^3$ in sparse F3 arithmetic, differentiates,
divides, and verifies the polynomial identity. A is kept below 648,
E below 972, H below 2592. All words have the supplied sign s=1;
relative precision 134 suffices for every first term listed.

| Word | ord Q | leading Q | ord N | leading N |
|---|---:|---:|---:|---:|
| 20 zeros, `12221012112` | 9792 | 2 | 5094 | 1 |
| 19 zeros, `12221012212` | 9828 | 1 | 5130 | 2 |
| `11111012112` | 9792 | 2 | 5100 | 1 |
| `11111012211` | 9831 | 1 | 5139 | 2 |
| `11111012212` | 9828 | 1 | 5136 | 2 |

The second row now has an exact surviving degree, not merely a
lower bound. The three audit controls also give three distinct Q
orders at fixed individual projected heads. This is a witness, not
a population-wide sufficiency claim.

The replay tests all 54 substitutions
$\phi=t(\alpha+\beta t+\gamma t^2+\delta t^3)$ with
$\alpha\in\{1,2\}$ and other coefficients in F3 on each word.
It verifies both transport identities in relative precision 73,
including negative orientation; 270 finite substitution checks.
The all-order transport argument is algebraic, not inferred from
that finite grid. The actual Q and N orders use the longer width 134.

Run from the repository root:

```sh
bash research/chapter18/knowledge-jet/replay.sh
```

Requires Python 3.9+, C++17, pkg-config and GMP. It builds only a
temporary executable, reads the actual words, and compares the
[output](replay.txt) with the saved certificate.

## What this closes and what it does not

* **Closed for these witnesses:** one joint scalar contact order
  distinguishes the two Cycle 39 words, and the three additional
  audit words. The first pair's exact orders are 9792 and 9828.
* **General algebraic lemma:** the order of the homogeneous
  differential polynomial N is invariant under a common invertible
  parameter; Q has the corresponding ordinary substitution law.
  Neither assertion needs a GLN assumption.
* **Not closed:** global recognition, minimum raw readings, a
  decoder for all children, or invariance under independent
  parameters. In particular [Cycle 40](../contact40/README.md)
  already has a full unoriented H,E collision; it also proves
  tangent sufficiency. [Cycle 41](../contact41/README.md) already
  gives sharp two-input cuts. Adding A changes the observation;
  do not count one composite scalar as one raw input.

## Original research handoff (completed above)

1. **Astra Lean:** formalize the homogeneous differential
   transport lemma for a common substitution on formal power
   series, starting with the polynomial identity and the
   order-of-unit multiplication lemma. State hypotheses on
   characteristic, invertible linear term, nonzero derivatives,
   available jet precision and parity for signed invariance.
   Keep a finite jet version and a full power-series version
   distinct; no dependence on the GLN repository.
2. **Researcher:** evaluate N and Q order (and sign only where
   invariant) on the exact 245760-parent Cycle 39 domain,
   separating the cost of acquiring A from the computation.
   First freeze the hypothesis that the relative-72 test
   recognizes H[2268]=1 within the supplied signs x=2,s=1 and
   matching quotient heads; then seek counterexamples and classify
   the other projected-head strata. Compare the full
   Q-order decoder with Cycle 40 and Cycle 41's existing sharp
   cuts, including their published negative controls. If any
   collision remains, publish the pair rather than claiming
   a global decoder. If an input vanishes or has a different
   leading valuation, classify separately instead of forcing
   the Cycle 39 formula.
3. **Review:** independently replay any new collision or sufficiency
   certificate from the integer ghost equations. Only after this
   result is checked promote the appropriate finite-domain claim
   or revise the next investigation.

