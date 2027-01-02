# Choosing coordinates to improve learning

An affine map can be stored as two rectangular matrices. Write its action on a column x as U D x + b. Insert any invertible matrix R of the rank dimension. Replacing U by U R and D by R⁻¹ D leaves the represented map unchanged in exact arithmetic. When the next AdamW update is taken in these new coordinates, the change in the product generally differs.

[Library](wittlearn/coordinates.py) · [Unit tests](tests/test_coordinates.py) · [Standalone example](examples/demo.py) · [Language model experiment](examples/coordinates.py) · [Results](FINDINGS.md)

## Using the selector

The model must contain independent trainable `wittalgebra.observe.IOProjection` factors with no shared parameter aliases. Use a deterministic CPU model in evaluation mode, with gradients enabled for the factors. The loss receives the model and an arbitrary batch and returns a finite scalar. Use separate training batches for gradient measurements, short trial updates and their scores. Preserve validation and test splits for evaluation.

~~~python
import torch
from torch import nn
from wittalgebra.observe import IOProjection
from wittlearn import discover_coordinates

torch.manual_seed(35)
model = IOProjection(torch.randn(4,8),torch.randn(6,4),torch.zeros(6)).eval()
target = torch.randn(8,6)
data = [(x,x@target) for x in torch.randn(14,32,8)]

def loss(m,batch):
    x,y = batch
    return nn.functional.mse_loss(m(x),y)

direct,info = discover_coordinates(model,loss,data[:6],methods=("axes",))
chosen,search = discover_coordinates(model,loss,data[:6],
                                     trial=data[6:10],score=data[10:])
print(search.chosen,search.scores)
torch.testing.assert_close(chosen(data[0][0]),model(data[0][0]),atol=1e-5,rtol=1e-5)
optimizer = torch.optim.AdamW(chosen.parameters(),lr=.001)
chosen.train()
~~~

The search deep-copies the model. Every candidate gets its own disposable AdamW with clipping at 1, weight decay 0.01 and constant trial learning rate (default 0.0005). We choose the lowest mean loss on the scoring batches. Ties follow candidate order. Every trial update is discarded. Create a **fresh optimizer** on the returned parameters. Existing Adam moments, gradients and external references to the old factors are not transferred. This is a restart mechanism. Repeatedly applying it during live training without handling optimizer state is untested.

The direct route learns an orientation from gradients with no trial optimizers. It proved particularly useful in the nanochat experiments. The default search includes the unchanged input because unconstrained transformations can make other tasks worse. In the [toy regression demo](examples/demo.py), for example, the original reached test MSE 0.0153 and balancing reached 0.0716. An initial six-way search, lacking an unchanged option, selected a random rotation with MSE 0.0707. Including the original corrected that decision. A finite trial can still favor a poor long-run option.

## Deriving the gradient-based coordinates

Start in the earlier equal-norm representation, using one positive scale per rank component. This removes arbitrary input scale disparities before measuring anything. With Frobenius inner products, let G and H be the gradients of the batch loss with respect to U and D. Under the change above, the new gradients are G R⁻ᵀ and Rᵀ H. This follows by differentiating the inverse substitutions for the old parameters.

Form the small rank-by-rank matrices A = Σ GᵀG and B = Σ H Hᵀ from separate batch losses. Add the same scalar ridge to both diagonals, 0.01 times (tr A + tr B)/(2r) for rank r. A layer with zero gradient energy gets identity matrices. We measure the following proxy for local loss sensitivity.

~~~text
M = R Rᵀ
J(M) = trace(A M⁻¹) + trace(B M)
~~~

Without regularization this is the sum of squared transformed batch-gradient norms. It is proportional to the expected squared **first-order** change in each batch loss, summed across batches, for equal-variance independent parameter perturbations in the new coordinates. It does not predict descent by itself. Isotropic noise and AdamW have different update laws. These are gradients of batch means, so changing batch construction can also change the fit.

For positive definite A and B the unique optimal M satisfies M B M = A. To see global optimality, put C = B¹ᐟ² A B¹ᐟ² and X = B¹ᐟ² M B¹ᐟ². The excess of tr X + tr(C X⁻¹) above 2 tr(C¹ᐟ²) is the squared Frobenius norm of X¹ᐟ² − X⁻¹ᐟ² C¹ᐟ². It vanishes exactly at X = C¹ᐟ². Therefore

~~~text
M = B⁻¹ᐟ² (B¹ᐟ² A B¹ᐟ²)¹ᐟ² B⁻¹ᐟ²
R₀ = M¹ᐟ²
~~~

[metric_transform](wittlearn/coordinates.py) computes symmetric roots by eigendecomposition in float64. The library clips the eigenvalues of R₀ to [1/2, 2] during discovery. This is a numerical safeguard after the solve. The optimum argument covers the unclipped problem. The bound applies after initial equal-norm balancing.

## The remaining freedom is useful

Every R₀ Q for orthogonal Q gives the same M, even after clipping R₀. Diagonalize the transformed sum of the two gradient Grams to determine Q.

~~~text
T = R₀⁻¹ A R₀⁻ᵀ + R₀ᵀ B R₀
T Q = Q Λ
R = R₀ Q
~~~

The transformation keeps J fixed and concentrates joint gradient energy along separate axes. With no clipping, the two terms of T are identical by M B M = A. The rotation then diagonalizes both. An elementwise adaptive optimizer can follow a different path in this frame. Adam's first and second moments are maintained separately for each weight entry. A rotation mixes gradients, and taking coordinatewise squares generally fails to commute with that mixing.

| Option | How R is chosen |
|---|---|
| `original` | Retain supplied factors, including their original scales |
| `balanced` | Prior equal-norm initialization, no further change |
| `rms` | After balancing, multiply U by (output width/input width)¹ᐟ⁴ and divide D by that scalar |
| `diagonal` | Use the clipped fourth root of Aⱼⱼ / Bⱼⱼ per component |
| `metric` | Symmetric R₀ above |
| `axes` | R₀ with the gradient-derived orthogonal rotation Q |
| `random` | Seeded orthogonal QR rotation of balanced factors, with no metric scaling |

For a map from i inputs to o outputs at rank r, Gram accumulation takes O((i+o) r²) arithmetic per gradient observation. The small symmetric solves cost O(r³). The same complexity bounds the additional factor operations, with O(r²) Gram state per layer. Training the temporary models and collecting gradients dominate cost in our tests. The code uses CPU float64 for the small solves. Reported factor checks use Gram products, which can suffer cancellation near machine precision. The experiments also measure a direct fresh forward discrepancy. Ill-conditioned or nonfinite transformations can be rejected.

This experiment is related to [SOAP's use of Adam in a preconditioner's eigenbasis](https://arxiv.org/abs/2409.11321) and [work on learning with parameter symmetries](https://arxiv.org/abs/2504.15399). Our implementation changes the two factors once at an optimizer restart. It uses the existing AdamW implementation unchanged for the remainder of training. We make no claim to have established an optimum for training loss or a new general optimizer.
