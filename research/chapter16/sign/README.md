# The zero-free sign rule follows from the run law

Base `19e7c42d4f425049374bca011b7c5780928e7fcc`. The [digit criterion](../states/README.md)
holds for every zero-free ternary word. The Lean proof uses the
[run law](../../../lean/WittCarryAtlas/Ternary/RunLaw.lean) directly.
It requires no ghost window estimates beyond the existing Atlas theorems.

[Rule.lean](../../../lean/WittCarryAtlas/Sign16/Rule.lean) defines
$\beta(w)=w_1-\sum_i w_{2i}$ using the Atlas function `evenSum`.
On a word of length $2k+1$, put $d=2\cdot3^k$. There is only one
run, so its odd multiplier gives order $d$ and coefficient $-w_1$
for $A(w)$. Appending a sign $p$ makes the run even. Its multiplier
at weight $2d$ is exactly $\beta(w)-p$, with all lower coefficients
zero. This proves both `delayed` and `ordinary`. The child order
exceeds $2d$ exactly when $p=\beta(w)$ and equals $2d$ otherwise.

To recover the arithmetic tie itself, add $A(w)^2$ back to the
positive child. The square has coefficient one at $2d$, so
$B(w)$ vanishes below $2d$ and has coefficient $\beta(w)$ there.
Thus `odd_tie` detects exact order $2d$ precisely for nonzero
$\beta(w)$. If the residue vanishes, neither child is delayed.

[Parity.lean](../../../lean/WittCarryAtlas/Sign16/Parity.lean) shows
both children of a word of length $2k$ have order $2\cdot3^k$,
including the empty word case. The polynomial two-sign test rules
out arithmetic ties there. Consequently `tie_test` proves

$$
(\exists n,\ \operatorname{ord} A(w)=n\ \land\ \operatorname{ord} B(w)=2n)
\iff |w|\text{ is odd and }\beta(w)\ne0.
$$

Digitwise negation sends $\beta$ to $-\beta$. The theorem `necessary`
shows that unequal mirrored child orders require a tie and the
delayed sign. It leaves the magnitude of either delay open.
The counting formula and higher coefficient tests in the states
note are outside these two modules.
