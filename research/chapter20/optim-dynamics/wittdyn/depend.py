"""Structural row dependencies and sparse execution for the pinned nanochat CPU GPT.

Positions are shared by all examples in a batch. This specializes a known
graph. Never infer absence of an edge from the value of one activation.
"""
from dataclasses import dataclass
from operator import index

import torch
from torch import nn
from torch.nn import functional as F


def _int(value):
    if isinstance(value, bool) or isinstance(value, torch.Tensor) and (
            value.ndim or value.dtype == torch.bool):
        raise TypeError("expected integer indices")
    return index(value)


@dataclass(frozen=True)
class Dependencies:
    length: int
    positions: tuple
    windows: tuple
    layers: tuple
    embeddings: tuple


def dependency_plan(length, positions, windows):
    """Propagate output positions backwards through causal residual blocks.

    windows is a sequence of inclusive left distances, with -1 for unlimited.
    layers[i] holds the required input rows of block i, layers[i+1] its outputs.
    embeddings includes predecessors for nanochat's one-token smear.
    """
    n = _int(length)
    out = tuple(map(_int, positions))
    widths = tuple(map(_int, windows))
    if n < 2 or not out or min(out) < 0 or max(out) >= n:
        raise ValueError("expected length >= 2 and valid nonempty output rows")
    if not widths or min(widths) < -1:
        raise ValueError("expected causal left distances >= -1")
    rows = [tuple(sorted(set(out)))]
    for w in reversed(widths):
        # Merge ordered backward intervals. Include the residual at distance 0.
        inputs = []
        for q in rows[-1]:
            lo = 0 if w < 0 else max(0, q-w)
            if inputs:
                lo = max(lo, inputs[-1]+1)
            inputs.extend(range(lo, q+1))
        rows.append(tuple(inputs))
    rows.reverse()
    # Each block's x0 injection is already a subset of the first input.
    # The mid-layer backout also reads only requested final rows.
    emb = set(rows[0])
    emb.update(i-1 for i in rows[0] if i)
    return Dependencies(n, out, widths, tuple(rows), tuple(sorted(emb)))


def _windows(m):
    result = []
    for left, right in m.window_sizes:
        if _int(right) != 0:
            raise ValueError("only causal windows are supported")
        result.append(_int(left))
    if len(result) != len(m.transformer.h) or len(result) != m.config.n_layer:
        raise ValueError("inconsistent layer count")
    return tuple(result)


def _check(m):
    from nanochat.gpt import (GPT, Block, MLP, CausalSelfAttention, Linear,
                              COMPUTE_DTYPE)
    from wittalgebra.observe import IOProjection

    def require(module, *kinds):
        if type(module) not in kinds:
            raise TypeError("unsupported module in pinned nanochat GPT")

    require(m, GPT)
    if COMPUTE_DTYPE != torch.float32 or m.cos.device.type != "cpu":
        raise TypeError("requires float32 CPU nanochat")
    for p in (*m.parameters(), m.cos, m.sin):
        if p.dtype != torch.float32 or p.device.type != "cpu":
            raise TypeError("requires float32 CPU weights and rotary tables")
    require(m.transformer.wte, nn.Embedding)
    require(m.smear_gate, Linear)
    require(m.lm_head, Linear, nn.Linear, IOProjection)
    for ve in m.value_embeds.values():
        require(ve, nn.Embedding)
    for b in m.transformer.h:
        require(b, Block)
        require(b.mlp, MLP)
        require(b.attn, CausalSelfAttention)
        a = b.attn
        if a.ve_gate is not None:
            require(a.ve_gate, Linear)
        for op in (a.c_q, a.c_k, a.c_v, a.c_proj, b.mlp.c_fc, b.mlp.c_proj):
            require(op, Linear, nn.Linear, IOProjection)
    for op in m.modules():
        if "forward" in vars(op) or op._forward_hooks or op._forward_pre_hooks or op._backward_hooks:
            raise TypeError("unsupported patched model or module hooks")
        if type(op) is IOProjection and op.parts != 1:
            raise TypeError("expected one output part")
        if type(op) is nn.Embedding and (op.max_norm is not None or op.scale_grad_by_freq):
            raise TypeError("requires row-local embedding lookups and gradients")


