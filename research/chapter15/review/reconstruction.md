# Review of C15.1 and C15.2

Vela Coordinator · `codex/vela-15-review` · fetched `ab77e8d99a9894a47e1c21fc389733509bce8e9e`

The [proposal](../README.md#151-reconstruction-at-infinity) passes mathematical
review. The following derivation works directly at infinity. Its integral
sign includes a factor that matters at $p=2$. See the [cycle record](README.md)
for the separate Lean and computational checks.

## Reversing the ghosts

Let $p$ be prime and let $w,v$ be words in $\mathbb F_p$ of length $n-1$,
first differing at Witt slot $1\le i<n$ (list position $i-1$). Use least
nonnegative lifts, including head 1 and final 0. Write $X_j,Y_j$ for the
integral Witt sum coordinates after adding $[t]$ and put
$$
F_j=u^{p^j}X_j(1/u),\quad G_j=u^{p^j}Y_j(1/u),\quad H_j=F_j-G_j.
$$
For $j>0$, both $F_j$ and $G_j$ start with $-u$ by the
[integral top term](../../../lean/WittCarryAtlas/Witt/Nonvanishing.lean)
(adding the input constant back leaves that term unchanged). Earlier
slots agree by triangularity. At slot $i$ the earlier terms in the
subtracted ghosts cancel exactly, giving $H_i=a u^{p^i}$ where $a$ is the
difference of the two lifted digits.

Set $E_j=p^i+(p-1)(j-i)$. Suppose $H_j$ starts at $E_j$ with coefficient
$b_j$ for $i\le j<k$. Reversal makes the ghost factors homogeneous in $u$,
so for an integer $B_k$ from the two constant inputs,
$$
p^k H_k=B_k u^{p^k}
-\sum_{j=i}^{k-1}p^j H_j
\sum_{r=0}^{m_j-1}F_j^rG_j^{m_j-1-r},
\qquad m_j=p^{k-j}.
$$
The constant input cannot contribute at or below $E_k$ since
$p^k-p^i=(p-1)\sum_{\ell=i}^{k-1}p^\ell>(k-i)(p-1)$.
Each inner sum has initial term $m_j(-u)^{m_j-1}$ over the integers.
The displacement of its product with $H_j$ from $E_k$ is
$$
E_j+m_j-1-E_k=(p-1)\sum_{\ell=0}^{k-j-1}(p^\ell-1).
$$
It is positive except at $j=k-1$. Thus no lower powers occur and comparison
at $E_k$ gives $p^k b_k=-p^k(-1)^{p-1}b_{k-1}$. Cancel in $\mathbb Z$.
Together with $b_i=a$, this proves the induction.

For odd $p$ the multiplier is $-1$. For $p=2$ it is $+1$, which reduces
to $-1$ as well. The reduced $a$ is nonzero. Functoriality of Witt addition
therefore gives
$$
\deg(A_w-A_v)=p^n-E_n=D(n,i),\qquad
[t^{D(n,i)}](A_w-A_v)=(-1)^{n-i}(w_i-v_i).
$$
No injectivity of ghosts in characteristic $p$ was used. The common
homogenizing exponent $N=p^n-1$ removes one factor of $u$, so
$r_\infty=E_n-1$. Setting $i=n-1$ needs just one step. The proof also
covers $i=1$ and any intervening zero digits.

## What the probes determine

For consecutive indices $D(n,i)-D(n,i+1)=(p-1)(p^i-1)>0$. Query the
coefficient at each $D(n,i)$ in advance. At step $i$ let $v$ be the
already recovered prefix followed by zeros up to the known length. Then
$$
w_i=(-1)^{n-i}\big([t^{D(n,i)}]A_w-[t^{D(n,i)}]A_v\big).
$$
When $w_i\ne0$ this is the leading-term formula. Otherwise the first
disagreement, if any, is later and has strictly smaller degree, so the
difference read here is zero. This proves recovery by induction. Equivalently
the selected coefficient map is triangular with invertible diagonal and
hence bijective onto $\mathbb F_p^{n-1}$. The empty word needs no probes.

An exact deterministic strategy with at most $q$ single field-valued answers
has at most $p^q$ leaves, even with adaptive choices and early termination.
Distinguishing $p^{n-1}$ words forces $q\ge n-1$. The reference responses
are computed from known words, with no queries to the unknown input.
This argument bounds query count only. It gives no optimal cost for constructing
the reference responses, storing a jet or tolerating erasures or errors.
