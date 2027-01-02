# The real Hahn branch at degree 123

Exact finite computation for the Atlas reduction. Application to the limiting profiles assumes the signed seed comparisons and the Hahn boundary reduction. No Lean claim. No conclusion for the 18 nonreal descendants or all orders.

## Replay

Linux x86-64, Python 3.12.16, NumPy 2.3.5, libgmp.so.10, g++ with OpenMP. Run with assertions on. In this directory use one of

    sh replay.sh         # rebuild P,B from the two centered seeds
    sh replay.sh seeds   # also regenerate and byte-compare the seeds

The last mode is slow. The two generated result archives contain integer arrays, indexed by A,V,R,d and half-grid position for P and by A,V,d and position for B. The logs include elapsed seconds. The solver stages also write temporary work files. Generated arrays and compiled code live in a temporary directory removed at exit. The included seeds were generated from scratch with seeds.py, adapted from the Atlas driver. There are 1706 W and 474 Y entries. The generator uses the two k=11 words and three inverse steps through absolute degree 123. The first W exponents by denominator are 1, 5/3, 19/9, 289/27 and 6931/81.

## Results

Use d³=d+1 and coordinates (1,d,d²). The degree-15 coefficient was (0,0,0) on both grids. For R_j=R_0+jT^116 with zero normalized constant at j=0, the degree-123 coefficient is U+jV+j²W. Here V in the interpolation formula is a readout, distinct from the lower Hahn generator.

    U=(2,0,1)   V=(0,1,2)   W=(2,2,0)

| j | coefficient | trace from 27 | trace from 729 | constants solving x³-x=C |
|---|---|---|---|---|
| 0 | 2+d² | 2 | 1 | none |
| 1 | 1 | 0 | 0 | d, d+1, d+2 |
| 2 | 1+d+2d² | 1 | 2 | none |

Thus the absolute trace on the larger field is 1-j. Summation gives zero even though two fail. Each j stands for three d conjugates with the same trace. Three incoming branches survive and give nine outgoing choices through 123. The latter form three Frobenius orbits indexed by the new constant minus the early d. This is a finite return of the equation x³-x=1. It does not establish a recurrence. F27 suffices for these normalized coefficients. The original substitution uses i²=-1 in F729.

## Residual controls

| working precision | old grid | old raw order | initial f27 | final f27 after 262 loss | L²b+a raw |
|---|---|---|---|---|---|
|4000|321|321/2|241/2|7477/2|8001/2|
|4200|401|164|241/2|7877/2|8401/2|

Orders are lower bounds. The early f evaluation loses 10, giving safe bounds 301/2 and 164. The late f residual is evaluated again after Newton updates. The square check is against the computed derivative arrays. Even using the same conservative 262 loss leaves both checks strictly above 3032. These are residuals for the retained equations. Missing outer terms beyond degree 123 are immaterial through the stated boundary, so the extra precision does not extend the absolute result. The two early truncations can change the chosen positive tail of R and individual quotient arrays. Compare actual branch coefficients.

## Arithmetic and extraction

real.py adapts hahn_trace.py. Use A³=T²(1-A), V³=T⁴(-1-A+A²-TA+V) and a separate R³=T²³²R+B where B=T²³²G15 L15³. The weights are 2/3, 4/3, 232/3 and 0 for A,V,R,d. Unit exponents use a fresh power q of three with q ord(x-1) beyond the cutoff. The 1-unit inverse and square root use exponents q-1 and (q+1)/2. The late forcing is P=G81 L³ with L²=-a/b. The compiled transform performs integer convolution modulo 23068673 with power-of-two padding. Each unreduced coefficient is bounded by 4·81·n below that modulus. Separate direct and six-product field operations are compared exhaustively. test.py also checks the fast cube against ordinary multiplication.

Set X=A/T, Z=V/T², Y=R/T^116 and H=B/T^348. X and Z have strictly negative support. A term T^(k/2) X^a Z^v has lower bound k/2-(a+2v)/3 and upper bound k/2. After raising H to the ninth power, every retained monomial is either strictly negative or strictly positive by these bounds. Both programs check this, including absence of a scalar constant. Write H^9=Hminus+Hplus. Then

    Y_j^9 = N + J + j
    N³-N=Hminus,   J=-sum over i>=0 of Hplus^(3^i).