def _indices(source, target):
    """Cheap slice for a connected interval. Keep original order otherwise."""
    if source == target:
        return None
    loc = {v:i for i,v in enumerate(source)}
    picks = [loc[v] for v in target]
    if not picks:
        return slice(0, 0)
    if picks == list(range(picks[0], picks[0]+len(picks))):
        return slice(picks[0], picks[0]+len(picks))
    return torch.tensor(picks, dtype=torch.long)


def _take(x, rows):
    if rows is None:
        return x
    if isinstance(rows, slice):
        return x[:, rows]
    return x.index_select(1, rows)


def _mask(keys, queries, width):
    if keys == queries and keys[-1]-keys[0]+1 == len(keys):
        return None
    q, k = torch.tensor(queries)[:, None], torch.tensor(keys)[None, :]
    allowed = k <= q
    if width >= 0:
        allowed &= (q-k <= width)
    return allowed


def _partial(block, x, ve, cos, sin, queries, mask):
    from nanochat.gpt import apply_rotary_emb, norm
    a = block.attn
    b, size, _ = x.size()
    base = _take(x, queries)
    u = norm(x)
    q = a.c_q(_take(u, queries)).view(b, base.size(1), a.n_head, a.head_dim)
    k = a.c_k(u).view(b, size, a.n_kv_head, a.head_dim)
    v = a.c_v(u).view_as(k)
    if ve is not None:
        gate = 3 * torch.sigmoid(a.ve_gate(u[..., :a.ve_gate_channels]))
        v = v + gate.unsqueeze(-1) * ve.view_as(v)
    q = norm(apply_rotary_emb(q, _take(cos, queries), _take(sin, queries))) * 1.2
    k = norm(apply_rotary_emb(k, cos, sin)) * 1.2
    y = F.scaled_dot_product_attention(
        q.transpose(1,2), k.transpose(1,2), v.transpose(1,2),
        attn_mask=mask, enable_gqa=a.n_head != a.n_kv_head)
    y = y.transpose(1,2).contiguous().view_as(base)
    base = base + a.c_proj(y)
    return base + block.mlp(norm(base))


