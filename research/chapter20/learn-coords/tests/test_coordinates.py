import unittest
import torch
from torch import nn
from wittalgebra.observe import IOProjection
from wittplan import rebalance_projections_
from wittlearn.coordinates import METHODS,discover_coordinates,metric_transform


def projection(i,o,k):
    return IOProjection(torch.randn(k,i)*.08,torch.randn(o,k)*1.5,torch.randn(o))


def loss(m,batch):
    x,t = batch
    return (m(x)-t).square().mean()


def cost(a,b,r):
    inv = torch.linalg.inv(r)
    return float((inv@a@inv.T+r.T@b@r).trace())


class Coordinates(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(35)
        self.m = nn.Sequential(projection(6,12,4),nn.GELU(),projection(12,3,3)).double().eval()
        self.data = [(torch.randn(12,6,dtype=torch.double),torch.randn(12,3,dtype=torch.double))
                     for _ in range(8)]

    def test_spd_minimum(self):
        x,y = torch.randn(2,7,7,dtype=torch.double)
        eye = torch.eye(7,dtype=torch.double)
        a,b = x.T@x+eye,y.T@y+eye
        r = metric_transform(a,b)
        m = r@r.T
        torch.testing.assert_close(m@b@m,a)
        self.assertLess(cost(a,b,r),cost(a,b,eye))
        for _ in range(20):
            self.assertLess(cost(a,b,r),cost(a,b,r+.04*torch.randn_like(r)))
        q = torch.linalg.qr(x).Q
        self.assertAlmostEqual(cost(a,b,r@q),cost(a,b,r),places=10)
        s = torch.linalg.svdvals(metric_transform(a,b,limit=1.05))
        self.assertTrue(s.max()<1.050001 and s.min()>1/1.050001)

    def test_diagonal(self):
        a = torch.diag(torch.tensor([1.,16.,81.]))
        b = torch.eye(3)
        torch.testing.assert_close(metric_transform(a,b),torch.diag(torch.tensor([1.,2.,3.])).double())
        for bad in (a*float("nan"),-a,torch.zeros(3,3),torch.randn(3,3)):
            with self.assertRaises(ValueError):
                metric_transform(bad,b)

    def test_gradient_rule(self):
        u,d = self.m[0].up,self.m[0].down
        r = torch.randn(4,4,dtype=u.dtype)+torch.eye(4)*4
        gu,gd = torch.autograd.grad((u@d).square().mean(),(u,d))
        v,w = u@r,torch.linalg.solve(r,d)
        gv,gw = torch.autograd.grad((v@w).square().mean(),(v,w))
        torch.testing.assert_close(gv,gu@torch.linalg.inv(r).T)
        torch.testing.assert_close(gw,r.T@gd)

    def test_coordinates_and_balancing(self):
        import copy
        x = self.data[0][0]
        for name in METHODS:
            y,meta = discover_coordinates(self.m,loss,self.data,methods=[name])
            torch.testing.assert_close(y(x),self.m(x),atol=2e-12,rtol=1e-11)
            self.assertEqual(meta.chosen,name)
            self.assertEqual(meta.trial_steps,0)
            if name=="balanced":
                base = rebalance_projections_(copy.deepcopy(self.m))
                for p,q in zip(y.parameters(),base.parameters()):
                    torch.testing.assert_close(p,q,atol=0,rtol=0)
            if name in ("metric","diagonal","axes"):
                self.assertLess(meta.sensitivity[name],1.)

    def test_search_does_not_keep_updates(self):
        x = self.data[0][0]
        loss(self.m,self.data[0]).backward()
        before = [(p.clone(),p.grad.clone()) for p in self.m.parameters()]
        def run():
            return discover_coordinates(self.m,loss,self.data[:3],
                                        trial=self.data[3:6],score=self.data[6:])
        rng = torch.random.get_rng_state()
        y,meta = run()
        _,again = run()
        self.assertTrue(torch.equal(rng,torch.random.get_rng_state()))
        self.assertEqual(meta.scores,again.scores)
        self.assertEqual(meta.trial_steps,(len(METHODS)+1)*3)
        self.assertEqual(meta.chosen,min(meta.scores,key=lambda k:sum(meta.scores[k])))
        self.assertAlmostEqual(meta.sensitivity["metric"],meta.sensitivity["axes"],places=10)
        self.assertAlmostEqual(meta.sensitivity["random"],1.,places=10)
        torch.testing.assert_close(y(x),self.m(x),atol=2e-12,rtol=1e-11)
        self.assertTrue(all(p.grad is None for p in y.parameters()))
        for p,(init,grad) in zip(self.m.parameters(),before):
            self.assertTrue(torch.equal(p,init) and torch.equal(p.grad,grad))

    def test_keep_original(self):
        y,report = discover_coordinates(self.m,loss,self.data,methods=["original"])
        self.assertEqual(report.changes["original"],0)
        for p,q in zip(y.parameters(),self.m.parameters()):
            torch.testing.assert_close(p,q,atol=0,rtol=0)
            self.assertNotEqual(p.data_ptr(),q.data_ptr())
        self.m.register_parameter("alias",self.m[0].up)
        with self.assertRaises(ValueError):
            discover_coordinates(self.m,loss,self.data,methods=["original"])

    def test_zero_gradients(self):
        def zero(model,batch):
            return loss(model,batch)*0
        y,report = discover_coordinates(self.m,zero,self.data,methods=("metric",))
        self.assertAlmostEqual(report.sensitivity["metric"],1.)
        torch.testing.assert_close(y(self.data[0][0]),self.m(self.data[0][0]))

    def test_rejections(self):
        for kw in (dict(methods=["bad"]),dict(methods=["rms","rms"]),dict(ridge=0),
                   dict(limit=float("nan")),dict(lr=0),dict(score=self.data),dict()):
            with self.assertRaises(ValueError):
                discover_coordinates(self.m,loss,self.data,**kw)
        for bad in (nn.Identity().eval(),self.m.train()):
            with self.assertRaises(ValueError):
                discover_coordinates(bad,loss,self.data,methods=["metric"])
        self.m.eval()[0].down.requires_grad_(False)
        with self.assertRaises(ValueError):
            discover_coordinates(self.m,loss,self.data,methods=["metric"])
