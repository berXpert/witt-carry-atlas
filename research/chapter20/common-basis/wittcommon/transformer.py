"""A small PyTorch sequence-to-sequence Transformer with joint attention fitting.

The twelve canonical weights use the same feature order. Head number is the
fastest digit inside Q, K and V. The dense implementation packs this digit
first once so it can use ordinary contiguous heads and a fused QKV projection.
"""
import copy
import math

import torch
from torch import nn
from torch.nn import functional as F

from . import local


class Attention(nn.Module):
    """Self or cross attention. Four maps in physical or shared coordinates."""

    def __init__(self, width, heads, groups):
        super().__init__()
        if width % (groups*heads):
            raise ValueError("the block width must be divisible by heads")
        self.d, self.h, self.g, self.b = width, heads, groups, width//groups
        shape = (groups,) if groups > 1 else ()
        self.qkv = nn.Parameter(torch.empty(*shape, 3*self.b, self.b))
        self.out = nn.Parameter(torch.empty(*shape, self.b, self.b))
        for p in self.parameters():
            nn.init.uniform_(p,-1/math.sqrt(self.b),1/math.sqrt(self.b))

    def _heads(self,x):
        n,t = x.shape[:2]
        if self.g == 1:
            return x.reshape(n,t,self.h,-1).transpose(1,2)
        # Head h takes its channels from every block. Q mixes blocks only.
        return x.reshape(n,t,-1,self.h).transpose(-1,-2).contiguous().transpose(1,2)

    def _unheads(self,x):
        x = x.transpose(1,2)
        if self.g > 1:
            x = x.transpose(-1,-2)
        return x.reshape(*x.shape[:2],self.d)

    def _project(self,x,weight,rotation):
        if self.g == 1:
            return F.linear(x,weight).chunk(weight.shape[0]//self.b,dim=-1)
        z = rotation.T @ x.reshape(-1,self.g,self.b)
        z = torch.bmm(z.transpose(0,1),weight.transpose(1,2))
        return z.transpose(0,1).reshape(*x.shape[:2],self.g,-1).split(self.b,dim=-1)

    def forward(self,x,rotation=None,memory=None,causal=False):
        if memory is None:
            q,k,v = self._project(x,self.qkv,rotation)
        else:
            qw,kvw = self.qkv.split([self.b,2*self.b],dim=-2)
            q, = self._project(x,qw,rotation)
            k,v = self._project(memory,kvw,rotation)
        return self._mix(q,self._heads(k),self._heads(v),rotation,causal)

    def step(self,x,rotation,cache,memory=None):
        """Append one self-attention position or reuse source projections."""
        if memory is None:
            q,k,v = self._project(x,self.qkv,rotation)
            k,v = self._heads(k),self._heads(v)
            if cache is not None:
                k = torch.cat((cache[0],k),dim=2)
                v = torch.cat((cache[1],v),dim=2)
        else:
            qw,kvw = self.qkv.split([self.b,2*self.b],dim=-2)
            q, = self._project(x,qw,rotation)
            if cache is None:
                k,v = self._project(memory,kvw,rotation)
                k,v = self._heads(k),self._heads(v)
            else:
                k,v = cache
        # There are no future tokens. A one-row causal mask would hide history.
        return self._mix(q,k,v,rotation,False),(k,v)

    def _mix(self,q,k,v,rotation,causal):
        y = F.scaled_dot_product_attention(self._heads(q),k,v,is_causal=causal)
        y = self._unheads(y)
        if self.g == 1:
            return F.linear(y,self.out)
        z = y.reshape(-1,self.g,self.b).transpose(0,1)
        z = torch.bmm(z,self.out.transpose(1,2))
        return (rotation @ z.transpose(0,1)).reshape_as(y)

    def _order(self):
        return torch.arange(self.d,device=self.out.device).view(-1,self.h).T.flatten()

    def physical(self,rotation):
        """Export the four dense matrices in canonical feature order."""
        if self.g == 1:
            undo = self._order().argsort()
            return [w[undo] for w in self.qkv.chunk(3)] + [self.out[:,undo]]
        factors = list(self.qkv.chunk(3,dim=1)) + [self.out]
        u = torch.kron(rotation.contiguous(),torch.eye(
            self.b,dtype=rotation.dtype,device=rotation.device))
        return [u @ torch.block_diag(*w.unbind()) @ u.T for w in factors]

    def load_physical(self,weights):
        order = self._order()
        self.qkv.copy_(torch.cat([w[order] for w in weights[:3]]))
        self.out.copy_(weights[3][:,order])

    def load_blocks(self,blocks):
        self.qkv.copy_(torch.cat(list(blocks[:3]),dim=1))
        self.out.copy_(blocks[3])


class Transformer(nn.Module):
    """One encoder and one decoder layer. BOS is token 0, no padding."""

    def __init__(self, width=64, heads=4, groups=1, vocab=17, length=8):
        super().__init__()
        if min(width,heads,groups,length,vocab) < 1 or width % (heads*groups):
            raise ValueError("invalid dimensions or incompatible heads and groups")
        self.d, self.h, self.g = width,heads,groups
        self.vocab, self.length = vocab,length
        self.tokens = nn.Embedding(vocab,width)
        self.source_pos = nn.Parameter(torch.randn(length,width))
        self.target_pos = nn.Parameter(torch.randn(length,width))
        self.readout = nn.Linear(width,vocab)
        self.norms = nn.ModuleList(nn.LayerNorm(width) for _ in range(7))
        self.ff = nn.ModuleList(nn.Sequential(nn.Linear(width,2*width),
                                 nn.GELU(),nn.Linear(2*width,width)) for _ in range(2))
        self.attention = nn.ModuleList(Attention(width,heads,groups) for _ in range(3))
        if groups > 1:
            self.raw = nn.Parameter(torch.linalg.qr(torch.randn(groups,groups)).Q)
        else:
            self.register_parameter("raw",None)
        self.register_buffer("fixed",None)

    def rotation(self):
        if self.raw is None:
            return self.fixed
        return torch.linalg.qr(self.raw).Q

    def encode(self,source,q):
        x = self.tokens(source) + self.source_pos[:source.size(1)]
        x = x + self.attention[0](self.norms[0](x),q)
        x = x + self.ff[0](self.norms[1](x))
        return self.norms[2](x)

    def decode(self,prefix,memory,q):
        x = self.tokens(prefix) + self.target_pos[:prefix.size(1)]
        x = x + self.attention[1](self.norms[3](x),q,causal=True)
        x = x + self.attention[2](self.norms[4](x),q,memory=memory)
        x = x + self.ff[1](self.norms[5](x))
        return self.readout(self.norms[6](x))

    def forward(self,source,prefix):
        q = self.rotation()
        return self.decode(prefix,self.encode(source,q),q)

    @torch.no_grad()
    def generate(self,source):
        q = self.rotation()
        state = self.encode(source,q)
        ids = source.new_zeros((len(source),1))
        for _ in range(source.shape[1]):
            scores = self.decode(ids,state,q)
            ids = torch.cat((ids,scores[:,-1].argmax(-1,keepdim=True)),dim=1)
        return ids[:,1:]

    @torch.no_grad()
    def generate_cached(self,source):
        """Greedy generation with fresh decoder and cross-attention caches."""
        q = self.rotation()
        memory = self.encode(source,q)
        token = source.new_zeros((len(source),1))
        past = cross = None
        output = []
        for i in range(source.shape[1]):
            x = self.tokens(token) + self.target_pos[i]
            y,past = self.attention[1].step(self.norms[3](x),q,past)
            x = x+y
            y,cross = self.attention[2].step(self.norms[4](x),q,cross,memory)
            x = x+y
            x = x+self.ff[1](self.norms[5](x))
            token = self.readout(self.norms[6](x)).argmax(-1)
            output.append(token)
        return torch.cat(output,dim=1)

    @torch.no_grad()
    def weights(self):
        q = self.rotation()
        return [w for layer in self.attention for w in layer.physical(q)]

    def _shell(self,groups):
        with torch.random.fork_rng(devices=[]):
            model = Transformer(self.d,self.h,groups,self.vocab,self.length)
        model.to(self.source_pos)
        for name in ("tokens","source_pos","target_pos","readout","norms","ff"):
            setattr(model,name,copy.deepcopy(getattr(self,name)))
        return model.train(self.training)

    @torch.no_grad()
    def dense(self):
        """Export to conventional full projections. No stored basis survives."""
        model = self._shell(1)
        q = self.rotation()
        for target,src in zip(model.attention,self.attention):
            target.load_physical(src.physical(q))
        return model

    @torch.no_grad()
    def compress(self, *, tol=1e-5):
        """Fit all 12 dense operators with no group count or rotation supplied."""
        if self.g != 1:
            raise ValueError("compress expects dense weights")
        plan = local.discover([w.cpu().double().numpy() for w in self.weights()],
                              tol=tol,block_multiple=self.h)
        if plan is None:
            return None
        model = self._shell(len(plan.q))
        model.raw = None
        model.fixed = torch.tensor(plan.q).to(self.source_pos)
        blocks = torch.tensor(plan.blocks).to(self.source_pos)
        for layer,chunk in zip(model.attention,blocks.split(4)):
            layer.load_blocks(chunk)
        model.residuals = plan.residuals
        return model

    def save_compact(self,path):
        """Store only the inference model with a fixed recovered basis."""
        if self.fixed is None:
            raise ValueError("a fitted inference model is required")
        torch.save({"config": (self.d,self.h,self.g,self.vocab,self.length),
                    "weights": self.state_dict()},path)

    @classmethod
    def load_compact(cls,path):
        """Restore a saved inference model on CPU."""
        data = torch.load(path,map_location="cpu",weights_only=True)
        state = data["weights"]
        with torch.random.fork_rng(devices=[]):
            model = cls(*data["config"]).to(state["source_pos"])
        model.raw = None
        model.fixed = torch.empty_like(state["fixed"])
        model.load_state_dict(state)
        return model.eval()
