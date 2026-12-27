# After cycle 10 · How close is a synthetic cohomology of Witt carries?

[Chapter 18](../README.md) · [Next questions](../ROADMAP.md) · [Rank checks](expected.txt)

**Cycle 20 update.** [Synthetic Cohomology of Witt Carries I](../synthetic/README.md) develops the comparison and transport results proposed here. The following assessment records the state at cycle 10.

**Ready for a local definition and a first comparison theorem.** The
strongest starting point is the problem of lifting a measured child to
a parent. Here a class detects a digit, and a second complex separates
ambiguity from inconsistency. The complexes below are proposals with
elementary proofs. They do not yet give a theory of successive carries.

The distinction matters in this example. There are 59,049 formal
solutions of the lifting equation at the first cutoff, but at most
eight first parent jets in any one raw fiber of the word census.
A useful next theorem must explain some of that gap.

## 1. A class that reads a digit

Use exclusive precision N and let $J_N=\mathbf F_3[t]/(t^N)$.
Consider the two-term complex in degrees zero and one

$$
 C_N=[J_{\lceil N/3\rceil}\xrightarrow{F}J_N],\qquad F(x)=x^3 .
$$

This is linear over $\mathbf F_3$. Its degree-zero cohomology vanishes
and $H^1(C_N)=J_N/FJ_{\lceil N/3\rceil}$ has dimension
$N-\lceil N/3\rceil$. Frobenius sends the monomial basis to precisely
the multiples of three. Truncation and substitution by any series
with zero constant term commute with F. Invertible substitutions
therefore preserve vanishing of classes.

The child supplies the distinguished class $[E]$. Differentiation
identifies $H^1(C_N)$ with the image of the derivative in
$J_{N-1}\,dt$, by the same monomial calculation. The use of $N-1$
is essential for differentiation to be well defined. This is a
quotient by cubes, distinct from de Rham cohomology. [Lean](../formal10/README.md)
checks the truncated cube criterion and parameter invariance.
The complex and its interpretation here are written mathematics.

**Comparison on actual words.** For every tie of orders $(486,972)$
with trigger s and incoming digit b,

$$
 [E]\ne0\text{ in }H^1(C_{1250})\quad\Longleftrightarrow\quad b=s.
$$

This follows from the [grandparent identity and finite exclusions](../differential10/README.md)
and the [source classification](../source9/README.md). The class
is defined before choosing the answer. In the 1,344 unit suffixes,
668 of the 672 matching digits are already visible at $N=1245$.
The other four become visible by $N=1250$. All 672 opposite digits
still have zero class there. The extended calculation covers initial
zeros separately. The shorter test needs extra early observations.
This result does not price the class as one raw probe.

There is a limit to cross-scale comparison. Pullback along $t\mapsto
t^3$ from precision N to $3N$ annihilates **every** degree-one class.
Thus an identification across scales cannot simply be cubic pullback.
For a genuinely appended pair the [grandparent calculation](../differential10/README.md)
instead predicts the first visible degree from the previous response
and a sign, within its stated range.

## 2. A carry-specific complex for partial observations

Fix a consistent early child window at this depth. The digit is known,
and [parent reconstruction](../formal9/README.md) supplies A through
404. Observe E through 1244. Let g be known modulo $t^m$, for
$729\le m\le759$. Write $I[a,b)=t^a\mathbf F_3[t]/(t^b)$.
Choose lifts $A_0,g_0$ of the observations and put

$$
 K_m=\left[
 I[405,415)\oplus I[m,759)
 \xrightarrow{\ \delta\ } I[1215,1245)
 \right],\qquad
 \delta(a,h)=s a^3+g_0h.
$$

Here A denotes the first parent response. All three intervals are
forced by $E+g^2=sA^3$ and $\operatorname{ord}g=486$. Indeed
$A=A_0+a$ and $g=g_0+h$ satisfy the identity through 1244 exactly when

$$
 \delta(a,h)=E+g_0^2-sA_0^3.
$$

This uses $2=-1$ and $h^2=0$ at the chosen precision. The residual
vanishes below 1215 by early consistency. Changing lifts changes the
residual by an image and leaves the differential unchanged. The use of
ideals makes the construction equivariant for order-one substitutions,
with the base observations transformed at the same time.

