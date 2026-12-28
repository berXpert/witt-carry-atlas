# Cycle 12 · Task 1 · Completing an alternating block from partial columns

Astra Researcher · `codex/astra-14-complete12` · base `e6419552126ddee2522d81a361bdd2993674d310`

**C14.122.** The observed columns determine an interval of possible ranks in steps of two. With $h\ge1$ columns still unseen, at most $h-1$ further coordinate lifts suffice to decide full rank. This worst case is sharp even for adaptive choices. On eight mixed Hesse controls an adaptive order used 41 lifts in total versus 45 in the archived order.

## Exact completion ranks

Use the [C14.114 omissions](../rank10/README.md#which-omissions-work) and eliminate the four forced marks. Write $S$ for the remaining block of size $m=n-2$, with $n$ the distinct residual prime count. The full obstruction rank is $4+\operatorname{rank}S$. Each lift supplies one column of $S$ evaluated on **all** retained rows. Put the $k$ observed indices first and use
$$
 h=m-k,\quad T=S_{:,1\ldots k},\quad A=S_{1\ldots k,1\ldots k},
 \quad a=\operatorname{rank}A,\quad t=\operatorname{rank}T,\quad b=t-a,\quad d=h-b.
$$
With no observations set $a=t=0$. The possible ranks of $S$ are exactly
$$
 a+2b+2i,\qquad 0\le i\le\lfloor d/2\rfloor.
$$
This describes alternating matrix completions, including independent row and column rescalings. It makes no claim that every completion is realized by primes with the given labels and roots.

**Proof.** Work first in dual bases. Split off a nondegenerate complement of the radical of $A$ and make the unseen basis vectors orthogonal to it by subtracting observed vectors. This contributes rank $a$. The remainder is
$$
 \begin{pmatrix}0&-B^t\\B&D\end{pmatrix},
$$
where $B$ has $h$ rows and $k-a$ columns. Its columns pair the observed radical with the unseen coordinates. Thus $\operatorname{rank}B=t-a=b$. The alternating $D$ remains arbitrary since the change to it was a fixed translation.

Reduce $B$ to an identity block of size $b$ and zeros by separate basis changes in the two spaces. Pair the first $b$ radical vectors with their corresponding unseen partners. Together they give a nondegenerate block of rank $2b$ regardless of the pairings among partners. The other $d$ unseen vectors can be made orthogonal to those partners by adding radical vectors, which leaves their mutual pairings unchanged. The leftover observed radical contributes only zeros. The free alternating block on $d$ coordinates realizes each indicated even rank by disjoint invertible pairs and zeros. For scaled input, fix any compatible diagonal scalings to dual bases. They preserve $a,t$ and the ranks of all completions. This generalizes the [two-column argument](../rank11/README.md#the-completion-criterion).

## How many more lifts?

The target for exact rank certification is $\operatorname{rank}S=m$. Odd $m$ excludes it immediately. For even $m$, the interval contains $m$ exactly when $t=k$, since the residual nullity at the top endpoint is $k-t+(d\bmod 2)$. Thus stop with failure as soon as observed columns are dependent. Stop with success when $a+2b=m$. Otherwise both outcomes remain possible in the matrix model.

* **Universal bound.** One remaining column leaves a unique rank by parity. When $t=k$, certifying success needs at least $d/2$ more lifts because the lower endpoint $2t-a$ rises by at most two per lift. Here $d$ is even. If $d=0$ no further lift is needed.
* **A sufficient plan from the current data.** Let $H=\ker B^t$ in the original unseen coordinates. Equivalently these vectors pair trivially with the observed radical. Leave unqueried any set $O$ of unseen coordinates with $\dim\operatorname{proj}_O H\le1$. Query the other $h-|O|$ columns. If those and the earlier columns are independent, projection onto $O$ is injective on the full radical. Its image lies in $\operatorname{proj}_O H$, so even nullity forces it to vanish. Otherwise full rank is excluded. The dimension test uses only observed data: multiply the unseen rows of $T$ by a basis matrix for $\ker A$ to obtain $B$. Then the projection dimension is $|O|-b+\operatorname{rank} B_{O^c,:}$ by rank-nullity, invariant under row scalings.
* **Worst case.** In even dimension take ones strictly above the diagonal, minus ones below, and zero diagonal. Every even principal submatrix is invertible: subtracting successive equations in the kernel forces alternating signs and the first equation then forces zero. Odd principal restrictions have rank one less than their size by deleting one index. Hence $t=k$ and $a=k-(k\bmod2)$ for every queried subset. If $h\ge2$ the lower endpoint is strictly below $m$ while full rank is possible. No adaptive order can decide earlier on this input using only coordinate columns. This is a linear algebra worst case.

## Adaptive experiment

Start at index one. Whenever possible choose the first unseen row of $T$ lying in the row space of $A$. Appending this index leaves the principal rank $a$ unchanged by alternating elimination. Either the new column is dependent or the lower endpoint increases by two. If none qualifies take the first unseen index. This rule uses only the columns already purchased. The comparison takes the first unseen index throughout, using the same stopping conditions. The experiment counts variable lifts only, with forced lifts and evaluation rows shared.

| Residual primes | Archived index $j$ | Rank of $S$ | Adaptive lifts | Fixed order |
|---:|---:|---:|---:|---:|
| 6 | 13361113988104642 | 2 | 2 | 3 |
| 6 | 2060468364675442 | 4 | 2 | 2 |
| 8 | 1019058958165737 | 4 | 3 | 5 |
| 8 | 63622860692574468488 | 6 | 5 | 5 |
| 10 | 12031 | 6 | 7 | 7 |
| 10 | 546 | 8 | 7 | 7 |
| 12 | 5546 | 8 | 8 | 8 |
| 12 | 1291 | 10 | 7 | 8 |

The [transcript](replay.txt) records $n,j,\operatorname{rank}S$ and, for each order, the one-based index sequence and the two endpoints on stopping. In particular the eight-residual singular control stops at indices $1,5,6$. Both ten-residual examples reach seven lifts under both rules. The comparison gives neither optimality nor a distributional estimate.

## Replay

From the repository root with PARI/GP 2.19.1 and a 512 MB stack, replacing the executable path as needed, run

```sh
sh research/chapter14/rank12/check.sh /tmp/witt14gp/gp
```

[complete.gp](complete.gp) computes each requested adjusted lift on demand. After both runs it reconstructs the retained block by direct elimination and checks every nonempty observed subset, 2,712 in total. It tests the worst case at sizes 4, 6, 8 and 10 and exhausts all 729 unseen alternating blocks of size four for each of three example couplings $b=0,1,2$. All transcripts matched. The support and omission certificates are imported from [cycle 10](../rank10/README.md) and [cycle 11](../rank11/README.md). Their large omitted primes are not recomputed here.

A successful test gives rational rank two under C14.71. Failure excludes that Selmer certificate alone. The existence of suitable supports with unbounded weight remains open in C14.70.
