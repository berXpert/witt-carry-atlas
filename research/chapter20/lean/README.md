# Product memory in Lean

[Address kernels](../tree/lean/README.md) cover the later nesting and substitution results in a second isolated module.

**Status.** The Python bridge matched the two arrays of 81 signatures and both inverse tables against the pass matrices. Lean 4.30.0 compiled the proofs and the six axiom reports were checked. This isolated file is outside the default library build.

The two certificates encode the pass bits on appending digit 1 after multiplication by eight specified partners. In each byte the first answer is the most significant bit. For any summary computed before the partner is known, the answers to the eight questions can be collected into a byte. The theorems `ordinary_states` and `modular_states` require at least 81 possible summary states if that byte can be recovered exactly. A factor index itself attains this bound.

The module checks each finite inverse by kernel reduction and proves the cardinal bound by deleting an input and swapping its image with the last output. The computations identifying the pass matrices with Witt orders remain external. The optional bridge reads the committed matrices, rebuilds the byte certificates and checks the inverse tables. Future formal work should certify the relevant orders at 0 and 1, connect them to the pass bits, and independently certify the exclusion of all fixed sets of seven partners.

From the repository root with the pinned Lean toolchain, run

```sh
(
  set -eu
  cd research/chapter20/lean
  python3 bridge.py ../data ProductMemory.lean
  export ELAN_TOOLCHAIN="$(cat ../../../lean/lean-toolchain)"
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  lean -o "$tmp/ProductMemory.olean" ProductMemory.lean
  LEAN_PATH="$tmp" lean AuditProductMemory.lean
)
```

The two round trips use only propext. The separation lemma is axiom-free. The general cardinality bound and both specializations use propext and Quot.sound. No sorryAx or native evaluation axiom occurs. Keep the external Witt identification separate even after successful compilation.