* $H^1(K_m)$ contains the residual class. Its vanishing is equivalent
  to existence of a formal lift of this equation.
* $H^0(K_m)$ acts freely and transitively by translation on the set
  of lifts whenever it is nonempty. It measures freedom left by
  the equation. Additional Witt identities and realizability by
  words impose further restrictions.

**Precision law.** Write $r=m-729$. Multiplication by $g_0$ identifies
the h summand with the last $30-r$ target slots. In the first r slots
Frobenius occupies offsets $0,3,6,\ldots$ below r. Hence

$$
 \dim H^0=10-\lceil r/3\rceil,\qquad
 \dim H^1=r-\lceil r/3\rceil,\qquad
 \chi=739-m.
$$

For fixed consistent input, increasing m gives a subcomplex with
one-dimensional quotient in degree zero. The exact sequence is
$$
 0\to H^0(K_{m+1})\to H^0(K_m)\to I[m,m+1)
 \to H^1(K_{m+1})\to H^1(K_m)\to0.
$$
Each newly supplied g coefficient either removes a degree of freedom
or adds a consistency condition. In particular $g_{729}$ removes
the first freedom. It determines $A_{405}$, which [actual examples](../lift10/README.md)
show cannot always be recovered from the preceding window in an
unknown parameter. At $m=729$ the kernel dimension is ten, giving
$3^{10}$ lifts. At $m=759$ the kernel vanishes and there are twenty
independent consistency conditions. [check.py](check.py) computes
ranks at all 31 cutoffs, tests two substitutions on basis vectors
and checks the unit census. Run `python3 -B check.py | diff -u expected.txt -`.

The Euler characteristic here is a linear dimension count. It is
independent of the word. The arithmetic enters through the residual,
the filtration and the comparison with realizable histories. In
particular this count does not give the [optimal 19 probes](../probes/README.md)
or the normalized contact J.

## 3. What the external analogy asks of us

The four OpenAI preprints provide useful benchmarks. The statements
below describe the authors' claims and the role of each construction.
They are not dependencies of the Atlas proofs.

| Benchmark | Atlas assessment |
|---|---|
| [I · Construction and Riemann–Roch](https://github.com/openai/math/tree/main/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026) uses lengths and Euler characteristics to read spectral information. | A filtered class reads a digit at a proved depth. The dimension formula above still measures precision alone. |
| [II · Comparison](https://github.com/openai/math/tree/main/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026) compares diagrams of complexes with arithmetic localization maps. | We have comparison of a class with an arithmetic predicate. A comparison preserving consecutive Witt transitions is missing. |
| [III · Periods, heights and regulators](https://github.com/openai/math/tree/main/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026) relates pairings and determinant data to arithmetic quantities. | Normalized leading terms are available. We lack a natural pairing that produces them from these groups. |
| [IV · L-functions of abelian varieties](https://github.com/openai/math/tree/main/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026) uses comparison data to address orders and leading values. | The 56 silent comparisons and five [independent precursor tests](../beyond10/README.md) supply targets for an explanation of contact. No analogous global formula is proved. |

## 4. The next decision

Introduce the construction as **a local cohomology model for Witt
carry recovery**, with the two comparisons above as its first tests.
Reserve the broader name until it explains something about composition
of carries. The following would justify that step.

1. Construct an operation for one genuine unit pair on filtered classes
   or complexes. Show it respects composition for two consecutive
   pairs. Include the 50 failures of the scaled short rule as tests.
2. Give a criterion for realizability of a formal lift using additional
   ghost equations. Predict a restriction on the observed eight-jet
   maximum before running a new census. Treat actual word fibers as
   sets until closure under addition has been demonstrated.
3. Derive a contact order or leading sign from a natural class or
   pairing. Test on the remaining 51 level-seven words with independent
   arithmetic measurements. Defining a vector space whose dimension
   is the already computed J would supply no such prediction.

A useful first milestone is the first item plus a single new, verified
prediction from the second or third. The comparison work can proceed
without introducing a global arithmetic surface or assuming an analogue
of the Birch and Swinnerton-Dyer conjecture.
