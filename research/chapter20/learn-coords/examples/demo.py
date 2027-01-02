"""A CPU demonstration of coordinate choice with no checkpoint or data download."""
import torch
from torch import nn
from wittalgebra.observe import IOProjection
from wittlearn import discover_coordinates


def loss(model,batch):
    x,target = batch
    return (model(x)-target).square().mean()


def main():
    torch.set_num_threads(1)
    torch.manual_seed(35)
    m = nn.Sequential(IOProjection(torch.randn(8,32)*.02,torch.randn(16,8),torch.zeros(16)),
                      nn.Tanh(), nn.Linear(16,4)).eval()
    teacher = torch.randn(32,4)*.1
    def batches(count):
        x = torch.randn(count,32,32)
        x[:,:,:4] *= 4.
        return list(zip(x,(x@teacher).tanh()))
    calibration,trial,score = batches(8),batches(10),batches(8)
    train,test = batches(80),batches(12)
    chosen,report = discover_coordinates(m,loss,calibration,trial=trial,score=score,lr=.002)
    balanced,_ = discover_coordinates(m,loss,calibration,methods=("balanced",))
    print("Temporary mean losses",{k:round(sum(v)/len(v),6) for k,v in report.scores.items()})
    print("Selected",report.chosen)
    original = m(test[0][0]).detach().clone()
    for name,model in (("original",m),("balanced",balanced),("selected",chosen)):
        torch.testing.assert_close(model(test[0][0]),original,atol=1e-5,rtol=1e-5)
        before = float(loss(model,test[0]).detach())
        opt = torch.optim.AdamW(model.parameters(),lr=.002)
        for batch in train:
            opt.zero_grad(set_to_none=True)
            loss(model,batch).backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(),1.)
            opt.step()
        print(name,"same starting loss",round(before,6),
              "final test MSE",round(sum(float(loss(model,b).detach()) for b in test)/len(test),6))


if __name__=="__main__":
    main()
