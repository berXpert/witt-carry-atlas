# Discoveries from formalizing Witt carries

[Research map](RESEARCH.md) · [Lean status](lean/STATUS.md) · [Open questions](OPEN-QUESTIONS.md) · [04d handover](exploration/HANDOVER.md)

The first research checkpoint covers milestones 01–04c at [5f66fa6](https://github.com/berXpert/witt-carry-atlas/commit/5f66fa6e129d6fa021df41bdae3e780f316d48cf). The most useful distinction concerns the two branches that exchange 12 and 13. Both reach a product of order 37. Only one keeps it as the first term of the next change.

## What the proof milestones established

| Stage | Finding | Source |
|---|---|---|
| 01 | Polynomial order is the lowest nonzero degree. A zero polynomial has infinite order. At a finite tie over the ternary field exactly one sign cancels. | [Order](lean/WittCarryAtlas/Algebra/Order.lean) · [Sign](lean/WittCarryAtlas/Ternary/Sign.lean) |
| 02 | The response depends on earlier coordinates. The padded inputs of a word and its zero extension coincide, but their readout positions differ. The empty ternary word gives $-X-X^2$. | [Response](lean/WittCarryAtlas/Witt/Response.lean) · [Experiment](lean/WittCarryAtlas/Witt/Experiment.lean) · [Empty](lean/WittCarryAtlas/Ternary/Empty.lean) |
| 03 | Appending a digit reduces to one Teichmüller carry. In base three, $A(wb)=B-bA^2$ for either nonzero digit. Unequal child orders characterize a **finite** tie. | [Append](lean/WittCarryAtlas/Witt/Append.lean) · [Recurrence](lean/WittCarryAtlas/Ternary/Recurrence.lean) · [Children](lean/WittCarryAtlas/Ternary/Children.lean) |
| 04a | A finite ghost table can certify coefficients of the genuine sum. At the parent 1 the child coefficients at degrees 4 and 5 are $1-b$ and $-b$. | [check_sound](lean/WittCarryAtlas/Certificates/Ghost.lean) · [branch_coeffs](lean/WittCarryAtlas/Examples/SmallWords.lean) |
| 04b | The first difference between two repeated continuations is governed by two pure powers and a higher mixed term. At prefix 10 the first difference is at degree 12. | [Siblings](lean/WittCarryAtlas/Ternary/Siblings.lean) · [Paired branches](lean/WittCarryAtlas/Examples/PairedBranches.lean) |
| 04c | The complete separation law includes the equality case. The zero children have pairs $(13,36)$ and $(12,37)$. An exact auxiliary-coordinate criterion characterizes the proposed order **and sign** rule for $d>e$. | [Zero continuations](lean/WittCarryAtlas/Examples/ZeroContinuations.lean) · [Difference row](lean/WittCarryAtlas/Ternary/Difference.lean) · [Criterion](lean/WittCarryAtlas/Ternary/ZeroPrediction.lean) |
| 04d | Both nonzero children of `10110` have $(26,36)$ and both of `10220` have $(24,36)$. The two sibling pairs first differ in their $B$ coefficients at degrees 52 and 48 respectively. | [Next pairs](lean/WittCarryAtlas/Examples/NextPairs.lean) · [Sharp separation](lean/WittCarryAtlas/Ternary/Siblings.lean) |

The [recorded build and audit](lean/STATUS.md#verification) cover 121 public theorems and 17 definitions or abbreviations. The checked coefficient range matters. Vanishing through a finite cutoff gives a lower bound on the order, even if the polynomial could be identically zero.

## Two siblings, two mechanisms

[How 12 and 13 trade places](exploration/siblings.md) follows both branches through degree 13, then compares the sources of 36 and 37. It includes the exact separation law, the coefficient table and the role of the Witt difference row.

## Where the second responses separate

The [04d checkpoint](lean/STATUS.md#milestone-04d-results) is commit
`9de50844c0dcb3552e5c8c75ea473480b8e63666`. For every ternary word with
finite $d>0$ and finite $e$, Lean proves that $B(w1)-B(w2)$ first appears in degree $\min(4d,2d+2e)$.
Its coefficient is $-1$ except at $d=e$, where it is $+1$.
This makes the earlier agreement bound exact. It also explains why checking
only the digit-1 child through degree 36 suffices for each of the two pairs.
The general proof uses the 04b sibling identity and the first-coefficient
product rule. The examples use the 04c parent witnesses and two checked
tables. No new package or descending-word hypothesis is required. All
four predictions in the handover were confirmed.

## What the next experiment found

[Descending pairs and the first discrepancy from a cube](exploration/descending.md) studies $C-A^3$ in 960 selected words with $d>e$. In this sample the discrepancy first occurs at degree $7e/2$. The note derives a **conditional** explanation using a two-digit expansion checked by symbolic arithmetic. These new results are outside the Lean audit.

The remaining question is whether the needed input restrictions and order bound follow from reachability. Arbitrary Witt vectors allow freely prescribed difference coordinates, so the word hypothesis matters.

[Measurements](exploration/descending.csv) · [Reproduction instructions](CHECKS.md#research-checkpoint-04c)
