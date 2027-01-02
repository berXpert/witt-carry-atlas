# Packed Apple GPU inference

This experiment targets an individual hierarchical QKV projection. The strongest result
was at width 1,024 with 32 tokens. Rounding physical rank 85 up to 88 with zeroes
reduced the packed projection time from 269 to 119 µs while adding 1.66% to its
coefficient storage. Dense PyTorch still won at 87 µs. With one token the same
padded projection took 46 µs versus 63 µs for dense PyTorch. These are warm
throughput measurements on one Apple M1 Pro. A full language model also pays for
attention, basis changes and other layers.

## Usage

```python
import torch
from witttree import TreeProjection
from witttree.metal import available, pack

if available():
    projection = TreeProjection(96, 96, 4, {2: 10, 4: 10}, parts=3)
    # Load the trained state before taking this frozen snapshot.
    packed = pack(projection)
    x = torch.randn(2, 16, 96, device="mps")
    with torch.inference_mode():
        qkv = packed(x)
        kv = packed(x, start=1, end=3)
```

Packing accepts CPU or MPS float32 weights and copies the coefficients once
through CPU memory into MPS buffers. Release the source model if memory matters.
Repack after any weight update. Use the eager module for training and for
machines without `torch.mps.compile_shader`. The implementation assumes
32-lane SIMD groups and rejects inputs outside its 32-bit indexing range.

One dispatch applies every down factor to the input child. A second dispatch
reads each required sibling summary directly, accumulates all up projections
with the leaf block and bias, and writes the selected output parts. A global
factor reads its own summary. Empty trees use only the second dispatch.
There is no explicit matrix assembly in either packing or inference. The
intermediate holds `tokens * sum(h * rank[h])` floats. Noncontiguous inputs
also require a contiguous copy.

When token count, both leaf dimensions and all physical ranks are multiples of
eight, each SIMD group computes an 8 by 8 output tile with SIMD matrix
instructions. Otherwise a SIMD group computes a dot product for one or four
tokens per row. For aligned leaf dimensions, `pack(projection, pad_ranks=True)`
rounds each physical rank up to a multiple of eight, preserving the exact
mathematical map and logical ranks. Padding tiny ranks can cost a substantial
fraction of storage. The default keeps exactly the source coefficient count.
A difference for one token is timing variation or memory layout, since the
one-token path always uses dot products.

## Reproduction

Base `4139cae1`. Run from the rank-tree directory on Apple silicon with
PyTorch 2.14.1 and GPU access.

```sh
PYTHONPATH=. .venv/bin/python -B -m unittest discover -s tests -p test_metal.py -v
PYTHONPATH=. .venv/bin/python -B -m examples.kernel
```

The five GPU tests check dense and eager agreement, split output parts,
sibling and global factors, omitted levels, bias, noncontiguous inputs,
empty batches, snapshot independence, padding and input checks.
On a host without an MPS shader compiler, the tests skip.

The benchmark uses float32, seed 35, one CPU thread, four leaves and
three outputs per input channel. Both sibling levels have rank
`floor(width / 12)` and random nonzero up factors. The reference is
`torch.nn.functional.linear` applied to the preassembled equivalent dense
weight on MPS. The eager and packed paths use the same randomly sampled
coefficients. The maximum absolute discrepancy of any path from
the dense reference was 6.44 × 10⁻⁶. This tests numerical implementation,
with no assessment of approximation error against an independently trained
dense model.

Times below are microseconds per call. Each value is the median of nine
trials with rotating method order after eight warmups. A warm trial queues
64 calls between synchronizations. A latency trial synchronizes before and
after one call. At width 1,024 both packed layouts use the same input and
same reference in each trial.

| Width | Tokens | Warm dense | Warm eager | Warm packed | Warm padded | Latency dense | Latency eager | Latency packed | Latency padded |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 96 | 1 | 19.8 | 395.3 | 24.6 | — | 242.3 | 685.7 | 259.5 | — |
| 96 | 32 | 21.1 | 418.4 | 20.0 | — | 256.1 | 693.4 | 243.4 | — |
| 768 | 1 | 38.7 | 431.3 | 39.4 | — | 278.5 | 695.8 | 268.1 | — |
| 768 | 32 | 66.8 | 482.7 | 81.2 | — | 348.2 | 825.0 | 341.0 | — |
| 1024 | 1 | 63.2 | 441.8 | 50.6 | 45.7 | 305.0 | 733.0 | 288.3 | 288.1 |
| 1024 | 32 | 86.9 | 530.9 | 268.6 | 119.1 | 319.6 | 799.9 | 481.4 | 337.3 |

| Width | Logical rank per level | Dense floats | Packed floats | Padded floats |
|---:|---:|---:|---:|---:|
| 96 | 8 | 27,648 | 13,056 | Same |
| 768 | 64 | 1,769,472 | 835,584 | Same |
| 1,024 | 85 | 3,145,728 | 1,482,752 | 1,507,328 |

The benchmark excludes packing and first calls from warm timings. CPU
packing took 0.96–1.48 ms in this run. First calls took 0.52–2.76 ms
with previously compiled kernels, and up to 72 ms in earlier runs with
new signatures. Driver caches, clock speed and concurrent work affect these
numbers. Small gaps changed sign across runs. The robust finding here is
the large improvement over the eager implementation and the benefit of
padding for 32 tokens at width 1,024. There is no consistent speed advantage
over dense PyTorch across these shapes.
