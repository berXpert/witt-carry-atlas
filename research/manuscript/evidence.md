# Claim map and replay

[Contents](README.md) · [Chapter 13](chapter-13.md) · [Chapter 14](chapter-14.md) · [Tables](tables.md)

The source revision for the original evidence is `9fba8c5a6219760303123c3d2a2ce391f744de02`, the fetched base of `codex/vela-13bc`. This edition merges the earlier draft `56f43d5` with the arithmetic manuscript on main. New claims C13.92–95 belong to this edition. See the [current claim register](../CONJECTURES.md) for their evidence. The [earlier register](https://github.com/berXpert/witt-carry-atlas/blob/9fba8c5a6219760303123c3d2a2ce391f744de02/research/CONJECTURES.md) records the preceding 150 claims. The [handoff](../HANDOFF.md) records individual branches and reviews. Later results should be dated and assigned new claims before this snapshot is advanced.

The 14.9.7–9 revision starts from `f27e13dd830b8142d7ea38a6f8234d732b185cb8` and adds C14.60–70 to the 154-claim edition. The [literature comparison](prior-work.md) revises attribution within this inventory. The [model identifications](specialization.md) and [local rank argument](../signed/localrank/README.md) separate the substitutions from the specialization proof. Run `python3 research/manuscript/models.py` to check the substitutions on seven Hesse rows, eleven prime triples and additional scaling and local examples. This adds no rank or Selmer certificate.

The 14.9.10–12 revision starts from `c19b0708e1b7d53667692ff9f2bcc5122490d327`. C14.71–79 extend the inventory to 174 claims. The [generated tables](tables.md) retain both repeated fibres to display all twelve targets. The Zywina trits refer to doubled paired differences. These two exact analytic examples use the period input of Theorem B. The prime-triple obstruction and level-lowering audit do not depend on this input.

## Statement index

Each range assigns a group of claims to its main discussion or supporting appendix. An assignment includes failed tests and open questions. It does not assign a single proof status to the whole range.

| Destination | Register IDs | Evidence and limitation |
|---|---|---|
| 13A–B | C13.1–4 | [General argument](../cyclotomic/astra/README.md), [E34 rows](../cyclotomic/vela/README.md) and the failed raw coefficient rule. |
| 13B, 13D | C13.81–82 | [Universal.lean](../cyclotomic/universalformal/README.md) covers attainable residues, inversion, determinant and pivot tests on supplied inputs. |
| 13B | C13.87 | [Sharp.lean](../cyclotomic/sharpformal/README.md) gives the least **uniform** precision. The weighted schedule is sufficient. |
| 13C | C13.88 | [Quotient.lean](../cyclotomic/quotientformal/README.md) proves `signed_pair_iff`. [Arithmetic input](../cyclotomic/vela/README.md) stays separate. |
| 13C | C13.90–91 | [Primitive evaluation and reconstruction](../cyclotomic/interpolationformal/README.md). Exact roots, continuous maps and Hecke law required. |
| 13C | C13.92 | [Finite extraction in Lean](lean/README.md). The budget applies to the representative, assuming exact character identities. |
| 13B–C | C13.93, C13.95 | [Independent proof review](proofs/README.md). The augmented budget, joint coordinate bounds and sparse uniqueness are written arguments. |
| 13C | C13.94 | [Period derivation and Fourier intervals](normalization/README.md). The interval checks reuse the arithmetic grid. |
| 13D–E | C13.5–8 | [Coordinate conversion](../cyclotomic/normalization/README.md), [heights](../cyclotomic/heights/README.md), [derivatives](../cyclotomic/regulators/README.md) and [finite determinant](../cyclotomic/cancellation/Determinant.lean). |
| 13D, Appendix A | C13.79–80, C13.83–86, C13.89 | [Controls](../cyclotomic/rankcontrols/README.md), [six further tests](../cyclotomic/universal/README.md), [88 lattices](../cyclotomic/twistatlas/README.md) and [six triples](../cyclotomic/atlasextension/README.md). Vector precision is ten trits. |
| 13E | C13.9–14 | [Projective deduction and perturbations](../cyclotomic/precision/README.md), [descent](../cyclotomic/selmer/README.md), [basis](../cyclotomic/scalar/README.md). Exact unit open. |
| Appendix B | C13.15–24 | [Primary bounds](../cyclotomic/independent/README.md) and [class number at 17](../cyclotomic/comparison/README.md). A bounded rational realization is hypothetical. |
| 13E, Appendix B | C13.25–30 | [Divided pairing and analytic comparison](../cyclotomic/numerators/README.md). The 54-trit result is finite. |
| Appendix B | C13.31–41 | [Artin calculation](../cyclotomic/local/README.md) and [lift](../cyclotomic/pivot/README.md). Distribution alone leaves freedom in the next digit. |
| Appendix B | C13.42–53 | [Norm](../cyclotomic/inverse/README.md) and [corrected classes](../cyclotomic/compatibility/README.md). The arithmetic transition is tested through 243. |
| Appendix B | C13.54–65 | [Pole](../cyclotomic/inert/README.md) and [complement](../cyclotomic/polecarry/README.md). Finite symbol tests and conditional density formulas. |
| Appendix B | C13.66–71 | [Root degree](../cyclotomic/ninth/README.md). Sublinear growth on a subsequence is open. |
| 13E, Appendix B | C13.72–78 | [Inversion](../cyclotomic/character/README.md). The degree calculation through level ten and the unbounded criterion have different quantifiers. |
| 14A–B | C14.1–6 | [Census](../signed/atlas/README.md), [reflection](../signed/reflection/README.md), [determinants](../signed/determinant/README.md) and [finite Lean implications](../signed/formal/README.md). |
| 14A | C14.13, C14.28–29, C14.35 | [Balanced moments](../signed/balanced/README.md), [recursion](../signed/recursive/README.md), [degree 20](../signed/degree20/README.md). Top rows are supplied. |
| 14B | C14.11–12, C14.14–15, C14.30 | [Failed rule](../signed/quartic/README.md), [criterion](../signed/criterion/README.md), [unit parts](../signed/units/README.md), [trace](../signed/fourtrits/README.md). |
| 14B–C | C14.7–10, C14.16–17 | [Cubic points](../signed/cubic/README.md), [contact](../signed/contact/README.md), [height comparison](../signed/height323/README.md) and [second interval](../signed/unit-tests/README.md). Exact $u=4$ on 323 remains open. |
| 13D–E, Appendix B | C14.18–27 | [1513 descent](../signed/descent1513/README.md), [isogeny](../signed/factor1513/README.md), [odd primes through 1000](../signed/good1513/README.md) and [70-trit projection](../signed/unit1513/README.md). |
| 14C | C14.31–34, C14.36, C14.42–44, C14.54 | [Delay survey](../signed/delays/README.md), [cubic gains](../signed/cubictower/README.md), [degree-20 roots](../signed/degree20/README.md), [other towers](../signed/tower424099/README.md), [rank three](../cyclotomic/atlasextension/README.md). |
| 14C, Appendix C | C14.37–38, C14.41 | [CM threshold](../signed/unbounded/README.md) and [independent cubic descent](../signed/selmerdescent/README.md). The cubic cutoff is four. |
| 14D–E | C14.39–40 | [Absolute modular symbols and Hesse family](../signed/degree30/README.md). Kim's pencil and algebraic growth precedent allow rank to vary. |
| 14D, Appendix C | C14.45–48 | [Transport](../signed/selmertransport/README.md), [early layers](../signed/earlylayers/README.md), [finite set theorem](../signed/generaltransport/README.md) and degree 730. Check local conditions in each application. |
| 14D | C14.49–50 | [Independent 2-descent and analytic argument](../signed/rank97/README.md). Finiteness by layer leaves higher exponents open. |
| 14E | C14.51–53 | [Single-curve bound, family and finite witness](../signed/fixedrank/README.md), [prime lemma](../signed/fixedrank/primes.md). The rank model is Zywina's. The weak Fitting step uses surjectivity. |
| 14E | C14.55–58 | [Theorem A and signed Selmer comparison](README.md#3-fixed-rank-and-a-second-proof-via-signed-selmer-groups), [seven prime pairs](../signed/hessepair/README.md). He–Yan supplies finiteness. The separate prime-pair infinitude claim is conditional. |
| 14D | C14.59 | [Cubic specialization](../signed/sha97/README.md). The full group calculation uses the stated lattice input. |
| 14E–F | C14.60–62 | [Selmer audit](../signed/boundsreview/README.md). The signed upper comparison needs the stated image and analytic inputs. |
| 14E–F | C14.63–64 | [Local specialization](../signed/localrank/README.md) and [prime-triple review](../signed/localrank/triples.md). |
| 14F | C14.65–66 | [Level lowering and excess](../signed/lowered/README.md). The finite replay covers conductor 6838. |
| 14F | C14.67–70 | [Sharpness, parity, generic rank and the open sequence](../signed/excess/README.md). Rank retention for unbounded shifts remains open. |
| 14F | C14.71–73 | [Hesse rank certificates and uniform bounds](../signed/retention/README.md). |
| 14F | C14.74–75 | [Prime-triple obstruction and two exact witnesses](../signed/excessone/README.md). |
| 14F | C14.76–77 | [Division of the sections and finiteness](../signed/sectiondivision/README.md). |
| 14F | C14.78–79 | [Independent lower-level audit and second rank test](../signed/lowerreview/README.md). |

## Reproducing the draft

From the repository root, run `python3 research/manuscript/check.py` with Python 3.10+ and assertions enabled. The script uses only the standard library. It checks coverage against the local register at the stated cutoff, checks local file links, and compares [tables.md](tables.md) with arithmetic recomputed from archived records. Use `--print` to inspect a new rendering without writing files.

The [quadratic rows](../cyclotomic/trits.txt) and [cubic rows](../cyclotomic/atlasextension/layers.jsonl) feed separate carry checks. The [original](../cyclotomic/twistatlas/arithmetic.csv) and [additional](../cyclotomic/atlasextension/arithmetic.csv) arithmetic rows supply the local factors, basis indices and regulators. The [combined atlas](../cyclotomic/atlasextension/atlas.csv) supplies the analytic residues. The table check takes the recorded ranks and descent results as inputs. It does not rerun descent, compute modular symbols or compile Lean.

The following short checks exercise the sources behind the principal tables. They require PARI/GP 2.19.1, Python 3.10+ and `python-flint==0.9.0`. Put the desired Python and GP executables on `PATH`.

~~~sh
set -eu
python3 check.py
python3 research/manuscript/check.py
for part in cyclotomic/twistatlas cyclotomic/atlasextension signed/earlylayers signed/rank97 signed/fixedrank; do
  sh "research/$part/check.sh" "$(command -v gp)"
done
~~~

## Verification of 13B–C

The integrated replay is `sh research/manuscript/check.sh "$(command -v gp)" --full` with the [pinned dependencies](../../CHECKS.md#signed-nonvanishing-cubic-sha-and-primitive-interpolation). This includes earlier arithmetic inputs, the independent [precision and row review](proofs/README.md), the [Fourier enclosure check](normalization/README.md) and the [five-module audit](lean/README.md). The replay passed on the integrated sources, including regeneration of the two cubic values. The archived [rank bounds](../signed/rank97/README.md) enter this driver as inputs. To regenerate them use the separate [prior cycle](../signed/fixedrank/cycle.sh) with `--full`.

| Check | Scope in this edition |
|---|---|
| Precision | 58,621 coefficient tests over 31 nonempty products of levels 1–5 through degree 60. The proof establishes the unrestricted statement. |
| Modular symbols | Regenerated all 9,840 archived entries through layer eight with [Manin symbols](../cyclotomic/vela/README.md#replay). Independent Fourier intervals cover the first 1,092 entries through layer six. They use the Manin rational grid and PARI Fourier coefficients. |
| Comparisons | Repository quick checks, both short atlas drivers and all 94 archived vector comparisons passed. The ten-trit moment computations were not regenerated in this review. |
| Formal coverage | 115 named axiom reports including four new results in [Prefix.lean](lean/Prefix.lean). The separate declaration scan covers 347 declarations including 277 theorem declarations and generated auxiliaries. |
| External inputs | Curve-specific modularity, choice of periods, analytic interpolation, the lower zeros and the verification of the rational grid are arithmetic inputs. The new weighted necessity, augmentation saving and sparse uniqueness arguments are on paper. |

The [historical Lean inventory](../cyclotomic/continuation/formal.md) covers earlier certificates outside these five modules. The main Atlas library has a [separate audit](../../lean/STATUS.md#verification). For this review a fresh `lake build` using the pinned dependency cache completed 2,419 jobs. The 2,055 names printed by `lake env lean Audit.lean` matched the commands in order. Only `propext`, `Classical.choice` and `Quot.sound` occurred.

## Typesetting

The [six-page section](../../output/pdf/13bc.pdf) uses [13bc.tex](13bc.tex) for mathematics and [typeset.py](typeset.py) for running heads, pagination and bookmarks. From the root run `python3 research/manuscript/typeset.py` with pdfLaTeX (TeX Live 2025 including newtx), ReportLab 4.4.10 and pypdf 6.21.4. The builder checks the six page breaks and rejects overfull boxes. All six pages were rendered with Poppler and inspected. The reader-facing [Markdown version](chapter-13.md) includes links to the evidence for each result.

## Appendices to complete

| Appendix | Material for the next draft | Review before release |
|---|---|---|
| A · Normalizations and data | Collect bases, periods, local signs, Frobenius coordinates, factorial losses and the sample selection rules. | Trace one example at each rank from its point basis to both coefficients. Check the external interpolation references and theorem hypotheses. |
| B · The common unit | Condense 13.8–13.19 into the implication chain from the divided pairing to inversion. Retain the failed rescaling and density tests. Contrast the 2-primary contribution on 1513. | Mark every implication requiring an arithmetic identification. Keep the two precision scales and prime cutoffs visible. |
| C · Tower proofs | Present the two signed local conditions, the finite transport sequence, the early obstruction matrices and independent rank bounds. | Check the local comparison at 3, the absolute-symbol transfer, and the prime pattern for the infinite family separately. |
| D · Reproducibility | Package the proof inventory, version pins, bibliography, frozen inputs, full replays and transcript hashes. | Run from a clean checkout of the release commit. Record omissions, external dependencies and independent reviews. |

The [Cartier separation pilot](../cyclotomic/continuation/cartier.md) is independent of the cyclotomic argument. The [other-prime experiments](../signed/README.md#research-program) remain future work. Neither is a hypothesis of the two chapters.