N has strictly negative support and order -348. J has strictly positive order. This split keeps the contributions of fractional exponents that move onto the half-grid under cubing. Cubing at a requested index k reads index 3k. Inferring a zero from k not divisible by three would be invalid.

For X^a Z^v N^r the constant is zero except for 1. Cube and reduce using N³=N+Hminus. The terms with the same r are triangular in (v,a), with scalar diagonal (-1)^a. For negative k the same monomial at 3k is earlier. Thus inverse cubing gives all needed half-grid coefficients, starting below the lower support bound. No positive-index recurrence is used.

* moments.py computes the normalized negative moments, convolves with J via GMP and six products, and descends by taking ninth roots of moments of ninth powers. It evaluates the three readouts at degrees 3032, 2916 and 2800. Its positive cutoff 57000 in half-indices exceeds 54576 plus the N deficit 696 and all lower basis shifts.
* direct.py independently constructs the split from B^9 in A,V coordinates. It forms the cubed negative monomials before coefficient extraction, with schoolbook field convolutions. It substitutes each J+j into P^9 at R_j^9=T^1044(N+J+j) using the integer transform and reads degree 27288, then takes the ninth root by cubing. The 1500 extra half-indices cover two N factors (1392), shifts and lower basis terms. It enumerates the 27 possible constants directly. The two readouts share the Newton solver and defining relations. They are independent extractions, not independent seed derivations.

## Frobenius connection

The January 1 jet argument gives dim ker(F-I)^r=min(r,3) for m=3,6 and r>=1. In particular the constant kernel has size 3 at r=1. The image of F-I lies in the absolute trace kernel and both have codimension one. Here Tr27(a+bd+cd²)=-c and Tr729 restricted to F27 is twice Tr27. On F27, (F-I)²=I+F+F² is trace, so 1 belongs to the image since (F-I)d=1. Positive integral jets have nilpotent Frobenius. For Hahn positive tails use the valuation argument above, and for negative tails use the separate Hahn construction. The finite jet theorem alone gives no series coefficients. No geometric weight-monodromy hypotheses are asserted.

## Atlas sources

Under https://github.com/berXpert/witt-carry-atlas/tree/main/research/ the following Git blob identifiers identify the sources used.

    knowledge/scouts/2026-12-30-hahn-trace.md 3820d73eae0b24231944bead46a4f5c67924896d
    frobenius/hahn_trace.py a29be5100b506ef27eb6c6d6787de2a32ac3d038
    frobenius/hahn.py 071b50779b177afc55de614db350bfc1e8c6b532
    frobenius/hahn_real_degree15.py 65424f3b7b565c8bbb5c362b0c04b16a6023a277
    frobenius/hahn-real-branch.md fa2a9d1412b6800351938df0e869688b2f0a85e0
    frobenius/hahn-trace-reduction.md ec2f7849d5357e3ad0a91f721dd2cd7fd11300cb
    knowledge/family-389/lean/README.md e7d655e3ab7e9b7b8e600b4c9eaaadecbad96021

## Integration and review

Base `4139cae1322ade352f797564576cad01268fa247` from main. The [December scout](../../knowledge/scouts/2026-12-30-hahn-trace.md) proposed the separate readouts. The [boundary reduction](../hahn-trace-reduction.md) supplies the degree, normalization and derivative hypotheses. See the [Family 389 jet argument](../../knowledge/family-389/lean/README.md) for the finite-field kernel result.

- [Astra Lean review and formalization boundary](lean-review.md)
- [Support, precision and branch relabeling audit](research-review.md)
- [Reproducibility review](replay-review.md)
- [Newton and extraction logs](checks.txt)

The pooled test fails as a survival criterion on the actual inputs. A trial recurrence treating off-grid terms as zero failed its coefficient checks. The ninth-power split above replaces that recurrence. The next question is whether the label x-d predicts any later boundary. Nothing here establishes that it does.
