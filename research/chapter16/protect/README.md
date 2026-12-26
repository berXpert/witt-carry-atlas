# Protecting a target label against erasures and errors

Base `989e6e81a5ae2cd9725d83bb7351f58f3a6a82b0`. This extends the
[single-word fiber criterion](../fiber/README.md). Fix a vector of
$n$ readings and a target label for each input. Decoders may be
nonlinear and may depend on the known erasure positions.

[Distance.lean](../../../lean/WittCarryAtlas/Protect16/Distance.lean)
proves `one`. Recovery after up to one erasure is possible exactly
when every pair of inputs with different labels disagrees at two
distinct reading positions. Positions count separately even if their
functions coincide. A pair with the same label imposes no condition.

More generally, `distance` requires strictly more than $r$ differing
positions for up to $r$ erasures. Erasing every difference proves
necessity. Conversely any two inputs with identical survivors must
have the same label. This formulation also handles constant labels
without assigning a minimum to an empty set of distances.

[Repair.lean](../../../lean/WittCarryAtlas/Protect16/Repair.lean)
proves `repair_distance`. With up to $r$ known erasures and $t$
unknown substitutions among survivors, the exact condition becomes

$$
d_H(\operatorname{read}(x),\operatorname{read}(y))>r+2t
\quad\text{whenever } L(x)\ne L(y).
$$

Two explanations of a received vector can disagree only within the
known losses and their two error lists. Conversely, a list of at most
$r+2t$ differing positions splits into an erasure list and two error
lists that allow the same received vector. This reduction is proved
even before introducing Hamming distance.

The theorem `hierarchy` passes guaranteed recovery from word to ordered
child pair, then to delayed sign, then to tie, at the same erasure
budget. The error-and-erasure version follows through `repair`.
These are general criteria. No particular Atlas schedule or finite
distance computation is assumed or certified here.
