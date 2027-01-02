"""A small demonstration without a network connection or pretrained weights."""
import torch
from torch import nn
from copy import deepcopy
from wittalgebra.observe import IOProjection
from wittstep import product_cost,reassociate,fold_expensive

if __name__=="__main__":
    torch.manual_seed(35)
    layer = IOProjection(torch.randn(16,16),torch.randn(16,16),torch.zeros(16))
    original = nn.Sequential(layer).double()
    x = torch.randn(128,16,dtype=torch.double)
    print(product_cost(len(x),16,16,16))
    for name,m in [("factors",deepcopy(original)),("product first",reassociate(original)),
                   ("permanent fold",fold_expensive(original))]:
        torch.testing.assert_close(m(x),original(x))
        opt = torch.optim.AdamW(m.parameters(),lr=.001)
        m(x).square().mean().backward()
        opt.step()
        if name=="factors":
            reference = m(x).detach()
        error = float((m(x).detach()-reference).norm()/reference.norm())
        print(name,sum(p.numel() for p in m.parameters()),"parameters, relative error after one update",error)
