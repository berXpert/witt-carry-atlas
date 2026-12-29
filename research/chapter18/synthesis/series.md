# Papers I–V · Editorial handoff

[Manuscripts I–V](../papers/README.md) · [S1 common definitions and comparison](README.md) · [Chapter roadmap](../ROADMAP.md)

S1 is a dedicated milestone within Chapter 18. It fixes a common
language for Cycle 45, Contact K11 and Duality D11. The next research
cycles remain 46, K12 and D12. A paper number specifies an argument
and its dependencies. It does not imply publication or formal verification.

## The five papers

| Paper | Title | Main question | Current material |
|---|---|---|---|
| I | Filtered Frobenius Obstructions, Arithmetic Realizability and Carry Transport | Which partial measurements lift, and which digit tests survive a pair? | [Foundation](../synthetic/README.md), with [formal quotient](../formal20/README.md) |
| II | Arithmetic Realizability and Parameter Geometry | When do compatible measurements arise from a word? | [Research draft through §47](../synthetic2/README.md), [realization bound](../mid45/README.md) |
| III | Filtered Graph Obstructions and Normalized Contact | Which graph depth and graded coefficient give contact? | [K1](../contact-class/README.md) through [K11](../contact-class/k11/README.md), ready for manuscript assembly |
| IV | Dual Measurements, Cartier Pairings and Arithmetic Transport | Which functionals descend, and how do they transform? | [D1](../duality/README.md) through [D11](../duality/ROADMAP.md#d11-results), ready to begin drafting |
| V | Intrinsic Arithmetic Measurements and Predictive Quotients | Which measurements suffice for a specified future? | [S1 §§3–5](README.md#3-when-measurements-agree) supply a first comparison and counterexamples. General theory remains prospective. |

## Reading order and boundaries

* **I → II.** Use the linear lift space as the ambient space.
  Compare the actual image before and after parameter changes.
  Carry the positive insertion bound as an existence theorem.
  Do not infer mixing, computation time or prescribed diagonal
  survival from a word-length estimate.
* **I → III.** Begin with the graph complex and the rounded
  precision sequence in S1 §2. Prove the [transfer](../contact11/README.md)
  before identifying depth with contact. Separate the [23-unit
  decoder](../contact-class/k11/README.md) from the [all-length
  parent theorem](../contact-class/k11/transport.md). Place the
  [interior-zero theorem](../contact45/README.md) in a separate
  section with its own entrance, orientation and target.
* **I → IV.** Start with residue duality and the adjoints of
  Frobenius, truncation and substitution. Use the graph annihilator
  as the first application to III. Develop [transport](../duality/README.md)
  and the [truncated stabilizer](../duality/formal11/README.md)
  before counting [normalized outputs](../duality/review11/README.md).
  A perfect finite pairing alone supplies no global determinant formula.
* **II, III, IV → V.** Start from equality of partitions and give
  two worked comparisons. One is a faithful observable of a stable
  action. The other separates current contact, future contact and
  next-orbit prediction on exactly the same words. Establish whether
  the proposed states admit a carry transition before calling them a
  dynamical system.

## Handoffs for the next synthesis review

| Owner | Assignment | Evidence to bring back |
|---|---|---|
| Main thread · Paper II | Compare probe width and access to the probe at a fixed prefix length. | State an actual prefix domain for each equality of measurements and exhibit any missing inputs. |
| Contact thread · Paper III | Decide whether a single fixed continuation ever distinguishes all four D6 futures. | Give a witness checked by the primitive row or an all-length exclusion. Keep the two-test result as a control. |
| Duality thread · Paper IV | Compare dual tests for the parent trit with tests separating the 242-way labeled fiber. | Record which preprocessing, signs and parameter choices each test uses and count output trits separately from input support. |
| Astra Lean | Compare the graph quotient with the cube quotient and their polar duals at rounded cuts. | Prove the maps commute with reduction or isolate the first missing finite-jet lemma. Keep arithmetic inputs explicit. |
| Vela · synthesis | Reconcile the three reports and maintain the shared theorem statements. | Include a separating pair for every strict refinement and a factorization for each sufficiency claim. |

## Standard record for a comparison

1. Give the word family, initial and interior zeros, stop, scale and field.
2. List observations, externally supplied labels, parameter group and
   whether a single substitution acts on every component.
3. Give each absolute exclusive cut, the origin of relative cuts,
   and every projection or normalization in order.
4. State which continuation is supplied, whether the present stop is
   included, and how nonties, ineligibility and unresolved tails are returned.
5. Specify the target partition and the cost unit. Count coordinate
   accesses, linear outputs, arbitrary stored trits and states separately.
6. Attach a proof or counterexample, finite replay range and any Lean
   theorem with its assumptions. Cite a frozen integrated base for new tests.

S1 closes the notation and common-domain comparison. S2 should
revisit the table when at least one thread changes a domain, a
measurement or a proven refinement. Preserve the S1 snapshot so
later improvements can be compared on their original hypotheses.
