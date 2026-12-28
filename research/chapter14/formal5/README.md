# C14.97 · Lifting four residual coordinates into the radical

Astra Lean · Cycle 5, task 4 · `codex/lean-14-scope5` · reviewed base `9bbacc3f80a0f0da3b9930f557f477ace2288886`

**A zero Schur complement on four residual coordinates rules out every two-coordinate deletion**, including deletions from the forced block. [Lift.lean](Lift.lean) proves the implication over trits and invokes [C14.93](../formal4/README.md) on the full pairing.

## Supplied hypotheses and proof

Write the block action on columns as
$$
M=\begin{pmatrix}U&C\\ D&W\end{pmatrix},\qquad
L(v)=(-T C v,v).
$$
Here $T$ can be the inverse of the forced block. The `Blocks` structure needs only $UT=1$ and preservation of negatives by $U,D$. The hypothesis `ZeroSchur` is $Wv=DTCv$ for every $v$. The hypothesis `Models` says that vanishing of both block rows on $x$ implies $B(y,x)=0$ for all $y$. The [pairing laws](../formal3/README.md) include symmetry of vanishing, so this gives membership in the left radical.

* `injective` recovers $v$ by restriction of $L(v)$ to the four residual coordinates.
* `radical` proves that the forced row $-UTCv+Cv$ and residual row $-DTCv+Wv$ both vanish.
* `failure` passes the resulting injection of four trits to `Chapter14.Projection.four`. Even ten distinct radical vectors suffice to obstruct projection to two trits.

## Nonzero coupling control

The example takes two forced and four residual coordinates. Let $P$ select the first two residual coordinates and $J(a,b)=(b,-a)$. Use
$$
U=J,\quad C=JP,\quad D=P^tJ,\quad W=P^tJP.
$$
The pairing on $(u,v),(u',v')$ is the determinant of $u+Pv$ and $u'+Pv'$. Lean checks the pairing laws, block compatibility, zero Schur complement and failure for every deleted pair. For $v=(1,0,0,0)$ both $Cv$ and $Wv$ have second entry 2. Omitting the forced correction gives pairing 1 with the second forced basis vector. The lift supplies forced coordinates $(2,0)$.

## Weight-16 application and replay

At [C14.86 index 17306](../rank3/README.md#finite-test-and-remaining-support), supply the invertible six-prime block, the zero residual Schur complement and the pairing in compatible dual bases. The proof then applies with six forced coordinates. The [12334 row](../rank3/replay.txt) has nonzero Schur complement and falls outside this implication. The GP entries, support, changes of basis, identification with the Selmer group and rational rank remain external.

Run from the repository root with Lean 4.30.0 and `Std`.

```sh
sh research/chapter14/formal5/check.sh
```

The replay builds C14.89 and C14.93 in a temporary directory and checks the lift with warnings as errors. All four new axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. No GP or Fourier inputs enter this check.
