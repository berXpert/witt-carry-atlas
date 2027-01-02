"""Independent checks of passive fitting, output slicing and storage limits."""
from itertools import product
import unittest

import torch
from torch import nn

from wittalgebra.observe import (IOMoments, allocate_ranks, capture_io, project_layers,
                                 load_projection, projection_layout, sensitivity_costs)


class Opaque(nn.Module):
    # Arbitrary callable stored as a closure. No named parameters.
    def __init__(self,fn):
        super().__init__()
        self.fn = fn

    def forward(self,x,start=0,end=3):
        return self.fn(x)[...,2*start:2*end]


class TestObserved(unittest.TestCase):
    def setUp(self):
        self.rng = torch.Generator().manual_seed(35)

    def rand(self,*shape):
        return torch.randn(*shape,generator=self.rng,dtype=torch.float64)

    def test_streaming_merge_and_affine_fit(self):
        x = self.rand(7,16,9)+3
        w = self.rand(9,12)
        y = x@w+self.rand(12)
        m = IOMoments()
        for i in range(7):
            m.add(x[i],y[i])
        xx = x.flatten(0,1)
        yy = y.flatten(0,1)
        torch.testing.assert_close(m.xy,(xx-xx.mean(0)).T@(yy-yy.mean(0)))
        self.assertEqual(m.count,112)
        fitted = m.fit(ridge=1e-12).project(9,dtype=torch.float64)
        torch.testing.assert_close(fitted(x),y,atol=1e-8,rtol=1e-8)
        fitted(x).sum().backward()
        self.assertTrue(all(p.grad is not None for p in fitted.parameters()))

    def test_optimum_with_unequal_scales(self):
        x = self.rand(160,6)*torch.arange(1,7)
        y = self.rand(160,7)+x@self.rand(6,7)
        xc,yc = x-x.mean(0),y-y.mean(0)
        # Independent augmented least squares construction, followed by
        # orthogonal truncation of its fitted outputs.
        ridge = .02
        pad = torch.eye(6,dtype=x.dtype)*(ridge*xc.square().sum()/6).sqrt()
        a = torch.cat((xc,pad))
        b = torch.cat((yc,torch.zeros(6,7,dtype=x.dtype)))
        unconstrained = torch.linalg.lstsq(a,b).solution
        u,s,v = torch.linalg.svd(a@unconstrained,full_matrices=False)
        optimum = (u[:,:3]*s[:3])@v[:3]
        path = IOMoments().add(x,y).fit(ridge=ridge)
        m = path.project(3,dtype=x.dtype)
        torch.testing.assert_close(m(x),optimum[:len(x)]+y.mean(0))
        torch.testing.assert_close(path.project(3,dtype=x.dtype,dense=True)(x),m(x))
        self.assertAlmostEqual(path.energy-float(path.gains[:3].sum()),
                               float((optimum-b).square().sum()/len(x)),places=9)

    def test_opaque_teacher_and_split_segments(self):
        w = self.rand(5,2)@self.rand(2,6)
        bias = self.rand(6)
        teacher = Opaque(lambda x:x@w+bias)
        x = self.rand(80,5)
        with capture_io({"a":teacher}) as stats:
            teacher(x,0,1)
            teacher(x=x*2-1,start=1,end=3)
        paths = {k:s.fit(ridge=1e-12) for k,s in stats.items()}
        ranks = {k:2 for k in paths}
        mods = project_layers(paths,ranks,parts={"a":3},dtype=x.dtype)
        m = mods["a"]
        z = self.rand(3,5)
        other = load_projection(m.state_dict(),projection_layout(m))
        for start,end in ((0,1),(0,3),(1,3),(0,2)):
            torch.testing.assert_close(m(z,start,end),teacher(z,start,end))
            torch.testing.assert_close(m(z,start,end),other(z,start,end))
        self.assertEqual(sum(p.numel() for p in m.parameters()),2*(5+2+5+4)+6)
        self.assertFalse(list(teacher.parameters()))
        self.assertTrue(all(s.count==80 for s in stats.values()))
        with self.assertRaises(ValueError):
            project_layers(paths,ranks)

    def test_sensitivity_and_failure_cleanup(self):
        model = nn.Linear(3,4).double()
        x = self.rand(80,3)
        y = model(x).detach()
        modules = {"layer":model}
        with capture_io(modules) as stats:
            model(input=x)
        paths = {k:v.fit() for k,v in stats.items()}
        def evaluate():
            return (model(input=x)-y).square().sum()
        scores = sensitivity_costs(modules,paths,evaluate,dtype=x.dtype)
        self.assertLess(scores[("layer",0,None)][3],1e-9)
        with self.assertRaises(ValueError):
            sensitivity_costs(modules,paths,lambda:0.,dtype=x.dtype)
        self.assertEqual(float(evaluate().detach()),0.)

    def test_input_keyword_and_cleanup(self):
        m = nn.Linear(3,4).double()
        with self.assertRaises(ValueError):
            with capture_io({"net":m}) as stats:
                m(input=self.rand(10,3))
                m(torch.full((3,),float("inf"),dtype=torch.float64))
        m(self.rand(2,3))
        self.assertEqual(stats[("net",0,None)].count,10)

    def test_discrete_budget_exactness(self):
        paths = {i:IOMoments().add(self.rand(55,d),self.rand(55,o)).fit()
                 for i,(d,o) in enumerate([(5,4),(4,7),(12,5)])}
        costs = {k:{r:float(self.rand(1).abs()) for r in range(1,5)} for k in paths}
        def error(rs):
            return sum(costs[k][r] for k,r in enumerate(rs))
        def size(rs):
            return sum(r*paths[k].cost+len(paths[k].my) for k,r in enumerate(rs))
        for b in (53,70,90,110):
            optimum = min(error(r) for r in product(range(1,5),repeat=3) if size(r)<=b)
            result = tuple(allocate_ranks(paths,b,losses=costs).values())
            self.assertLessEqual(size(result),b)
            self.assertAlmostEqual(error(result),optimum)
        with self.assertRaises(ValueError):
            allocate_ranks(paths,40)

    def test_degenerate_and_malformed(self):
        x = self.rand(16,3)
        self.assertTrue(torch.isfinite(IOMoments().add(x[:,[0,0,1]],x).fit().gains).all())
        with self.assertRaises(ValueError):
            IOMoments().add(x, x[:5])
        with self.assertRaises(ValueError):
            IOMoments().add(x*0,x).fit()
        with self.assertRaises(ValueError):
            IOMoments().add(x,x).fit(ridge=0)


if __name__=="__main__":
    unittest.main()