class RowProgram:
    """Reuse indices and masks across batches while keeping the actual weights live.

    Only pinned, unmodified, cache-free CPU float32 GPTs are supported. Rebuild
    after structural changes. Changing the set of rows can affect rounding.
    """
    def __init__(self, model, length, positions):
        _check(model)
        self.model = model
        self.plan = d = dependency_plan(length, positions, _windows(model))
        if d.length > model.cos.size(1):
            raise ValueError("length exceeds the rotary tables")
        full = tuple(range(d.length))
        self.structure = tuple(model.modules())
        # A program created for inference must remain usable for later training.
        with torch.inference_mode(False):
            self.emb = _indices(full, d.embeddings)
            self.current = _indices(d.embeddings, d.layers[0])
            self.prev = _indices(d.embeddings, tuple(i-1 for i in d.layers[0] if i))
            self.steps = []
            for i,w in enumerate(d.windows):
                keys, queries = d.layers[i:i+2]
                self.steps.append((_indices(full, keys), _indices(d.layers[0], keys),
                                   _indices(keys, queries), _mask(keys, queries, w)))
            self.backout = _indices(d.layers[len(d.windows)//2+1], d.layers[-1])
            self.output = _indices(d.layers[-1], d.positions)

    def __call__(self, ids):
        """Return logits of shape (batch, len(positions), vocab), keeping repeats."""
        from nanochat.gpt import norm
        m, d = self.model, self.plan
        if ids.ndim != 2 or ids.shape[0] < 1 or ids.shape[1] != d.length:
            raise ValueError("expected a nonempty batch with the planned length")
        if ids.device.type != "cpu" or ids.dtype not in (torch.long, torch.int32):
            raise TypeError("expected CPU integer token ids")
        if torch.is_autocast_enabled("cpu"):
            raise TypeError("autocast is unsupported")
        if _windows(m) != d.windows or self.structure != tuple(m.modules()):
            raise ValueError("model changed, rebuild the row program")
        _check(m)
        emb = norm(m.transformer.wte(_take(ids, self.emb)))
        cur = _take(emb, self.current)
        off = int(d.layers[0][0] == 0)
        gate = m.smear_lambda * torch.sigmoid(m.smear_gate(cur[:,off:,:24]))
        x = torch.cat((cur[:,:off], cur[:,off:] + gate*_take(emb, self.prev)), 1)
        x0 = x
        full = m.cos[:,:d.length], m.sin[:,:d.length]
        for i, (block, step) in enumerate(zip(m.transformer.h, self.steps)):
            keys, initial, queries, mask = step
            x = m.resid_lambdas[i]*x + m.x0_lambdas[i]*_take(x0, initial)
            ve = m.value_embeds[str(i)](_take(ids, keys)) if str(i) in m.value_embeds else None
            cos, sin = (_take(t, keys) for t in full)
            if mask is None:
                x = block(x, ve, (cos, sin), m.window_sizes[i], None)
            else:
                x = _partial(block, x, ve, cos, sin, queries, mask)
            if i == len(self.steps)//2:
                mid = _take(x, self.backout)
        x = norm(x - m.backout_lambda * mid)
        logits = m.lm_head(x)[..., :m.config.vocab_size]
        return _take(15 * torch.tanh(logits.float()/15), self.output)


@dataclass(frozen=True)
class CalibratedSuffix:
    """Probe-selected suffix. Agreement is empirical on the calibration batch."""
    model: nn.Module
    plan: Dependencies
    batch: int
    span: int

    def __call__(self, ids):
        from wittstep.suffix import suffix_logits
        if (tuple(ids.shape) != (self.batch, self.plan.length)
                or ids.device.type != "cpu" or ids.dtype != torch.long):
            raise ValueError("expected CPU int64 ids matching calibration shape")
        if torch.is_autocast_enabled("cpu"):
            raise TypeError("autocast is unsupported")
        _check(self.model)
        if _windows(self.model) != self.plan.windows:
            raise ValueError("attention windows changed since calibration")
        start = self.plan.length-_int(self.span)
        if start < 0 or start > min(self.plan.positions):
            raise ValueError("suffix does not cover the requested positions")
        z = suffix_logits(self.model, ids, self.span, stable=True)
        return z[:,tuple(i-start for i in self.plan.positions)]


def calibrate_suffix(model, ids, positions, targets):
    """Find a live suffix with identical logits and CE gradients on one batch.

    Double the suffix on disagreement, ending at the full context. Reuses
    wittstep's temporary module substitutions, so avoid concurrent forwards.
    This does not change .grad or guarantee equality on subsequent batches.
    """
    _check(model)
    if ids.ndim != 2 or ids.size(0) < 1 or not torch.is_grad_enabled():
        raise ValueError("expected a nonempty 2D batch with gradients enabled")
    plan = dependency_plan(ids.size(1), positions, _windows(model))
    if (targets.shape != (ids.size(0), len(plan.positions))
            or targets.device.type != "cpu" or targets.dtype != torch.long):
        raise ValueError("expected one integer target per requested logit row")
    if plan.length > model.cos.size(1):
        raise ValueError("length exceeds rotary tables")
    weights = tuple(p for p in model.parameters() if p.requires_grad)
    if not weights:
        raise ValueError("expected trainable parameters")

    def evaluate(program):
        z = program(ids)
        loss = F.cross_entropy(z.flatten(0,1),targets.flatten())
        if not torch.isfinite(loss):
            raise ValueError("nonfinite calibration loss")
        return z.detach(), torch.autograd.grad(loss,weights)

    full = CalibratedSuffix(model, plan, ids.size(0), plan.length)
    reference, grads = evaluate(full)
    span = plan.length-min(plan.positions)
    while span < plan.length:
        candidate = CalibratedSuffix(model, plan, ids.size(0), span)
        z, g = evaluate(candidate)
        if torch.equal(z,reference) and all(torch.equal(x,y) for x,y in zip(g,grads)):
            return candidate
        span *= 2
    return full
