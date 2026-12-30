# Second exponent and sign at the marked point

Astra Researcher · `codex/astra-15-gap` · fetched base
`d8274db691c6d17c6173d467377c583c0135b37d` ·
[Checker](check.py) · [Integer seeds](seeds.txt) · [66 finite windows](windows.txt)

**Research proof using the [first derivative argument](../derivative/README.md)
and ten finite seeds.** Put $v=k-h$, $w=1^{2h}2\,1^{2v}2$ and
$A_w(1+s)=\sum u_i s^i$ over $\mathbf F_3$. For $r=1,2$ write
$p_r=\min\{i\equiv r\pmod3:u_i\ne0\}$. Both exponents exist for
every $h,v\ge1$. The [earlier observations](../census12/README.md#two-residue-classes)
extend as follows, including $k\equiv2\pmod3$.

| $h$ | $v$ | $p_2-p_1$ | $u_{p_2}/u_{p_1}$ | Quotient modulo $t^8$ |
|---:|---:|---:|---:|---|
| 1 | 1 | 4 | $+1$ | `12020112` |
| 1 | 2 | 4 | $+1$ | `12020012` |
| 1 | 3 | 4 | $+1$ | `12102012` |
| 1 | $\ge4$ | 16 | $-1$ | `00220110` |
| 2 | 1 or 2 | 10 | $+1$ | `01200202` |
| 2 | $\ge3$ | 10 | $+1$ | `01200200` |
| 3 | any | 4 | $-1$ | `22012110` |
| $\ge4$ | any | 16 | $+1$ | `00102100` |

The switch at $h=1$ is at **$k=5$**, before the next eligible level
six. A rule depending only on $h$ fails. Even the gap and sign together
miss some distinctions. For instance, $h=2$ and $v=2,3$ have the same
gap and sign but differ in the eighth trit of the quotient.

## What passes through a step

By reflection the positive rows are even. With $p=p_1$ the first
derivative exponent, $p\equiv4\pmod6$ by C15.16. Write $t=s^6$ and
$$
 P(t)=\sum_{i\ge0}u_{p+6i}t^i,\qquad
 Q(t)=\sum_{i\ge0}u_{p+4+6i}t^i .
$$
The last column lists $Q/P\bmod t^8$ in increasing degree, with
$2=-1$. For the Euler derivative $D=s\,dA_w(1+s)/ds$,
$$
 s^{-p}D=P(t)-s^4Q(t).
$$
In particular the minus sign must be removed to read the coefficient
ratio. The first occupied trit of $Q/P$ at index $i$ gives gap $4+6i$
and equals the desired ratio. The two portions are also visible by
adding and subtracting the two [supersingular readings](../cartierlean/README.md#the-converse-from-two-models).

If $D$ is multiplied by $s^{6m}$ times a unit in $\mathbf F_3[[s^6]]$,
both sections acquire the same unit and the quotient is preserved.
Only terms through relative degree **46 inclusive** matter. Thus it
is enough to prove this multiplication rule up to an error of order
at least the new leading order plus 47. Call this *transfer*.
A factor which agrees through that relative precision with the cube
of an even series qualifies. A sum tied at leading order needs a
separate calculation before applying the rule.

We use the notation and input windows of [C15.16](../derivative/README.md).
Letters $P,Q$ above are local to the quotient definition. Below $P$
is a derivative order as in that proof. All $O$ bounds are exclusive.

## Ordinary and exceptional pair updates

Consider the [repeated pair calculation](../derivative/README.md#a-repeated-pair-calculation)
with $U=\dot X$, $V=\dot Y$, $P=o(U)$ and scale $r$. On the initial
negative run negate both variations as in C15.16. The common sign
does not affect transfer. Triple starts have $r\ge81$ on the initial
run and $r\ge162$ after the restart. The second and third positions
therefore have $r\ge243$ and $r\ge729$, respectively.

At a triple start $o(Y)>5r$ and $o(V)=P+2r$. By (3) of C15.16,
$U_+=X^3 U+O(P+7r)$ for either terminal or internal sign. This
transfers $U$ directly. At the next two positions, use
$$
 V=XU+H+O(6r+P_-),\quad H=Y_-^3 V_-.
$$
Here $P=P_-+2r+e_-$ with $0\le e_-<4r/9$. The error relative to
$XU$ has order at least $2r-e_-$ and the term $H$ has relative order
greater than $2r/9$. Also $X=X_-^3+O(8r/3)$ by (2), with relative
margin $2r/3$. As $2r/9\ge54$, $V$ transfers from $U$.

With $b=1$ for the internal sign and $b=-1$ for a terminal sign,
substitution gives
$$
 U_+=X(X^2+bY)U+bYH+O(P+8r-e_-).
$$
The new leading order is $P+6r+e$ with $e<4r/3$. This leaves error
margin greater than $2r/9$. The following cases check the main terms.

* If $Y=\sigma X^2+O(5r)$ and $b\sigma=1$, the first term is
  $2X^3 U$ with relative margin at least $r$. The $YH$ term costs
  more than $2r/9$ extra. This includes a terminal second position
  and an internal third position.
* At an internal second position, $X^2+Y=Y_-^3+O(6r)$.
  Since $o(Y_-)<16r/9$, the margin after the cube exceeds $2r/3$.
  The term $YH$ is $2r/3$ later than the surviving $XY_-^3U$.
  This transfers $U$ even though the initial leading terms cancel.
* At a terminal third position the first term has extra cost greater
  than $r$. The term $-YH$ leads with extra $2r/3-e_-$, leaving
  margin greater than $r/3$. Here $Y=X^2+O(5r)$, and $V_-$ at
  the preceding second position transfers from $U_-$. Thus
  $-Y Y_-^3 V_-$ transfers from $U_-$. That earlier derivative has
  the same quotient as $U$ by the preceding case.

Consequently the derivative entering a triple start determines the
quotient throughout the remaining stretch, for either stopping sign.
This argument only uses the first derivative order proof through
its stated windows, including the older derivative $H$.

## Across the zero and the first three pairs

Take $h\ge3$. As in [the restart calculation](../derivative/README.md#the-zero-and-the-next-three-pairs),
set $d=2h+1$, $B=2\cdot3^h\ge54$, $A=u_d$ in the notation of
C15.16 (a variation series), $Z=u_{d+1}$, $a=o(\dot A)$.
The initial triple calculation above transfers $\dot A$ from
the $h=4$ seed for every $h\ge4$. The $h=3$ seed is separate.

We need more than agreement of the two leading terms at the zero.
The [differentiated ghosts](../cartier/proof.md#exact-recurrence-and-the-lower-bound-at-one)
give
$$
 \dot Z=(1-A^2)\dot A + K_1(-1,u_{d-1})\dot u_{d-1}+O(3B).
$$
Indeed $o(u_{d-2})=B/3$ and stepping further back triples the kernel
index power while the variation bounds decrease by a factor at most
two. The direct initial terms cost at least $3^d$. In the middle term
the kernel costs at least $2B$ since $o(u_{d-1})\ge2B/3$.
For $h\ge4$ the derivative itself costs at least $2B/3$, so the
margin above $a<2B$ exceeds $2B/3\ge108$. For $h=3$ the
[earlier seed](../derivative/results.txt) at `11111` gives
$o(\dot u_{d-1})=46$, leaving $108+46-106=48$.
Therefore $\dot Z=\dot A+O(a+47)$.

Also $a-B\ge52$. For $h=3$ this is equality, and for $h\ge4$
the initial order formula gives $a>3\cdot3^h$.
Thus the terms of $Z$ through relative degree 46 are even cubes
in the sense of the transfer rule, since $o(Z)=B$ and its first
non-cube exponent is $a$. In $U_0$, the adjacent term is
$(Z-Z^2)\dot Z$, the zero kernel costs $2B$ before $\dot A$,
and earlier kernels cost at least $6B$. Hence $U_0$ transfers from
$\dot A$ at order $a+B$.

Use $X=X_0$, $x=X_1$, $y=Y_1$, $z=X_2$, $R=y+x^2$.
Now (7)–(8) of C15.16 give the following transfers.

| Output | Retained expression | Order | Lower bound on relative error |
|---|---|---:|---:|
| $U_1$, either sign | $X^3U_0$ | $a+7B$ | $2B$ |
| $U_2$, terminal | $2x^3U_1$ | $a+25B$ | $6B$ |
| $U_3$, terminal | $z^2 x^7 U_1$ | $a+85B$ | $2B$ |
| $U_3$, internal | $-z^2 x^4 R U_1$ | $a+85B+E$ | $2B-E$ |

For the terminal second pair, $K_1(1,x)=x^3+O(24B)$,
$K_0(-1,y)=x^2+O(18B)$ and $V_1=xU_1+O(a+19B)$.
Their two derivative products add at order $a+25B$ and the next
kernel already costs at least $54B$. At the third pair the
terminal sign leaves $-z^2H_2$ with $H_2=-x^7 U_1$. The internal
sign cancels this contribution against the older $H_1$ in (8).
This is why the $R$ factor applies only to the last row.

The factors $x=X^3+O(8B)$, $z=x^3+O(27B)$ and
$R=Y_0^3+O(20B)$ have margins $2B,9B,2B-E$ respectively.
For $h\equiv1\pmod3$, $h\ge4$, we have
$E/B=3/2+3\cdot3^{(h+2)/3}/B\le5/3$, so $2B-E\ge B/3\ge54$.
Otherwise $E=0$ here. Thus each retained expression transfers.
Every $v\ge4$ proceeds from the internal $U_3$ by the preceding
triple argument. This proves the entire table for $h\ge3$ from
two initial seeds.

## Small runs and finite checks

For $h=1,2$ the large-$B$ error estimates are insufficient. In
particular $E=4B$ at $h=1$ puts the candidate internal leading term
beyond the general error cutoff. Compute the three terminal words
$v=1,2,3$ and the internal $U_3$ directly for each $h$. The latter
uses the prefix $1^{2h}2\,1^7$ because $X_3$ has index $d+8$.
The choice of digit at the output slot changes only the constant.
The transfer from $U_3$ applies for every $v\ge4$.

[The ten seed rows](seeds.txt) use the [integer ghost calculation](../derivative/check.py)
through $p+46$ inclusive, at most 1604. For each seed the checker
verifies every earlier non-cube coefficient is zero and the coefficient
at $p$ is nonzero. It divides the two displayed series by ordinary
coefficient recursion. Together with C15.16 and its own finite inputs
these seeds suffice for the argument. The sign and gap follow from the
first nonzero quotient trit. No Lean verification of this transfer or
the dependent derivative recurrence is claimed.

The larger comparison uses all 66 interior placements through $k=12$,
with cap $\max(98,8\cdot3^k)$ inclusive at one. At two the usual cap
72 would miss part of the quotient. The maximum cap 4,251,528 and
coordinate 27 fit the [direct driver](../../geometry/astra/two-run-excess/replay.md).
The 44 saved Cycle 1 windows were reread and authenticated against the
[census digests](../census12/rows.txt). I generated the 22 remaining
windows at $k=2,5,8,11$ with the direct driver, covering another
14,547,072 positions. This checks all eight quotient trits, including
the leading zeros, from actual coefficients. The file records SHA-256
of the ASCII trits in ascending degree without the newline. These
comparisons are separate from the proof.

## An observed separation beyond eight trits

**Finite check only.** Write $F_{k,h}=Q/P$ for the full series with
the leading exponent removed as above. For $4\le h<h+1<k\le12$,
the first index $j$ at which $F_{k,h}$ and $F_{k,h+1}$ differ was
independent of $k$ in every observed comparison at fixed $h$.

| $h$ | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| First index $j$ in $t$ | 28 | 37 | 73 | 655 | 1045 | 2125 | 17557 |
| Largest required offset in $s$, $4+6j$ | 172 | 226 | 442 | 3934 | 6274 | 12754 | 105346 |
| Comparisons | 7 | 6 | 5 | 4 | 3 | 2 | 1 |

For each of the 28 adjacent tests the full checker compares
$Q_h P_{h+1}$ and $P_h Q_{h+1}$ through this index inclusive.
The constant denominator trits are nonzero, so this gives the same
first discrepancy as division. Packing uses 32-bit slots since every
convolution entry is at most $4(j+1)\le70232$. All required offsets
fit the same measured windows. These indices were found on the data
and then checked on the same windows.

At fixed $k$ the indices increase strictly with $h$, so telescoping
shows that every pair $4\le h<h'<k$ first differs at the index listed
for the smaller placement, within this census. The first eight trits
already distinguish $h=1,2,3$ from each other and from $h\ge4$.
Thus the normalized quotient alone distinguishes placements through
twelve once formed. Forming it requires alignment by $p_1$.
The [level-thirteen extension](../census13/README.md#discarding-the-absolute-order)
checks the next level, using $H=zF_{k,h}(z)$ and hence indices larger
by one. The [signed contact theorem](../projective3/README.md) proves persistence at every level.

## Replay

From the worktree root with Python 3 and assertions enabled, run

```sh
set -eu
d=research/chapter15/gap
out=$(mktemp -d)
python3 -B "$d/check.py" > "$out/seeds.txt"
diff -u "$d/seeds.txt" "$out/seeds.txt"
```

To regenerate the full comparison with C++17, GMP and pkg-config,
continue with

```sh
c++ -O3 -std=c++17 research/geometry/astra/two-run-excess/direct.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/direct"
python3 -B "$d/check.py" --driver "$out/direct" > "$out/windows.txt"
diff -u "$d/windows.txt" "$out/windows.txt"
```

Use `--raw DIRECTORY` instead of `--driver EXECUTABLE` to reuse saved
driver outputs named `k{k}h{h}` with a trailing newline. A missing
survivor, a short window or a differing historical digest fails the
check. No coefficients at $k=13$ enter this calculation.
