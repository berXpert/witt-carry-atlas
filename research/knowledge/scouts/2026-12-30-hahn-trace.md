# Scout: three separate traces from a shared real Hahn-branch solve

**Evidence status:** conditional algebraic reduction and independently verified finite-field/sparse synthetic controls; the actual degree-123 Hahn trace values have not been computed. No new Lean theorem. Source main `7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd`; published knowledge index `ef6069cbcb3f2abca259dc4a923935e41b6308fe`.

## Index retrieval

Search terms Hahn, trace, Frobenius, Cartier recovered the [real branch problem](https://github.com/berXpert/witt-carry-atlas/blob/7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd/research/frobenius/hahn-real-branch.md#L3-L27), [degree-123 trace reduction](https://github.com/berXpert/witt-carry-atlas/blob/7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd/research/frobenius/hahn-trace-reduction.md#L12-L49), and [Chapter 18 residual Frobenius duality](https://github.com/berXpert/witt-carry-atlas/blob/7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd/research/chapter18/duality/README.md#L94-L119). Five index/source passage checks agreed.

## Shared solve

In the real branch, the three roots of d^3-d=1 in F27 form one Frobenius orbit. The degree-15 forcing coefficient vanishes, so the normalized boundary choice j in F3 is fixed by Frobenius. The nine continuations split into three orbits. One representative per j suffices for the degree-123 test.

Retain the weighted root relation R^3-T^232 R=B in the common Newton solve. For the resulting forcing polynomial P=P0+P1R+P2R^2, choose the zero-constant lift R0 and write Rj=R0+jT^116. Expanding gives individual coefficients Cj=U+jV+j^2 W with

- U = [T^3032](P0+P1 R0+P2 R0^2),
- V = [T^2916](P1+2P2 R0),
- W = [T^2800]P2.

Each branch passes when its absolute trace is zero. For values in F27, the absolute trace in F729 is twice the trace in F27. The pooled sum cancels U,V and equals -2 Tr(W). It cannot determine if all three traces vanish. Example: U=W=0,V=d^2 gives (0,1,2); their sum vanishes, but two branches fail.

## Controls

Artin–Schreier image equals absolute trace kernel in all 27 F27 elements and 729 F729 elements. The scout enumerated all 19,683 coefficient triples (U,V,W) in F27^3: all 27 trace vectors appear 729 times each. Of the 6,561 triples with pooled trace zero, 5,832 have at least one nonzero separate trace. These are exhaustive synthetic controls, not a probability estimate on actual Atlas branches.

The scout also tested 256 sparse polynomial-series cases with cutoff 3032 and shift 116; 768 translated branches checked the relation and formula, with no mismatches. The finite-field controls and the three-readout identity are independently reproducible using the field construction in the earlier Hahn scripts; `replay-hahn-trace.py` restates the finite-field controls in a compact standalone program.

Negative cross-chapter control: x^3+x is invertible in F27 but not F729 (kernel {0, ±i}, image size 243), so the F3 invertibility statement in the Chapter 18 duality material must not be generalized across coefficient fields unchanged.

## Next target

Adapt `research/frobenius/hahn_trace.py` to the real-branch F27 coefficient field and the shared cubic relation with the real-branch V relation. Recompute at working precisions 4000 and 4200; assert residual >3032 and the unit square-root residual before reading U,V,W. Compare the three trace tests against independently evaluated translated roots. The actual obstruction values and general Hahn existence remain open.
