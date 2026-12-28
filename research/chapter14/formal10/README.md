# C14.117 · Second elimination on four coordinates

Astra Lean · Cycle 10, task 4 · `codex/lean-14-pivot10` · reviewed base `10d3a1ec2ba208e1b738b36e845e1be25e8efe46`

[Pivot.lean](Pivot.lean) certifies the two branches of [C14.110](../rank9/README.md#the-four-coordinate-test) over trits. The reduced matrix has rank four or two when a pivot exists, and rank two or zero otherwise. The proof uses arbitrary independent nonzero diagonal row and column scalings.

## Rank certificates

For these linear maps, injectivity certifies rank four. The predicate `Plane` supplies a bijection from pairs of trits onto the image, hence nine distinct outputs and rank two. The rank-zero conclusion is pointwise vanishing. These are explicit certificates in Lean's standard library.

**Pivot present.** Order the coordinates $i,j,h,4$ with the chosen nonzero pivot first. The theorem takes the block in this order, up to independent scalings of the [normalized alternating matrix](../formal8/README.md). A normalized pivot of 1 suffices since any nonzero trit is a unit. The [corrected entry](../formal9/README.md) now reads
$$
z=S_{4h}-S_{4i}S_{jh}/S_{ji}-S_{4j}S_{ih}/S_{ij}.
$$
For $z\ne0$, `pivot` invokes the injectivity criterion C14.113. For $z=0$, the normalized matrix with upper entries $(1,a,b,c,d,e)$ has outputs exactly
$$
(p,q,aq-cp,bq-dp).
$$
The first two entries recover the parameters. The input $(-q,p,0,0)$ realizes each pair. The theorem `transfer` transports this certificate through the two diagonal scalings.

**No pivot.** Only edges to the fourth coordinate remain. Write their upper entries as $a,b,c$. The normalized outputs are
$$
(at,bt,ct,-ax-by-cz).
$$
If any edge survives, the last coordinate can be prescribed independently of $t$ by solving $au+bv+cw=1$. The theorem `no_pivot` tests just the fourth row on the first three columns in the scaled basis. It supplies a plane for a nonzero row and a zero map otherwise. Both cases have synthetic checks.

## Supplied controls

[controls.gp](controls.gp) regenerates the full matrices for two archived supports, eliminates the fixed pair, and reports all four reduced columns as an independent check on the three-column test. The [transcript](replay.txt) records the GP entries and normalizing row factors. Both controls use the first two indices as pivot and identity column scaling.

| $(k,j)$ | Three terms | $z$ | Row multipliers | Lean certificate |
|---|---|---:|---|---|
| $(30,11295)$ | $(2,0,0)$ | 2 | $(1,1,2,1)$ | Injective, rank four |
| $(3,11086)$ | $(1,0,1)$ | 0 | $(2,1,2,2)$ | Plane, rank two |

The proofs check the supplied coordinate expressions against the scaled normalized blocks. Choosing and ordering the pivot, transcribing GP entries and identifying the reduced matrix with the arithmetic calculation remain external. The [section argument](../rank9/README.md#why-deleting-two-coordinates-preserves-the-full-rank) and the first elimination give full ranks six and four respectively. The second case alone cannot certify higher rational rank.

## Replay

From the repository root with PARI/GP 2.19.1 (512 MB stack) and Lean 4.30.0 run

```sh
sh research/chapter14/formal10/check.sh /tmp/witt14gp/gp
```

Replace the GP path as needed, or use `--lean` to skip GP. The retention and two-control transcripts matched. All four Lean sources passed with warnings as errors. The four new axiom reports used only subsets of `propext`, `Classical.choice` and `Quot.sound`. No full progression scan or Fourier data enter the replay.
