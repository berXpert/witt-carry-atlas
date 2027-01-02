"""Store one copy of each symmetric sibling interaction and leaf entry."""
import torch
from torch import nn


class SymmetricTree(nn.Module):
    """Trainable, symmetry-preserving representation used by fit_products(tie=True).

    Construction reads the lower half of a rank-one OrderedTree. The caller
    must establish symmetry. fit_products checks the final packed model.
    """
    def __init__(self,model):
        super().__init__()
        tree = model.projection
        g,b = tree.g,tree.bi
        if (model.columns is not None or tree.bias is not None or tree.parts!=1
                or tree.ranks!={2<<j:1 for j in range(g.bit_length()-1)}):
            raise ValueError("expected common labels and one interaction per direction")
        self.register_buffer("order",model.order.clone())
        self.leaf = b
        ij = torch.tril_indices(b,b,device=self.order.device)
        # Derive this tiny indexing table from the leaf size at construction.
        unpack = torch.empty(b,b,dtype=torch.long,device=self.order.device)
        unpack[ij[0],ij[1]] = torch.arange(ij.size(1),device=self.order.device)
        unpack[ij[1],ij[0]] = unpack[ij[0],ij[1]]
        self.register_buffer("unpack",unpack.flatten(),persistent=False)
        self.triangles = nn.Parameter(tree.blocks.detach()[:,0,ij[0],ij[1]].clone())
        self.factors = nn.ParameterList()
        for edge in tree.edges.values():
            # A[odd,even] = up[odd] outer down[even]. Balance the norms
            # across the two sides without assuming a positive operator.
            left = edge.down.detach()[::2,0]
            right = edge.up.detach()[1::2,0,:,0]
            a,b_norm = left.norm(dim=1,keepdim=True),right.norm(dim=1,keepdim=True)
            scale = torch.where((a>0)&(b_norm>0),(b_norm/a).sqrt(),1.)
            w = torch.stack((left*scale,right/scale),dim=1)
            self.factors.append(nn.Parameter(w.flatten(0,1)))

    def forward(self,x):
        if not x.ndim or x.shape[-1]!=self.order.numel():
            raise ValueError("incorrect input width")
        g,b = len(self.triangles),self.leaf
        z = x.index_select(-1,self.order)
        blocks = self.triangles.index_select(1,self.unpack).view(g,b,b)
        y = torch.bmm(z.reshape(-1,g,b).transpose(0,1),blocks).transpose(0,1).reshape_as(x)
        for w in self.factors:
            h,s = w.shape
            summary = torch.bmm(z.reshape(-1,h,s).transpose(0,1),w.unsqueeze(-1))
            other = summary.view(h//2,2,-1,1).flip(1).flatten(0,1)
            y = y+(other*w[:,None,:]).transpose(0,1).reshape_as(x)
        return y.new_empty(y.shape).index_copy_(-1,self.order,y)
