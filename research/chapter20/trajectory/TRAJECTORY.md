# Preserving future learning under a change of coordinates

The earlier Chapter 20 matrix experiments ask which distinctions survive later operations. Here the next operation includes the optimizer, its accumulated state and the next minibatch. Equality of two matrix products only answers the immediate prediction question.

We used two tests. [Execution frames](wittpath/frames.py) preserve a chosen model's own training path while allowing a different representation in the forward computation. [Trajectory selection](wittpath/selection.py) tries to choose a different model that follows a reference. The second problem remains substantially harder.

## Keep the optimizer in one coordinate system

Consider an affine layer with input factor D, output factor U and bias b. Choose a positive diagonal S and compute

~~~text
h = (S⁻¹ D)x
y = (U S)h + b
~~~

The optimizer always owns U and D. Multiplication by S and its inverse happens inside the differentiable forward computation. Backpropagation multiplies the U-side gradient by S and the D-side gradient by its inverse. Those factors cancel the coordinate changes in the gradients. With the same canonical gradients, clipping, weight decay, first and second moments and the next optimizer step are identical in exact arithmetic. Repeating the argument covers an adaptive sequence of scales held fixed for each complete step. This assumes identical batches, objective, initial parameters, randomness and optimizer state. The objective must depend on the represented output or on canonical weights. Penalizing the scaled hidden activation would change it.

In binary floating point, multiplying by a power of two shifts the exponent. With normal finite intermediate values and compatible operation order, this avoids additional rounding from the scaling. This observation motivates the candidate family. It does not guarantee bitwise identity for arbitrary hardware, reduced precision, overflow, underflow, stochastic operations, fused kernels or different reduction orders. We measured identity directly on CPU FP32. The optimizer never needs to invert an approximate history or reset a moment. The price is the two scaled weight tensors in the computation graph and a short vector of stored scales per projection.

## How scales are discovered

For each layer use up to 64 evenly spaced activation rows from a training probe. Measure unscaled latent RMS, absolute peak and corresponding U column norm. Convert each positive quantity to base-two logs after flooring at 10⁻²⁰ and subtract the mean within the vector. Call the resulting vectors a, b and c. The seven exponent proposals are zero, a, b, a/2, (a−c)/2, −c and b/2. Clip to [−4,4], round to integers, then exponentiate with base two. Ties prefer earlier candidates, starting with identity.

For each proposal, divide the latent activation by its scale. Simulate a per-token signed quantizer with levels −7 to 7 and step equal to the maximum absolute scaled entry divided by seven, floored at the smallest normal float. Restore the scale, subtract the unrounded activation, then apply U to the difference. The objective is the sum of squared output errors across the sampled rows and time points. This per-layer criterion ignores correlations across different modules. At deployment, evaluation rounds all 36 latent activations in the same forward pass. Full-precision training never uses rounded activations.

The search at steps 120, 180, 240 and 300 takes a private copy of the model and optimizer. The candidate list comes from the current snapshot. Score the **same** candidate vectors at horizons 0, 1 and 3 on a fixed probe, using three auxiliary steps on a separate training stream. Choose the lowest combined error per layer. Install the winning vectors as buffers between steps, with no gradients through the discrete decision. At the next boundary repeat from the actual trained model. Each run therefore used 12 extra trial updates. The current-only control uses the same initial probe and candidates at each boundary. A post-training control calibrates on a fresh training batch at step 360. Repeated and single-snapshot scores can be evaluated alongside one another because they share the canonical training trajectory in these runs.

## What was verified

* Six 240-step continuations. The previous and current training window hashes, initial checkpoint hashes, six recorded losses per seed, final parameter digests and full held-out scores agreed. The [reference digests](results/references.json) were extracted separately from previous checkpoints. Parameter digests cover the names and bytes in parameter order. They exclude the deliberately different execution buffers.
* Seed 35 ran two complete models side by side. All 240 training losses matched exactly. On each of 16 probes, maximum absolute discrepancies in canonical parameters, optimizer steps and both moment tensors were zero, as was the relative logit difference. See [the paired record](results/trajectory-power-35.json).
* Across 864 layer decisions, lookahead selected different scale vectors from current-only on 119 occasions. There were 27,288 changed coordinate entries, counting repeated changes. The [synthetic tests](tests/test_frames.py) compare every clipped gradient and optimizer slot across twelve complete steps, exercise nonuniform scales, and check that trial runs leave the live optimizer, model and CPU random stream intact.

### Which part matters?

On three seeds the [ablation](examples/ablation.py) holds the initial scale choice for 48 steps. **Folded** creates the identical initial power-of-two representation, but hands the scaled parameters directly to a fresh AdamW. **Real** keeps the optimizer in its original coordinates and lets the search use continuous exponents, which can also change which scale wins. Compare against the unscaled model using Frobenius norm of the logit difference divided by norm of the reference logits on a fixed independent training probe.

| Method | Initial relative gap | After 1 step | After 48 steps |
|---|---:|---:|---:|
| Powers of two inside the graph | 0 | 0 | 0 |
| Same powers folded before training | 0 | 6.63–9.05% | 15.87–19.37% |
| Continuous scales inside the graph | 2.60–3.15 × 10⁻⁷ | 2.42–10.84 × 10⁻⁶ | 3.46–15.87% |

The folded case shows why the optimizer's parameterization matters. Ordinary real-valued scaling can start with a tiny numerical perturbation and develop a large logit gap even with the algebraically correct gradient rule. Divergence by itself does not establish a loss penalty.

### Does three-step lookahead predict useful scales later?

After each decision, evaluate a separate training probe after 1, 8, 24 and 60 real updates. Each entry compares simulated four-bit logits with the corresponding unrounded logits. Means and wins use 24 paired observations per horizon, with four correlated windows per seed.

| Steps later | No scaling | Current snapshot | Lookahead | Lower with lookahead vs current |
|---|---:|---:|---:|---:|
| 1 | 0.07088 | 0.04622 | 0.04546 | 17/24 |
| 8 | 0.07998 | 0.05074 | 0.04898 | 14/24 |
| 24 | 0.08077 | 0.07596 | 0.05942 | 9/24 |
| 60 | 0.08841 | 0.08283 | 0.06671 | 12/24 |

The mean advantage at 60 steps was driven by a few large errors. Median errors were 0.06317 for current-only and 0.06332 for lookahead. The worst observed current-only gap was 0.371, versus 0.132 for lookahead. Both strongly improved final four-bit perplexity over leaving scales unchanged, but the difference between the two calibrated approaches was negligible. [Final results](FINDINGS.md) include the stronger post-training control.

## Practical boundary

Use `frame_model` before building the optimizer, then install scales between complete steps. The checkpoint's state dictionary includes the scale buffers. For training resumption, restore both the framed model and its canonical optimizer. Save the new data-stream and RNG state too. `materialize(model)` folds scales for inference. Starting a new optimizer on these exported parameters changes the future. For an ordinary model in the original optimizer coordinates, use `materialize(model, canonical=True)`. The packed activation utility is for storage and transport, and always detaches its input. The simulated quantizer is evaluation-only.
