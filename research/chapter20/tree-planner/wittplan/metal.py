"""Inference-only packing for the float32 nanochat GPT pilot.

The block path keeps GPT.forward. The prefill path specializes the complete
forward pass. Equal-head, uncached causal blocks may be dense or fitted.
The upstream source revision and results are specified in METAL.md.
"""
from copy import deepcopy
from functools import lru_cache

import torch
from torch import nn
from torch.nn import functional as F
from wittalgebra.observe import IOProjection


def metal_available():
    return torch.backends.mps.is_available() and hasattr(torch.mps,"compile_shader")


_MSL = """
#include <metal_stdlib>
using namespace metal;

// Each SIMD group evaluates both half-heads for one token in one of Q,K,V.
// Adjacent lanes read adjacent columns of the transposed output factors.
kernel void heads(device float* out, device const float* z, device const float* w,
                  device const float* cs, device const float* sn, device const float* ve,
                  constant uint &tokens, constant uint &time, constant uint &heads,
                  constant uint &dim, constant uint &rq, constant uint &rk, constant uint &rv,
                  constant uint &gated, uint i [[thread_position_in_grid]],
                  uint lane [[thread_index_in_simdgroup]]) {
    uint halfd = dim / 2, width = dim * heads;
    uint idx = i / 32, h = idx % heads, token = (idx / heads) % tokens;
    uint part = idx / (heads * tokens);
    uint rank = part == 0 ? rq : (part == 1 ? rk : rv);
    uint offset = part == 0 ? 0 : (part == 1 ? rq : rq + rk);
    bool dense = rq==0;
    uint gatebase = dense ? 3*width : rq + rk + rv;
    uint stride = gatebase + gated * heads;
    uint coord = h * dim + lane;
    float a = 0, b = 0;
    if (dense && lane < halfd) {
        a = z[token*stride+part*width+coord];
        b = z[token*stride+part*width+coord+halfd];
    } else if (lane < halfd) {
        auto up = w + (offset + part) * width + coord;
        auto low = z + token * stride + offset;
        a = up[rank*width];
        b = up[rank*width+halfd];
        for (uint j=0; j<rank; ++j) {
            a = fma(up[j*width], low[j], a);
            b = fma(up[j*width+halfd], low[j], b);
        }
    }
    if (part < 2) {
        if (lane < halfd) {
            uint pos = (token % time) * halfd + lane;
            float u = a * cs[pos] + b * sn[pos];
            b = b * cs[pos] - a * sn[pos];
            a = u;
        }
        float n = simd_sum(a*a+b*b);
        float scale = 1.2f * rsqrt(n/float(dim) + 1.1920928955078125e-7f);
        a *= scale;
        b *= scale;
    } else if (gated && lane < halfd) {
        float logit = z[token*stride + gatebase + h];
        float mix = 3.0f / (1.0f + exp(-logit));
        a = fma(mix,ve[token*width+coord],a);
        b = fma(mix,ve[token*width+coord+halfd],b);
    }
    if (lane < halfd) {
        uint dest = (part*tokens+token)*width+coord;
        out[dest] = a;
        out[dest+halfd] = b;
    }
}


// Four tokens per SIMD group, reusing the two loaded output coefficients.
kernel void tiled(device float* out, device const float* z, device const float* w,
                  device const float* cs, device const float* sn, device const float* ve,
                  constant uint &tokens, constant uint &time, constant uint &heads,
                  constant uint &dim, constant uint &rq, constant uint &rk, constant uint &rv,
                  constant uint &gated, uint i [[thread_position_in_grid]],
                  uint lane [[thread_index_in_simdgroup]]) {
    uint halfd = dim / 2, width = dim * heads;
    uint idx = i / 32, h = idx % heads, first = (idx / heads) % (tokens/4) * 4;
    uint part = idx / (heads * (tokens/4));
    uint rank = part == 0 ? rq : (part == 1 ? rk : rv);
    uint offset = part == 0 ? 0 : (part == 1 ? rq : rq + rk);
    uint stride = rq + rk + rv + gated * heads;
    uint coord = h * dim + lane;
    float4 a(0), b(0);
    if (lane < halfd) {
        auto up = w + (offset + part) * width + coord;
        auto low = z + first * stride + offset;
        a = float4(up[rank*width]);
        b = float4(up[rank*width+halfd]);
        for (uint j=0; j<rank; ++j) {
            float4 m = float4(low[j],low[stride+j],low[stride*2+j],low[stride*3+j]);
            a = fma(float4(up[j*width]), m, a);
            b = fma(float4(up[j*width+halfd]), m, b);
        }
    }
    if (part < 2) {
        if (lane < halfd) {
            for (uint k=0;k<4;++k) {
                uint pos = ((first+k) % time) * halfd + lane;
                float u = a[k] * cs[pos] + b[k] * sn[pos];
                b[k] = b[k] * cs[pos] - a[k] * sn[pos];
                a[k] = u;
            }
        }
        float4 n = simd_sum(a*a+b*b);
        float4 scale = 1.2f * rsqrt(n/float(dim) + 1.1920928955078125e-7f);
        a *= scale;
        b *= scale;
    } else if (gated && lane < halfd) {
        for (uint k=0;k<4;++k) {
            uint token = first+k;
            float logit = z[token*stride + rq + rk + rv + h];
            float mix = 3.0f / (1.0f + exp(-logit));
            a[k] = fma(mix,ve[token*width+coord],a[k]);
            b[k] = fma(mix,ve[token*width+coord+halfd],b[k]);
        }
    }
    if (lane < halfd) {
        for (uint k=0;k<4;++k) {
            uint dest = (part*tokens+first+k)*width+coord;
            out[dest] = a[k];
            out[dest+halfd] = b[k];
        }
    }
}

// One SIMD group per token. Optionally return the unnormalized sum as well.
kernel void residual_norm(device float* out, device float* sumout,
                          device const float* x, device const float* y,
                          constant uint &width, constant uint &add,
                          uint i [[thread_position_in_grid]],
                          uint lane [[thread_index_in_simdgroup]]) {
    uint base = (i / 32) * width;
    float sum = 0;
    for (uint c=lane; c<width; c+=32) {
        float u = x[base+c] + (add ? y[base+c] : 0.0f);
        sum = fma(u,u,sum);
        if (add) sumout[base+c] = u;
    }
    float scale = rsqrt(simd_sum(sum)/float(width) + 1.1920928955078125e-7f);
    for (uint c=lane; c<width; c+=32) {
        float u = x[base+c] + (add ? y[base+c] : 0.0f);
        out[base+c] = u*scale;
    }
}

kernel void relu_squared(device float* dst, device const float* x,
                         uint i [[thread_position_in_grid]]) {
    float u = max(x[i], 0.0f);
    dst[i] = u*u;
}

// Gathered rows contain normalized token embeddings and the scalar smear gate.
kernel void smear(device float* dst, device const float* table, constant uint &time,
                  constant uint &width, uint i [[thread_position_in_grid]]) {
    uint token = i / width;
    uint at = i + token;
    float u = table[at];
    if (token%time) u += table[token*(width+1)+width] * table[at-(width+1)];
    dst[i] = u;
}

kernel void mix_norm(device float* out, device float* raw,
                     device const float* x, device const float* y,
                     constant uint &width, constant float &a, constant float &b,
                     uint i [[thread_position_in_grid]],
                     uint lane [[thread_index_in_simdgroup]]) {
    uint base = (i/32) * width;
    float sum = 0.0f;
    for (uint c=lane; c<width; c+=32) {
        float u = x[base+c]*a + y[base+c]*b;
        sum = fma(u,u,sum);
        raw[base+c] = u;
    }
    float scale = rsqrt(simd_sum(sum)/float(width) + 1.1920928955078125e-7f);
    for (uint c=lane; c<width; c+=32) {
        out[base+c] = raw[base+c]*scale;
    }
}

kernel void softcap(device float* out, device const float* x, uint i [[thread_position_in_grid]]) {
    out[i] = 15.0f * tanh(x[i]/15.0f);
}
"""


