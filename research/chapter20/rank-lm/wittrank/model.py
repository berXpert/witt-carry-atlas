"""Block projections with joint low-rank corrections for conditional language models."""
import math
from dataclasses import dataclass,asdict,replace
from typing import Union

import torch
from torch import nn
from torch.nn import functional as F


class Projection(nn.Module):
    """A stack of equal-size block maps plus one correction of rank <= r.

    Each of the 'parts' outputs has size out_features. Stacking the three
    attention projections shares the correction's input factor across QKV.
    """
    def __init__(self,in_features,out_features,groups=1,rank=0,*,parts=1,bias=False):
        super().__init__()
        if (min(in_features,out_features,groups,parts)<1 or in_features%groups
                or out_features%groups or not 0 <= rank <= min(in_features,parts*out_features)):
            raise ValueError("invalid grouping, dimensions or correction rank")
        self.i,self.o,self.g,self.r,self.parts = in_features,out_features,groups,rank,parts
        self.bi,self.bo = in_features//groups,out_features//groups
        self.blocks = nn.Parameter(torch.empty(groups,parts,self.bo,self.bi))
        nn.init.uniform_(self.blocks,-self.bi**-.5,self.bi**-.5)
        if rank:
            self.down = nn.Parameter(torch.empty(rank,in_features))
            self.up = nn.Parameter(torch.zeros(parts*out_features,rank))
            # Keep base weights paired across ranks without recycling the
            # same uniforms for this factor and the next projection.
            with torch.random.fork_rng(devices=[]):
                seed = int(torch.randint(0,2**62,()).item())
            gen = torch.Generator(device=self.down.device).manual_seed(seed)
            nn.init.kaiming_uniform_(self.down,a=math.sqrt(5),generator=gen)
        self.bias = nn.Parameter(torch.zeros(parts*out_features)) if bias else None

    def forward(self,x,start=0,end=None):
        end = self.parts if end is None else end
        if x.shape[-1]!=self.i or not 0 <= start < end <= self.parts:
            raise ValueError("wrong input dimension or part range")
        p = end-start
        rows = slice(start*self.o,end*self.o)
        w = self.blocks[:,start:end].flatten(1,2)
        if self.g == 1:
            y = F.linear(x,w[0],None if self.bias is None else self.bias[rows])
        else:
            z = x.reshape(-1,self.g,self.bi).transpose(0,1)
            z = torch.bmm(z,w.transpose(1,2))
            y = z.view(self.g,-1,p,self.bo).permute(1,2,0,3).reshape(*x.shape[:-1],p*self.o)
            if self.bias is not None:
                y = y+self.bias[rows]
        if self.r:
            y = y+F.linear(F.linear(x,self.down),self.up[rows])
        return y

    def matrix(self):
        """Materialize the weight only, for export and accuracy checks."""
        base = torch.cat([torch.block_diag(*b.unbind()) for b in self.blocks.unbind(1)])
        return base+self.up @ self.down if self.r else base


@dataclass(frozen=True)
class Config:
    vocab: int = 65
    context: int = 32
    width: int = 96
    heads: int = 4
    groups: tuple = (1,1,1,1,1)
    rank: Union[int,tuple] = 0
    rotation: int = 4

    @property
    def ranks(self):
        return self.rank if isinstance(self.rank,tuple) else (self.rank,)*5

    def __post_init__(self):
        if (min(self.width,self.vocab,self.context,self.heads,self.rotation)<1 or
                self.width%self.heads or len(self.groups)!=5 or
                any(g < 1 or self.width%g for g in self.groups) or
                (max(self.groups)>1 and self.width%self.rotation) or
                len(self.ranks)!=5 or any(not isinstance(r,int) or not 0 <= r <= self.width
                                          for r in self.ranks)):
            raise ValueError("invalid model dimensions, groups or rank")


