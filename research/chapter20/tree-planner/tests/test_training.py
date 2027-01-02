"""Independent checks of observed projection transfer at a training boundary."""
import unittest

import torch
from torch import nn

from wittalgebra.observe import capture_io, IOProjection
from wittplan.training import fit_projections, _fisher


class Transfer(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(119)
        self.net = nn.Sequential(nn.Linear(10,12),nn.Tanh(),nn.Linear(12,7)).eval()
        self.data = torch.randn(3,32,10)
        self.holdout = torch.randn(24,10)

    def test_prediction_budget_and_teacher(self):
        before = self.net(self.holdout).detach()
        for m,count,revs in (("energy",0,0),("kl",10,0),("fisher",1,4)):
            student,info = fit_projections(self.net,("0","2"),self.data,self.holdout,
                                            197,method=m,rank_step=2)
            self.assertIsInstance(student[0],IOProjection)
            self.assertEqual(info.calibration_batches,3)
            self.assertEqual((info.search_forwards,info.reverse_products),(count,revs))
            self.assertEqual(sum(p.numel() for p in student.parameters()),info.selected_parameters)
            self.assertLessEqual(info.selected_parameters,197)
            self.assertTrue(all(p.grad is None for p in self.net.parameters()))
            self.assertFalse(student.training)
            self.assertFalse(any(layer._forward_hooks for layer in self.net.modules()))
            student(self.holdout).sum().backward()
            self.assertTrue(all(p.grad is not None for p in student.parameters()))
            self.assertTrue(all(p.grad is None for p in self.net.parameters()))
            torch.testing.assert_close(before,self.net(self.holdout),atol=0,rtol=0)

    def test_linear_fisher_matches_explicit_residual(self):
        net = nn.Sequential(nn.Linear(10,5)).eval()
        modules = {"0":net[0]}
        key = ("0",0,None)
        with torch.no_grad(),capture_io(modules) as seen:
            net(self.data)
        path = seen[key].fit()
        choices = [1,2,3]
        costs = _fisher(net,modules,{key:path},self.holdout,lambda z:z,{key:choices},3,42)
        z = net(self.holdout)
        p = z.softmax(-1)
        gen = torch.Generator().manual_seed(42)
        draws = [torch.multinomial(p,1,generator=gen) for _ in range(3)]
        for r in choices:
            residual = z-path.project(r)(self.holdout)
            mean = (p*residual).sum(-1,keepdim=True)
            ref = sum((residual.gather(1,d)-mean).square().mean() for d in draws)/6
            self.assertAlmostEqual(costs[key][r],float(ref.detach()),places=6)

    def test_small_full_regression(self):
        student,info = fit_projections(self.net,["0"],self.data,self.holdout,232,
                                        method="energy",rank_step=10)
        self.assertEqual(info.ranks,{"0":10})
        torch.testing.assert_close(self.net(self.holdout),student(self.holdout),atol=2e-5,rtol=1e-5)
        self.assertNotEqual(student[2].weight.data_ptr(),self.net[2].weight.data_ptr())

    def test_seeded_and_detached(self):
        for p in self.net.parameters():
            p.requires_grad_(False)
        state = torch.get_rng_state()
        with torch.no_grad():
            def run():
                return fit_projections(self.net,("0","2"),self.data,self.holdout,190,
                                       method="fisher",rank_step=2,seed=99)[1]
            info,other = run(),run()
        self.assertEqual(info.ranks,other.ranks)
        self.assertTrue(torch.equal(torch.get_rng_state(),state))

    def test_rejection_and_hook_cleanup(self):
        with self.assertRaises(ValueError):
            fit_projections(self.net,["0"],self.data,self.holdout,1,method="energy")
        with self.assertRaises(ValueError):
            fit_projections(self.net,["0","0"],self.data,self.holdout,200)
        with self.assertRaises(ValueError):
            fit_projections(self.net,["0"],[],self.holdout,200)
        with self.assertRaises(ValueError):
            fit_projections(self.net,["0"],self.data,self.holdout,200,
                            method="fisher",select=lambda z:z*float("nan"))
        self.assertFalse(self.net[0]._forward_hooks)
        with self.assertRaises(ValueError):
            fit_projections(self.net.train(),["0"],self.data,self.holdout,200)


    def test_rebalancing_preserves_logits(self):
        from wittplan.training import rebalance_projections_
        m,_ = fit_projections(self.net,["0","2"],self.data,self.holdout,190,
                              method="energy",rank_step=2)
        with torch.no_grad():
            m[0].down[0].zero_()  # degenerate components must stay finite
            m[2].up.mul_(128.)
            m[2].down.div_(128.)
            reference = m(self.holdout)
            count = sum(p.numel() for p in m.parameters())
            self.assertIs(rebalance_projections_(m),m)
            self.assertEqual(count,sum(p.numel() for p in m.parameters()))
            torch.testing.assert_close(m[2].down.norm(dim=1),m[2].up.norm(dim=0))
            torch.testing.assert_close(m(self.holdout),reference,rtol=1e-5,atol=1e-6)

    def test_training_step_after_projection_change(self):
        from wittplan.training import rebalance_projections_
        student,_ = fit_projections(self.net,["0","2"],self.data,self.holdout,190,
                                   method="kl",rank_step=2)
        rebalance_projections_(student)
        before = student(self.holdout).detach()
        optimizer = torch.optim.AdamW(student.parameters(),lr=.001)
        student.train()
        student(self.holdout).square().mean().backward()
        optimizer.step()
        self.assertTrue(torch.isfinite(student(self.holdout)).all())
        self.assertFalse(torch.equal(before,student(self.holdout)))


if __name__=="__main__":
    unittest.main()
