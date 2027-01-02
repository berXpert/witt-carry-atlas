"""Initialize low-rank nanochat projections without a dense projection checkpoint.

CPU float32, pinned upstream GPT layout. The optional upstream module is
imported only when building a GPT. The standalone factor initializer and
rank allocator require no upstream checkout.
"""
from heapq import heappop, heappush
import math
from operator import index

import torch
from torch import nn
from wittalgebra.observe import IOProjection


def proportional_ranks(shapes, budget, *, step=8):
    """Allocate a total scalar budget to (input, output) shapes.

    Charge an output bias for every map. Allocate one positive rank step
    to each map, then choose the smallest next factor/dense weight ratio
    that fits. Ties follow mapping insertion order.
    """
    step = index(step)
    budget = index(budget)
    pairs = [(index(i),index(o)) for i,o in shapes.values()]
    if not pairs or step<1 or any(min(i,o)<step for i,o in pairs):
        raise ValueError("need nonempty positive shapes at least as wide as step")
    available = budget-sum(o+step*(i+o) for i,o in pairs)
    if available<0:
        raise ValueError("budget too small for minimum ranks and intercepts")
    ranks = [step]*len(pairs)
    queue = []
    def schedule(j):
        i,o = pairs[j]
        k = ranks[j]+step
        if k<=min(i,o):
            heappush(queue,(k*(i+o)/(i*o),j))
    for j in range(len(pairs)):
        schedule(j)
    while queue:
        _,j = heappop(queue)
        cost = step*sum(pairs[j])
        if cost<=available:
            available -= cost
            ranks[j] += step
            schedule(j)
    return dict(zip(shapes,ranks))


@torch.no_grad()
def random_projection(inputs,outputs,rank,*,generator,gain=1.,residual=False,
                      method="orthogonal"):
    """Draw two factors of a new trainable CPU float32 affine projection.

    Nonresidual maps have target weight RMS gain/sqrt(inputs). Residual
    outputs are zero initially with live inputs and trainable intercepts.
    """
    i,o,r = map(index,(inputs,outputs,rank))
    if (not 1<=r<=min(i,o) or not math.isfinite(gain) or gain<=0 or
            method not in ("orthogonal","iid","unit")):
        raise ValueError("invalid rank, gain or initialization method")
    def basis(d):
        z = torch.randn(d,r,generator=generator,device="cpu",dtype=torch.float32)
        if method=="iid":
            return z/math.sqrt(d)
        return torch.linalg.qr(z,mode="reduced").Q
    down = basis(i).T
    if residual:
        # Match expected output variance of an iid first update to the
        # initially zero output factor or use unit rows for the ablation.
        down = down*(1. if method=="unit" else math.sqrt(i/r))
        up = torch.zeros(o,r,device="cpu",dtype=torch.float32)
    else:
        norm = math.sqrt(gain*math.sqrt(o/r))
        up = basis(o)*norm
        down = down*norm
    return IOProjection(down,up,up.new_zeros(o))


def _advance_uniform(size):
    # Reproduce CPU generator advances of an untouched reference model
    # without creating any of its large untrained weight matrices.
    scratch = torch.empty(1024,dtype=torch.float32,device="cpu")
    while size>0:
        scratch[:min(size,1024)].uniform_()
        size -= 1024


@torch.no_grad()
def build_factorized_nanochat(config,*,seed=35,fraction=.5,method="orthogonal",step=8):
    """Return a fresh (model, ranks) for the supported nanochat revision.

    The fraction caps factors and intercepts as a share of the original
    Q/K/V, attention output and two MLP projection weights. Construct only
    metadata for the original target projections. No dense teacher, data
    or callbacks are required. Use a fresh AdamW on the returned model.
    """
    from nanochat.gpt import GPT, COMPUTE_DTYPE
    if (not 0<fraction<=1 or torch.get_default_dtype()!=torch.float32 or
            COMPUTE_DTYPE!=torch.float32 or config.n_layer<1):
        raise ValueError("use float32, a positive depth and a fraction in (0,1]")
    seed = index(seed)
    with torch.device("meta"):
        m = GPT(config,pad_vocab_size_to=1)

    shapes = {name:(layer.in_features,layer.out_features) for name,layer in m.named_modules()
              if name.startswith("transformer.h.") and name.endswith(
                  (".attn.c_q",".attn.c_k",".attn.c_v",".attn.c_proj",".mlp.c_fc",".mlp.c_proj"))}
    if len(shapes)!=6*config.n_layer:
        raise ValueError("unsupported upstream projection layout")
    budget = int(fraction*sum(i*o for i,o in shapes.values()))
    ranks = proportional_ranks(shapes,budget,step=step)
    # Match upstream CPU constructor and init_weights RNG for the common
    # embeddings, gates, head and scalars. The low-rank factors have a
    # private RNG stream. Only the shared weights need paired values.
    with torch.random.fork_rng(devices=[]):
        torch.random.default_generator.manual_seed(seed)
        for layer in m.modules():
            if isinstance(layer,nn.Embedding):
                torch.empty(layer.weight.shape,device="cpu").normal_()
            elif isinstance(layer,nn.Linear):
                _advance_uniform(layer.weight.numel())
        for name in shapes:
            path,attr = name.rsplit(".",1)
            setattr(m.get_submodule(path),attr,nn.Identity())
        m.to_empty(device="cpu")
        nn.init.normal_(m.transformer.wte.weight,std=.8)
        nn.init.normal_(m.lm_head.weight,std=.001)
        for name,(i,o) in shapes.items():
            if not name.endswith(".c_proj"):
                _advance_uniform(i*o)
        for j in range(config.n_layer):
            m.resid_lambdas[j] = 1.15-.10*j/max(config.n_layer-1,1)
            m.x0_lambdas[j] = .20-.15*j/max(config.n_layer-1,1)
        m.smear_lambda.zero_()
        m.backout_lambda.fill_(.2)
        m.smear_gate.weight.uniform_(0.,.02)
        bound = 3**.5*config.n_embd**-.5
        for ve in m.value_embeds.values():
            ve.weight.uniform_(-bound,bound)
        for block in m.transformer.h:
            if block.attn.ve_gate is not None:
                block.attn.ve_gate.weight.uniform_(0.,.02)
        m.cos,m.sin = m._precompute_rotary_embeddings(m.rotary_seq_len,
                                                       config.n_embd//config.n_head)
    generator = torch.Generator().manual_seed(seed+10000)
    for name,(i,o) in shapes.items():
        fitted = random_projection(i,o,ranks[name],generator=generator,
                                   gain=.4 if name.endswith(".c_fc") else 1.,
                                   residual=name.endswith(".c_proj"),method=method)
        path,attr = name.rsplit(".",1)
        setattr(m.get_submodule(path),attr,fitted)
    return m,ranks
