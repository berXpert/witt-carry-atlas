# Four-step discrepancy multipliers

Base `0bd679ca31f6d7133ccf098f25177ccd6ec6448f`. Conditional research
proofs for the **positive suffixes** in [the return panel](../returns/README.md).
No exclusion of other suffixes is asserted. The boundary $m=3d$ must
be separated from the second regime.

Write a for the fast sign, b for −a (the delayed sign), and
$E=B+aA^2$ of order m at a tied root w of depth d. In normalized
suffixes 2 means a, 1 means b, and r,s denote arbitrary signs.
Use [transfer windows](../transfer/README.md), and $O(h)$ for order at
least h. Assume

- Basic windows $W_0>3d$, $W_1\ge9d$, $W_2\ge12d$.
- Short regime $5d/2<m<3d$. Require stronger $W_0\ge6d,W_2\ge18d$
  except for b00s.
- Long regime $3d<m<4d$. For 0a0b additionally assume
  $C-A^3+A^5=O(6d)$.

| Suffix | Regime | Sorted orders | Larger-order gap multiplier |
|---|---|---|---:|
| 0a0b | both | $8d,12d+m$ | 1 |
| 0baa | short | $12d,14d+m$ | 1 |
| aa0b | short | $12d,17d+m$ | 1 |
| aabb | short | $18d,20d+m$ | 1 |
| b00s | short | $4m,5m$ | 5 |
| brss | short | $18d,15d+3m$ | 3 |
| b00s | long | $12d,6d+3m$ | 3 |
| b0rs | long | $18d,9d+3m$ | 3 |

Subtract on equal-depth mirror roots satisfying the same hypotheses.
For short b00s the smaller-order gap is also four times the root gap.
The unequal larger orders certify a failure when the root gap is nonzero.

## The branch through b

Use the [unit and zero identities](../transfer/README.md). At wb write
$A=E$, $B=J$, $C=K$. Then $J$ has order $3d$ since its leading term
is the original A cubed. Also $K=E^3+O(9d)$ by the shifted first window,
with ghost reduction cutoff at least $9d$.

At S=wb0 or wbr write $X=A(S),Y=B(S)$. In both cases
$C(S)=J^3+O(12d)$. Indeed $G_2(S)$ agrees with $G_3(wb)$ below
$9m$ by the zero correction or the unit correction (weight 6 for
the latter, so use $6m$ instead). The latter ghost agrees with
$\phi G_1(wb)$ below $\min(W_2,21d)$. Reduction of J after tripling
is valid below $9m$. The orders below ensure the C reduction cutoff
exceeds $12d$. In the strong case with a unit r, one may instead use
the first window at S, at least $18d$, to conclude
$C(S)=X^3+O(18d)$ directly.

For S=wb0 we have $X=E+J$, $Y=K-EJX$. Put $h=\min(m,3d)$.
Then X has order h, Y has order at least $3h$, and
$C(S)-X^3=-E^3+O(12d)$. At S0 put $H=X+Y$, $I=C(S)-XYH$.
Then
$$I-H^3=-E^3+O(12d)+O(5h).$$
Moreover $C(S0)=O(9h)$ since $W_1(S)\ge\min(27d,9m)$,
$G_3(S)$ agrees with $\phi G_1(S)$ there, and shifting past zero
costs at least $9h$. The [repeated-sign formula](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
gives
$$A(S0ss)=-H^2(I-H^3)+O(6h).$$
Since $3m<4h$, this has order $2h+3m$. Switching the final
sign gives order $4h$, proving both b00s rows.

## Two more units

For S=wb0 in the long regime, or S=wbr in the strong short regime,
X has order $3d$. For the latter case $X=J-rE^2$ and
$Y=K+rE^4+O(5m)=E^3+O(9d)$.
Append signs u,v to S. Put $P=Y-uX^2$ and $Z=A(Suv)$.
Then $B(Suv)=P^3+O(24d)$ by the unit identity at Su, since
$W_1(S)\ge27d$, P has order $6d$ and $B(Su)$ has order $9d$.
In the long case $Z=X^3-E^3+O(12d)$, so
$B(Suv)+uZ^2$ has first term $uX^3E^3$ of order $9d+3m$.
The other child has order $18d$.

In the short case take u=v=s. Cancellation of the fourth powers gives
$$Z=X^3-X^2Y+O(15d).$$
Thus $B(Sss)+sZ^2=Y^3+sX^5Y+O(24d)$.
The second term wins since $9m>15d+3m$, proving the brss row.

## Fast and zero blocks

The [transfer theorem](../transfer/README.md) applied twice gives
0a0b. Its corrected auxiliary hypothesis holds automatically in the
strong short case because $C-A^3=O(6d)$ and $m<3d$.
In the long case an easy certificate is $w=v0c$ with c a sign,
$D=d(v)=d/2$, $e(v)\ge2D$, $W_0(v)>3D$, $W_1(v)\ge8D$,
$W_2(v)\ge12D$. Indeed the second-step scalar comparison there gives
$C(w)-A(w)^3+A(w)^5=O(12D)$ using only these bounds and the tie at w.
The computation uses $A(v0)=A(v)+B(v)$ and
$A(w)=-cA(v)^2+cA(v)(B(v)+cA(v)^2)+O(4D)$.

In the strong short regime the [unit pair formula](../unitstates/README.md)
with aa gives $P=aA^2+E$,
$Z=A(waa)=A^3+A^2E+O(5d)$ and $B(waa)=P^3+O(8d)$.
Hence $B(waa)-aZ^2$ starts with $aA^5E$ at $5d+m$.
The new depth is $3d$, fast sign b, strong windows persist and
$5d+m$ is strictly between $15d/2$ and $9d$. Repeating or transferring
proves aabb and aa0b.

For 0baa, put $X=A(w0b)$ and $F=B(w0b)-bX^2$. The transfer
expansion for the other sign yields
$X=-bA^2+O(3d)$ and $F=bA^6+A^4E+O(7d)$.
At this intermediate tie $D=2d$, the fast sign is a,
$C-X^3=-X^5+O(6D)$ by the corrected scalar comparison and
$W_1\ge9D$. Set $P=aX^2+F$. The unit identities now give
$Z=A(w0baa)=X^3+X^2F+O(6D)$ and
$B(w0baa)=P^3+aP^4+O(9D)$. Therefore
$$B(w0baa)-aZ^2=aX^5(F+X^3)+O(9D).$$
The parenthesis starts with $A^4E$, giving order $14d+m$.

## Stress test

Run `python3 research/chapter16/multipliers/check.py /tmp` with the
existing atlas1 through atlas13 census. [Results](results.txt) list
regime, suffix group, strong-window flag, matches, misses and the
first counterexample if present. Both orientations are counted.
Every tie of lengths 1–9 passed the basic window test. All 1,026
strict long ties passed the extra ancestor check and all 7,182 long
predictions matched. All 900 short predictions under strong windows
matched. The short b00s check also passed on the weaker sample.

At equality the first failure of the naive long extension is
`1011001`, predicted (48,60), observed (52,62). The two terms in
$X=E+J$ can tie. Across equality roots the b00s and b0rs groups
missed 4,036 of 9,132 readings. Also `101221102` shows why dropping
the stronger short windows is unsafe. The aa0b prediction (144,237)
becomes (144,234).
