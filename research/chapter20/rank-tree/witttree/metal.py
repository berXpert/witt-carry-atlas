"""Apple GPU inference for block maps and sibling corrections in float32.

Packing snapshots trained coefficients once. One Metal dispatch computes all
down projections. A second dispatch fuses every up projection, the leaf map
and bias. With no active corrections only the second dispatch is needed.
The scratch shape is (tokens, sum(children * rank)), never a dense matrix.
"""
from functools import lru_cache
from operator import index

import torch
from torch import nn


def available():
    return torch.backends.mps.is_available() and hasattr(torch.mps,"compile_shader")


def _dot(width,weights,inputs,tile):
    # Specialize offsets and bounds at packing time. One SIMD group computes
    # one output row for a tile of tokens, broadcasting each loaded weight.
    statements = [f"for(uint j=lane; j<{width}u; j+=32u) {{",
                  f"  float w = {weights}[j];"]
    for t in range(tile):
        statements.append(f"  acc[{t}] = fma(w, {inputs(t)}[j], acc[{t}]);")
    return "\n".join(statements + ["}"])


def _finish(tile,bias="0.0f"):
    return "\n".join(
        f"float r{t} = simd_sum(acc[{t}]);\n"
        f"if (lane==0) out[(token+{t}u)*columns+row] = r{t} + {bias};"
        for t in range(tile))


def _tile8(i,o,groups,corrections,bias):
    """8 tokens x 8 outputs per Apple SIMD group on aligned dimensions."""
    bin_,bout = i//groups,o//groups
    scratch = sum(h*r for h,r in corrections)
    stride = bin_ + sum(r for _,r in corrections) + int(bias)
    pieces = ["""
#include <metal_stdlib>
#include <metal_simdgroup_matrix>
using namespace metal;
using Frag = simdgroup_matrix<float,8,8>;
template<uint N, uint X, uint W>
inline void accumulate(device const float *x, device const float *w, thread Frag &acc) {
    for (uint j=0; j<N; j+=8) {
        Frag a,b;
        simdgroup_load(a,x+j,ulong(X));
        simdgroup_load(b,w+j,ulong(W),ulong2(0),true);
        simdgroup_multiply_accumulate(acc,a,b,acc);
    }
}
"""]
    header = """
    uint token=(idx/32u/(columns/8u))*8u, row=(idx/32u%(columns/8u))*8u;
    Frag acc;
    acc.thread_elements()[0]=0;
    acc.thread_elements()[1]=0;
"""
    store = "simdgroup_store(acc,out+token*columns+row,ulong(columns));"
    if scratch:
        pieces.append(f"""
kernel void descend(device float *out, device const float *x, device const float *down,
                    uint idx [[thread_position_in_grid]]) {{
    constexpr uint columns={scratch}u;
{header}
""")
        offset = param = 0
        for h,r in corrections:
            width = i//h
            pieces.append(f"""
    if (row < {offset+h*r}u) {{
        uint m=row-{offset}u;
        accumulate<{width},{i},{width}>(x+token*{i}u+(m/{r}u)*{width}u,
                                      down+{param}u+m*{width}u,acc);
        {store}
        return;
    }}
""")
            offset += h*r
            param += i*r
        pieces.append("}")
    scratch_arg = "device const float *low," if scratch else ""
    pieces.append(f"""
kernel void project(device float *out, device const float *x, device const float *weights,
                    {scratch_arg} constant uint &start, constant uint &columns,
                    uint idx [[thread_position_in_grid]], uint lane [[thread_index_in_simdgroup]],
                    uint warp [[simdgroup_index_in_threadgroup]]) {{
{header}
    uint channel = row%{o}u;
    auto a = weights+(start+row)*{stride}u;
    accumulate<{bin_},{i},{stride}>(x+token*{i}u+(channel/{bout}u)*{bin_}u,a,acc);
""")
    offset,param = 0,bin_
    for h,r in corrections:
        pieces.append(f"""
    accumulate<{r},{scratch},{stride}>(
        low+token*{scratch}u+{offset}u+((channel/{o//h}u)^{int(h>1)}u)*{r}u,
        a+{param}u,acc);
""")
        param += r
        offset += h*r
    if bias:
        pieces.append(f"""
    threadgroup float staging[4*64];
    simdgroup_store(acc,staging+warp*64u,8ul);
    simdgroup_barrier(mem_flags::mem_threadgroup);
    for (uint j=lane; j<64; j+=32)
        out[(token+j/8u)*columns+row+j%8u]=
            staging[warp*64u+j]+a[(j%8u)*{stride}u+{param}u];
""")
    else:
        pieces.append(store)
    pieces.append("}")
    return "\n".join(pieces)


