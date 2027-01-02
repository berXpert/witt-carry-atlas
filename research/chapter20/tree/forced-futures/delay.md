# What can postpone a decision?

Fix the positions of the zeros. A sign position allows either 1 or 2. For a finite mask m let V(m) be the set of graph states from which some filling of m can be read. Call m undecided if V(mr) differs from V(m) for some finite mask r. This is a worst-case question over starting states, with the signs inside m free to depend on r.

**Finite graph theorem.** In each of the five graphs below, for every L ≥ 7, exactly two length-L masks are undecided. They are L signs, and L−1 signs followed by a zero.

| Graph | States | Distinct V | States admitting every mask |
|---|---:|---:|---:|
|new192|11,774|11|11,758|
|new624|11,912|16|11,888|
|new272|11,948|16|11,924|
|new184|11,989|16|11,965|
|new112|12,047|16|12,023|

[Proof by finite closure](replay/reverse112.py). Start with all states and take preimages under digit 0 or the union of preimages under 1 and 2. Closing under both maps gives exactly the family of V by reading masks backwards. The intersection contains the entrance. The check that the intersection equals the intersection of its two preimages (zero and free sign) even gives a strategy with no lookahead for filling a mask.

Apply the preimage maps of m, right to left, to this entire family. The image has size greater than one exactly when m is undecided, since the empty continuation is included. A singleton stays a singleton on prepending a letter. It also remains a singleton on extending m on the right, since the input family can only shrink. Enumeration to length seven gives the two stated masks. Closing their images under prepended signs visits only three images in each graph. Prepending zero to any of these three gives a singleton. This proves the induction for arbitrary lengths.

**Consequence.** Suppose a choice at a sign survives L further positions of the given mask and eventually has no continuation. Its next L positions must be one of those two masks. Under independent zeros of probability 1/3 their combined probability is exactly $(2/3)^{L-1}$. The upper density of such losses along any path is bounded by this number for almost every mask, simultaneously for all L ≥ 7. Indeed disjoint blocks in each residue class modulo L obey the ordinary frequency law. There is no independence assumption about successive losses.

## A sufficient arithmetic theorem to aim for

Suppose sound certificates with this same delay property cover every strictly surviving finite word from the tall entrance, each word in at least one certificate. No common finite graph is required. A losing sibling surviving L more steps then has a witness certificate containing this finite filling. For a decided next mask that certificate supplies fillings for every longer horizon, hence an infinite one by finite branching. Thus the same delay bound would hold for actual losses.

For a given infinite mask let B be the set of depths at which **some** assignment fails for the first time. If B has upper density zero, the forced decisions with delay at most L also have density zero. Each is within L places before a member of B, by taking a longest live prefix of the losing subtree and extending it one step. Thus the upper density of all forced decisions is at most $(2/3)^{L-1}$ for each L. Let L tend to infinity and apply the [forced-choice proposition](Returns-35.md). Positive mask probability of the zero-density hypothesis suffices for dimension one.

Both arithmetic hypotheses remain open. Coverage of every short word somewhere in a graph gives no guarantee of coverage from the entrance. Even the five graphs together do not settle the question. A useful falsification test is to find a surviving signed prefix followed by a viable seven-position mask with a zero in its first six positions, then exhibit an extension mask killing every filling of that suffix.