@lru_cache(maxsize=1)
def _metal():
    if not metal_available():
        raise RuntimeError("requires MPS and torch.mps.compile_shader")
    lib = torch.mps.compile_shader(_MSL)
    if lib.heads.thread_execution_width != 32:
        raise RuntimeError("requires SIMD width 32")
    return lib


def _norm(x,add=None):
    x = x.contiguous()
    out = torch.empty_like(x)
    combine = add is not None
    residual = torch.empty_like(x) if combine else out
    _metal().residual_norm(out,residual,x,add.contiguous() if combine else x,
                           x.size(-1),int(combine),threads=32*(x.numel()//x.size(-1)),
                           group_size=128)
    return (residual,out) if combine else out


class _PackedBlock(nn.Module):
    def __init__(self,block):
        super().__init__()
        attn = block.attn
        self.width,self.heads,self.dim = attn.n_embd,attn.n_head,attn.head_dim
        parts = (attn.c_q,attn.c_k,attn.c_v)
        if isinstance(attn.c_q,IOProjection):
            self.ranks = tuple(p.down.shape[0] for p in parts)
            downs = [p.down.detach() for p in parts]
            # Keep each intercept after the corresponding transposed factor.
            ups = [torch.cat((p.up.detach().T,p.bias.detach()[None])) for p in parts]
            self.register_buffer("up",torch.cat(ups))
        else:
            self.ranks = (0,0,0)
            downs = [p.weight.detach() for p in parts]
            self.register_buffer("up",None)
        self.gated = attn.ve_gate is not None
        if self.gated:
            weight = attn.ve_gate.weight.detach()
            downs.append(F.pad(weight,(0,self.width-weight.shape[1])))
        self.register_buffer("down",torch.cat(downs))
        self.output = attn.c_proj
        self.expand = block.mlp.c_fc
        self.reduce = block.mlp.c_proj

    def qkv(self,x,ve,cos_sin):
        b,t,w = x.shape
        if (ve is not None)!=self.gated:
            raise ValueError("incorrect value embedding for layer")
        if self.gated and (ve.shape!=x.shape or ve.device!=x.device or ve.dtype!=x.dtype):
            raise ValueError("incompatible value embedding")
        if any(z.shape!=(1,t,1,self.dim//2) or z.dtype!=x.dtype or z.device!=x.device for z in cos_sin):
            raise ValueError("incompatible rotary buffers")
        if torch.is_autocast_enabled("mps"):
            raise RuntimeError("Metal kernels require float32 without autocast")
        z = F.linear(x,self.down)
        y = x.new_empty(3,b,t,self.heads,self.dim)
        tile = 4 if b*t%4==0 and self.up is not None else 1
        fn = _metal().tiled if tile==4 else _metal().heads
        fn(y,z.contiguous(),self.up if self.up is not None else self.down,cos_sin[0].contiguous(),cos_sin[1].contiguous(),
                       ve.contiguous() if self.gated else x,b*t,t,self.heads,self.dim,
                       *self.ranks,int(self.gated),threads=32*3*b*t*self.heads//tile,group_size=128)
        return y.unbind(0)

    def forward(self,x,ve,cos_sin,window_size,kv_cache):
        if kv_cache is not None:
            raise ValueError("Metal blocks support full-sequence inference only")
        if self.training or torch.is_grad_enabled() and x.requires_grad:
            raise RuntimeError("packed blocks require evaluation without gradients")
        if x.device.type!="mps" or x.dtype!=torch.float32 or self.down.dtype!=x.dtype:
            raise TypeError("expected float32 on MPS")
        b,t,w = x.shape
        if not b or not t or w!=self.width or self.down.device!=x.device:
            raise ValueError("invalid token shape or device")
        if b*t*max(4*w,96*self.heads,self.down.size(0)) >= 2**32:
            raise ValueError("shape exceeds Metal offset limit")
        if window_size[1]!=0 or 0<=window_size[0]<t:
            raise ValueError("only full causal context is supported")
        return self.project(x,_norm(x),ve,cos_sin)

    def project(self,x,z,ve,cos_sin):
        b,t,w = x.shape
        q,k,v = self.qkv(z,ve,cos_sin)
        y = F.scaled_dot_product_attention(q.transpose(1,2),k.transpose(1,2),
                                           v.transpose(1,2),is_causal=True)
        a = self.output(y.transpose(1,2).contiguous().view(b,t,w))
        residual,z = _norm(x,a)
        high = self.expand(z).contiguous()
        active = torch.empty_like(high)
        _metal().relu_squared(active,high,threads=high.numel(),group_size=128)
        return residual+self.reduce(active)



def _mix(x,y,a,b):
    out,raw = torch.empty_like(x),torch.empty_like(x)
    _metal().mix_norm(out,raw,x,y,x.size(-1),a,b,threads=32*(x.numel()//x.size(-1)),group_size=128)
    return raw,out


class _Prefill(nn.Module):
    """Full-window inference, including pretabulated token gates and mixed RMS norms."""
    def __init__(self,model):
        super().__init__()
        self.config = model.config
        w = model.transformer.wte.weight.detach()
        e = F.rms_norm(w,(w.size(-1),))
        gate = model.smear_lambda*model.smear_gate(e[:,:24]).sigmoid()
        self.register_buffer("input_table",torch.cat([e,gate],dim=1).contiguous())
        self.register_buffer("cos",model.cos,persistent=False)
        self.register_buffer("sin",model.sin,persistent=False)
        self.layers = model.transformer.h
        self.mixing = tuple(zip(model.resid_lambdas.tolist(),model.x0_lambdas.tolist()))
        self.backout = -float(model.backout_lambda)
        self.value_embeds = model.value_embeds
        self.register_buffer("output",model.lm_head.weight[:self.config.vocab_size].contiguous())

    def get_device(self):
        return self.input_table.device

    def forward(self,idx):
        if (self.training or self.get_device().type!="mps" or self.input_table.dtype!=torch.float32 or
                torch.is_autocast_enabled("mps")):
            raise RuntimeError("keep packed model in eval mode on float32 MPS")
        if idx.device!=self.get_device() or idx.ndim!=2 or idx.dtype!=torch.long:
            raise ValueError("expected int64 token IDs of shape [batch, time] on MPS")
        b,t = idx.shape
        n = self.config.n_embd
        if not b or not 2<=t<=self.config.sequence_len:
            raise ValueError("expected nonempty full windows within the training context")
        if b*t*max(4*n,96*self.config.n_head,self.config.vocab_size)>=2**32:
            raise ValueError("shape exceeds Metal offset limit")
        rows = F.embedding(idx,self.input_table).contiguous()
        x0 = rows.new_empty(b,t,n)
        _metal().smear(x0,rows,t,n,threads=b*t*n,group_size=128)
        x = x0
        cs = self.cos[:,:t],self.sin[:,:t]
        for i,(layer,coeff) in enumerate(zip(self.layers,self.mixing)):
            raw,z = _mix(x,x0,*coeff)
            ve = self.value_embeds[str(i)](idx) if layer.gated else None
            x = layer.project(raw,z,ve,cs)
            if i==len(self.layers)//2:
                middle = x
        _,x = _mix(x,middle,1.,self.backout)
        logits = F.linear(x,self.output).contiguous()
        out = torch.empty_like(logits)
        _metal().softcap(out,logits,threads=out.numel(),group_size=128)
        return out


def _layout(model):
    if (not len(model.transformer.h) or model.config.n_embd<24 or
            model.smear_gate.in_features!=24 or model.lm_head.bias is not None or
            len(model.window_sizes)!=len(model.transformer.h)):
        return False
    for block in model.transformer.h:
        a = block.attn
        if a.n_head!=a.n_kv_head or a.head_dim%2 or a.head_dim>64 or a.head_dim*a.n_head!=a.n_embd:
            return False
        if (a.n_head<1 or a.head_dim<2 or a.n_embd!=model.config.n_embd or
                a.n_head!=model.config.n_head):
            return False
        parts = a.c_q,a.c_k,a.c_v
        if all(isinstance(p,IOProjection) for p in parts):
            if any(p.down is None or p.parts!=1 or p.down.size(0)==0 or
                   p.down.size(1)!=a.n_embd or p.up.shape!=(a.n_embd,len(p.down)) or
                   p.bias.shape!=(a.n_embd,) for p in parts):
                return False
        elif not all(isinstance(p,nn.Linear) and p.bias is None and
                     p.weight.shape==(a.n_embd,a.n_embd) for p in parts):
            return False
        if a.ve_gate is not None and (a.ve_gate.out_features!=a.n_head or a.ve_gate.bias is not None or
                                      a.ve_gate.in_features!=a.ve_gate_channels or
                                      a.ve_gate_channels>a.n_embd):
            return False
    return (all(w in ((-1,0),(model.config.sequence_len,0)) for w in model.window_sizes) and
            all(p.dtype==torch.float32 for p in model.parameters()) and model.cos.dtype==torch.float32)


def _supported(model):
    try:
        return _layout(model)
    except (AttributeError,TypeError):
        return False


@torch.no_grad()
def prepare_nanochat(model,*,backend="auto"):
    """Return an independent, frozen inference copy of a pinned nanochat GPT.

    "metal" replaces blocks but retains upstream GPT.forward. "prefill" also
    specializes embeddings and residual mixing, takes token IDs and returns
    all logits. Both require float32 and uncached, full causal attention.
    "cpu" and "mps" keep conventional PyTorch. "auto" uses "metal" when
    eligible, otherwise "cpu". Inspect .execution after preparation.
    """
    if backend not in ("auto","metal","prefill","cpu","mps"):
        raise ValueError("invalid nanochat backend")
    if backend=="auto":
        backend = "cpu"
        if metal_available() and _supported(model):
            try:
                _metal()
                backend = "metal"
            except RuntimeError:
                # The current Metal compiler may lack an intrinsic.
                pass
    if backend in ("metal","prefill") and not _supported(model):
        raise ValueError("requires float32 QKV projections and full equal-head attention")
    out = deepcopy(model).eval().requires_grad_(False)
    if backend in ("metal","prefill"):
        _metal()
        out.transformer.h = nn.ModuleList(_PackedBlock(b) for b in out.transformer.h)
        if backend=="prefill":
            out = _Prefill(out.cpu())
    out.execution = backend
    return out.to("cpu" if backend=="cpu" else "mps").eval()
