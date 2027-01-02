"""Small paired optimizer example. Requires PyTorch and the research wheels."""
from copy import deepcopy
import torch
from wittalgebra.observe import IOProjection
from wittdyn import discover_frame,StreamAdamW


def main():
    torch.manual_seed(35)
    torch.set_num_threads(1)
    a = IOProjection(torch.randn(16,32)*.05,torch.randn(32,16)*.5,torch.zeros(32))
    b = deepcopy(a)
    opt = torch.optim.AdamW(a.parameters())
    try:
        other = StreamAdamW(b.parameters())
    except (RuntimeError,OSError) as exc:
        print("Native path unavailable, using torch.optim.AdamW",exc)
        other = torch.optim.AdamW(b.parameters())
    frame = None
    for j in range(24):
        if j==4:
            frame = discover_frame(b,other)
            print("rescaled axes",int((frame.scales[""]!=1).sum()),"of",len(b.down))
        x,y = torch.randn(16,32),torch.randn(16,32)
        for net,optimizer in ((a,opt),(b,other)):
            optimizer.zero_grad(set_to_none=True)
            z = frame.call(net,x) if net is b and frame else net(x)
            (z-y).square().mean().backward()
            torch.nn.utils.clip_grad_norm_(net.parameters(),1.)
            optimizer.step()
    for k in ("weight","exp_avg","exp_avg_sq"):
        pairs = list(zip(a.parameters(),b.parameters()))
        if k!="weight":
            pairs = [(opt.state[p][k],other.state[q][k]) for p,q in pairs]
        print(k,"largest absolute gap",max(float((x.detach()-y.detach()).abs().max()) for x,y in pairs))


if __name__=="__main__":
    main()