def rotate(x,q):
    if q is None:
        return x
    return (q @ x.reshape(-1,len(q),x.size(-1)//len(q))).reshape_as(x)


class Attention(nn.Module):
    def __init__(self,c,g):
        super().__init__()
        self.h,self.d,self.g = c.heads,c.width,g
        rank = c.rank if g>1 else 0
        self.qkv = Projection(c.width,c.width,g,rank,parts=3)
        self.out = Projection(c.width,c.width,g,rank)

    def heads(self,x):
        return x.view(*x.shape[:2],self.h,self.d//self.h).transpose(1,2)

    def forward(self,x,q,memory=None,causal=False,cache=None):
        q = q if self.g>1 else None
        if q is not None:
            x = rotate(x,q.T)
        if memory is None:
            query,k,v = self.qkv(x).chunk(3,-1)
            k,v = self.heads(k),self.heads(v)
            if cache is not None and "kv" in cache:
                old = cache["kv"]
                k,v = torch.cat((old[0],k),2),torch.cat((old[1],v),2)
        else:
            query = self.qkv(x,0,1)
            if cache is not None and "kv" in cache:
                k,v = cache["kv"]
            else:
                if q is not None:
                    memory = rotate(memory,q.T)
                k,v = self.qkv(memory,1,3).chunk(2,-1)
                k,v = self.heads(k),self.heads(v)
        if cache is not None:
            cache["kv"] = (k,v)
        y = F.scaled_dot_product_attention(self.heads(query),k,v,is_causal=causal)
        return rotate(self.out(y.transpose(1,2).reshape_as(x)),q)


class FeedForward(nn.Module):
    def __init__(self,c,g):
        super().__init__()
        self.g = g
        r = c.rank if g>1 else 0
        self.expand = Projection(c.width,2*c.width,g,r,bias=True)
        self.reduce = Projection(2*c.width,c.width,g,r,bias=True)

    def forward(self,x,q):
        q = q if self.g>1 else None
        z = rotate(x,q.T) if q is not None else x
        return rotate(self.reduce(F.gelu(self.expand(z))),q)


class LanguageModel(nn.Module):
    """One encoder and one decoder layer. The encoder sees past text only."""
    def __init__(self,config=Config()):
        super().__init__()
        self.config = c = config
        d = c.width
        self.tokens = nn.Embedding(c.vocab,d)
        self.source_pos = nn.Parameter(.1*torch.randn(c.context,d))
        self.target_pos = nn.Parameter(.1*torch.randn(c.context,d))
        self.norms = nn.ModuleList(nn.LayerNorm(d) for _ in range(7))
        self.readout = nn.Linear(d,c.vocab)
        self.layers = nn.ModuleList(t(replace(c,rank=r),g) for t,g,r in zip(
            (Attention,FeedForward,Attention,Attention,FeedForward),c.groups,c.ranks))
        if max(c.groups)>1 and c.rotation>1:
            self.raw = nn.Parameter(torch.linalg.qr(torch.randn(c.rotation,c.rotation)).Q)
        else:
            self.register_parameter("raw",None)
        self.register_buffer("fixed",None,persistent=False)

    def rotation(self):
        if self.raw is None:
            return None
        if not self.training and not torch.is_grad_enabled() and self.fixed is not None:
            return self.fixed
        return torch.linalg.qr(self.raw).Q

    @torch.no_grad()
    def prepare(self):
        """Freeze QR for evaluation. Call again after modifying weights."""
        self.eval()
        if self.raw is not None:
            self.fixed = torch.linalg.qr(self.raw).Q
        return self

    def train(self,mode=True):
        self.fixed = None
        return super().train(mode)

    def encode(self,src,q):
        x = self.tokens(src)+self.source_pos[:src.size(1)]
        x = x+self.layers[0](self.norms[0](x),q)
        x = x+self.layers[1](self.norms[1](x),q)
        return self.norms[2](x)

    def decode(self,ids,mem,q,cache=None,pos=0):
        if cache is not None and ids.size(1)!=1:
            raise ValueError("incremental decoding expects one character")
        x = self.tokens(ids)+self.target_pos[pos:pos+ids.size(1)]
        x = x+self.layers[2](self.norms[3](x),q,causal=cache is None,
                             cache=None if cache is None else cache[0])
        x = x+self.layers[3](self.norms[4](x),q,mem,cache=None if cache is None else cache[1])
        x = x+self.layers[4](self.norms[5](x),q)
        return self.readout(self.norms[6](x))

    def forward(self,src,prefix):
        q = self.rotation()
        return self.decode(prefix,self.encode(src,q),q)

    @torch.no_grad()
    def generate(self,src,steps=None):
        steps = self.config.context if steps is None else steps
        if not 1<=steps<=self.config.context:
            raise ValueError("output length outside trained context")
        q = self.rotation()
        memory = self.encode(src,q)
        token,cache,output = src[:,-1:],({},{}),[]
        for i in range(steps):
            token = self.decode(token,memory,q,cache,i).argmax(-1)
            output.append(token)
        return torch.cat(output,1)

    @torch.no_grad()
    def dense(self):
        """Fold rotations, rectangular blocks and corrections into plain weights."""
        with torch.random.fork_rng(devices=[]):
            model = LanguageModel(replace(self.config,groups=(1,)*5,rank=0)).to(self.source_pos)
        for name in ("tokens","norms","readout"):
            getattr(model,name).load_state_dict(getattr(self,name).state_dict())
        model.source_pos.copy_(self.source_pos)
        model.target_pos.copy_(self.target_pos)
        d = self.config.width
        q = self.rotation()
        ident = torch.eye(d,device=self.source_pos.device,dtype=self.source_pos.dtype)
        u = ident if q is None else torch.kron(q.contiguous(),ident[:d//len(q),:d//len(q)].contiguous())
        for mod,target in zip(self.layers,model.layers):
            basis = u if mod.g>1 else ident
            names = ("qkv","out") if isinstance(mod,Attention) else ("expand","reduce")
            for i,name in enumerate(names):
                a,b = getattr(mod,name),getattr(target,name)
                w = a.matrix()
                w = basis @ w if i else w @ basis.T
                b.blocks.copy_(w.view_as(b.blocks))
                if a.bias is not None:
                    b.bias.copy_(basis @ a.bias if i else a.bias)
        return model.eval()

    @torch.no_grad()
    def to_wittcommon(self):
        """Export into the optional earlier wittcommon 0.1.0 dense Transformer."""
        from wittcommon.transformer import Transformer
        c = self.config
        with torch.random.fork_rng(devices=[]):
            old = Transformer(c.width,c.heads,1,c.vocab,c.context).to(self.source_pos)
        m = self.dense()
        old.source_pos.copy_(m.source_pos)
        old.target_pos.copy_(m.target_pos)
        for name in ("tokens","norms","readout"):
            getattr(old,name).load_state_dict(getattr(m,name).state_dict())
        for j,i in enumerate((0,2,3)):
            s,t = m.layers[i],old.attention[j]
            t.qkv.copy_(s.qkv.matrix())
            t.out.copy_(s.out.matrix())
        for j,i in enumerate((1,4)):
            for s,t in zip((m.layers[i].expand,m.layers[i].reduce),(old.ff[j][0],old.ff[j][2])):
                t.weight.copy_(s.matrix())
                t.bias.copy_(s.bias)
        return old.eval()

    def save(self,path,alphabet):
        if len(alphabet)!=self.config.vocab:
            raise ValueError("wrong alphabet")
        torch.save(dict(config=asdict(self.config),state=self.state_dict(),alphabet=alphabet),path)

    @classmethod
    def load(cls,path):
        data = torch.load(path,map_location="cpu",weights_only=True)
        with torch.random.fork_rng(devices=[]):
            m = cls(Config(**data["config"])).to(data["state"]["source_pos"])
        m.load_state_dict(data["state"])
        return m.prepare(),data["alphabet"]