def _source(i,o,groups,corrections,bias,tile):
    """Emit shape-specialized kernels with no runtime loop over tree levels."""
    if tile == 8:
        return _tile8(i,o,groups,corrections,bias)
    b_in,b_out = i//groups,o//groups
    scratch = sum(h*r for h,r in corrections)
    stride = b_in + sum(r for _,r in corrections) + int(bias)
    source = ["#include <metal_stdlib>","using namespace metal;"]
    if scratch:
        source.append(f"""
kernel void descend(device float *out, device const float *x, device const float *down,
                    uint idx [[thread_position_in_grid]], uint lane [[thread_index_in_simdgroup]]) {{
    constexpr uint columns={scratch}u;
    uint token = (idx/32u/columns)*{tile}u, row=(idx/32u)%columns;
    float acc[{tile}] = {{}};
""")
        offset = param = 0
        for h,r in corrections:
            width = i//h
            source.append(f"""
    if (row < {offset+h*r}u) {{
        uint localRow = row-{offset}u;
        auto a = down+{param}u+localRow*{width}u;
        auto b = x+token*{i}u+(localRow/{r}u)*{width}u;
""")
            source.append(_dot(width,"a",lambda t:f"(b+{t*i}u)",tile))
            source.append(_finish(tile))
            source.append("return; }")
            offset += h*r
            param += i*r
        source.append("}")
    scratch_arg = "device const float *low," if scratch else ""
    source.append(f"""
kernel void project(device float *out, device const float *x, device const float *weights,
                    {scratch_arg} constant uint &start, constant uint &columns,
                    uint idx [[thread_position_in_grid]], uint lane [[thread_index_in_simdgroup]]) {{
    uint token=(idx/32u/columns)*{tile}u, row=(idx/32u)%columns;
    uint channel=row%{o}u;
    auto a = weights+(start+row)*{stride}u;
    auto b = x+token*{i}u+(channel/{b_out}u)*{b_in}u;
    float acc[{tile}] = {{}};
""")
    source.append(_dot(b_in,"a",lambda t:f"(b+{t*i}u)",tile))
    offset,param = 0,b_in
    for h,r in corrections:
        source.append(f"""
    {{
        uint from = (channel/{o//h}u) ^ {int(h>1)}u;
        auto z = low+token*{scratch}u+{offset}u+from*{r}u;
""")
        source.append(_dot(r,f"(a+{param}u)",lambda t:f"(z+{t*scratch}u)",tile))
        source.append("}")
        offset += h*r
        param += r
    source.append(_finish(tile,f"a[{param}u]" if bias else "0.0f"))
    source.append("}")
    return "\n".join(source)


@lru_cache(maxsize=64)
def _kernels(i,o,groups,corrections,bias,tile):
    lib = torch.mps.compile_shader(_source(i,o,groups,corrections,bias,tile))
    project = lib.project
    descend = lib.descend if corrections else None
    if project.thread_execution_width != 32:
        raise RuntimeError("Metal projection requires SIMD width 32")
    return lib,descend,project


