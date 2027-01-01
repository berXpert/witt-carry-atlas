# Address kernels for 35

Starting commit `2131bbe633af15925602d6932e2a8b29bc2cec40`. This standalone module compiled with Lean 4.30.0 and imports only Std. Local Python arithmetic checks passed for the three companions, the sixth power and both nesting equations at indices 0 through 100. All eight axiom reports passed. Five are axiom-free. The nesting and closed form proofs use propext and Quot.sound. Substitution uses Quot.sound.

With the Atlas Lean toolchain active, run `lean AddressKernels.lean` from this directory. The file prints the eight axiom reports. This is separate from the default library build.

The first six declarations concern natural numbers. The closed form is stated after clearing the denominator 80. The substitution argument requires an injective coordinate change, the composition rule for powers and the conjugacy at every natural index. The last declaration specializes the substitution law to 5 and 7. The actual Cayley series, 3-adic continuity, general-width orbit orders and safe switching of Witt histories remain external.