class PackedProjection(nn.Module):
    """Frozen MPS weight snapshot. Repack if its source projection changes."""
    @torch.no_grad()
    def __init__(self,proj,*,pad_ranks=False):
        super().__init__()
        if not available():
            raise RuntimeError("Metal packing requires torch.mps.compile_shader on an Apple GPU")
        from .projection import TreeProjection
        if not isinstance(proj,TreeProjection):
            raise TypeError("pack expects a TreeProjection")
        if any(p.dtype != torch.float32 for p in proj.parameters()):
            raise TypeError("Metal packing requires float32 weights")
        self.i,self.o,self.parts,self.g = proj.i,proj.o,proj.parts,proj.g
        self.corrections = tuple(sorted(proj.ranks.items()))
        aligned = (self.i//self.g)%8==0 and (self.o//self.g)%8==0
        # Optionally trade space for aligned SIMD matrix operations. Logical
        # ranks (and the represented weight) remain unchanged.
        physical = tuple((h,((r+7)//8)*8 if pad_ranks and aligned else r)
                         for h,r in self.corrections)
        self.scratch = sum(h*r for h,r in physical)
        self.aligned = aligned and all(r%8==0 for _,r in physical)
        self.has_bias = proj.bias is not None
        self._signature = (self.i,self.o,self.g,physical,self.has_bias)
        # Flatten all first factors and interleave the remaining coefficients
        # by output row. Clone on the host once, never retain a dense model.
        rows = self.parts*self.o
        down = []
        left = [proj.blocks.cpu().transpose(0,1).reshape(rows,-1)]
        for h,r in physical:
            edge = proj.edges[str(h)]
            v,u = edge.down.cpu(),edge.up.cpu()
            pad = r-v.shape[1]
            if pad:
                v = nn.functional.pad(v,(0,0,0,pad))
                u = nn.functional.pad(u,(0,pad))
            down.append(v.flatten())
            left.append(u.transpose(0,1).reshape(rows,-1))
        if self.has_bias:
            left.append(proj.bias.cpu().reshape(rows,1))
        self.register_buffer("weights",torch.cat(left,1).to("mps"))
        self.register_buffer("down",torch.cat(down).to("mps") if down else None)
        self.eval()

    @property
    def ranks(self):
        return dict(self.corrections)

    def forward(self,x,start=0,end=None):
        start,end = index(start),self.parts if end is None else index(end)
        if (not x.ndim or x.shape[-1]!=self.i or not 0<=start<end<=self.parts):
            raise ValueError("wrong projection input width or part range")
        if x.device.type!="mps" or x.dtype != torch.float32:
            raise TypeError("packed projection expects float32 MPS inputs")
        if torch.is_grad_enabled() and x.requires_grad:
            raise RuntimeError("frozen Metal inference does not implement backward")
        if (self.training or self.weights.device.type!="mps" or
                self.weights.dtype!=torch.float32):
            raise RuntimeError("keep packed weights in eval mode and float32 on MPS")
        columns = (end-start)*self.o
        shape = (*x.shape[:-1],columns)
        if not x.numel():
            return x.new_empty(shape)
        tokens = x.numel()//self.i
        # All MSL offsets are uint. Fail before dispatch on unrepresentable sizes.
        if max(tokens*max(self.i,columns,self.scratch)*32,self.weights.numel(),
               self.down.numel() if self.down is not None else 0) >= 2**32:
            raise ValueError("projection exceeds Metal indexing limit")
        tile = 8 if self.aligned and tokens%8==0 else 4 if tokens%4==0 else 1
        _,descend,project = _kernels(*self._signature,tile)
        rows = (4 if tile==8 else 32)*(tokens//tile)
        x = x.contiguous()
        y = x.new_empty(shape)
        if self.scratch:
            z = x.new_empty((tokens,self.scratch))
            descend(z,x,self.down,threads=rows*self.scratch,group_size=128)
            project(y,x,self.weights,z,start*self.o,columns,threads=rows*columns,group_size=128)
        else:
            project(y,x,self.weights,start*self.o,columns,threads=rows*columns,group_size=128)
        return y


def pack(proj,*,pad_ranks=False):
    """Pack a float32 TreeProjection for frozen MPS inference.

    For leaf dimensions divisible by eight, pad_ranks=True rounds each
    physical rank up to a multiple of eight with zero coefficients, enabling
    tiled inference for batches of eight or more divisible by eight.
    """
    return PackedProjection(proj,pad_ranks=pad_ranks)
