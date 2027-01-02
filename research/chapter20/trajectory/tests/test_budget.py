"""Cross-check hierarchical selection against exhaustive search and a small model."""
from copy import deepcopy
from itertools import product
import random
import unittest

import torch
from torch import nn

from wittalgebra.observe import IOProjection
from wittpath.budget import allocate_blocks,fit_blocks


class BlockTests(unittest.TestCase):
    def test_discrete_optimization(self):
        rng = random.Random(58)
        groups = dict(a=0,b=1,c=0,d=2,e=1)
        for _ in range(12):
            weights = {k:rng.randint(1,5) for k in groups}
            biases = {k:rng.randint(0,3) for k in groups}
            opts = {k:{r:rng.randint(-3,9) for r in (1,2,4)} for k in groups}
            floor = {g:rng.randint(5,15) for g in set(groups.values())}
            rows = []
            for selected in product(*[opts[k] for k in groups]):
                ranks = dict(zip(groups,selected))
                per = {g:sum(weights[k]*ranks[k]+biases[k] for k in groups if groups[k]==g)
                       for g in floor}
                if all(per[g]>=floor[g] for g in floor):
                    rows.append((sum(opts[k][ranks[k]] for k in groups),sum(per.values()),ranks,per))
            for cap in (17,30,37,45,61):
                for exact in (True,False):
                    eligible = [row for row in rows if row[1]==cap or (not exact and row[1]<cap)]
                    def plan():
                        return allocate_blocks(opts,weights,groups,cap,biases=biases,
                                               minimum=floor,exact=exact)
                    if not eligible:
                        with self.assertRaises(ValueError):
                            plan()
                    else:
                        p = plan()
                        self.assertIn((p.loss,p.parameters,p.ranks,p.per_block),eligible)
                        self.assertEqual((p.loss,p.parameters),min((r[0],r[1]) for r in eligible))

    def test_capacity_floor(self):
        opts = {"x":{1:10,2:1,3:0},"y":{1:1,2:.5,3:0}}
        units = {"x":3,"y":3}
        groups = {"x":"early","y":"late"}
        self.assertEqual(allocate_blocks(opts,units,groups,12).ranks,dict(x=3,y=1))
        p = allocate_blocks(opts,units,groups,12,minimum={"late":6})
        self.assertEqual(p.ranks,dict(x=2,y=2))
        self.assertEqual(p.loss,1.5)
        g = {"x":"same","y":"same"}
        retry = allocate_blocks(opts,units,g,12,minimum_rank={"y":2},exact=True)
        self.assertEqual(retry.ranks,p.ranks)
        for lower in ({"z":1},{"x":0},{"x":4}):
            with self.assertRaises(ValueError):
                allocate_blocks(opts,units,g,12,minimum_rank=lower)
        with self.assertRaises(ValueError):
            allocate_blocks(opts,units,groups,13,exact=True)

    def test_validation(self):
        for bad in ({0:.1},{1:float("nan")},{2:float("inf")},{}):
            with self.assertRaises(ValueError):
                allocate_blocks({"x":bad},{"x":1},{"x":0},5)
        for overrides in (dict(groups={}),dict(units={"x":0}),dict(biases={"x":-1}),
                          dict(minimum={"unknown":4}),dict(minimum={0:-1}),dict(budget=0)):
            inputs = dict(losses={"x":{2:.25}},units={"x":2},groups={"x":0},budget=5)
            with self.assertRaises(ValueError):
                allocate_blocks(**dict(inputs,**overrides))

    def test_project_train_and_restore(self):
        torch.manual_seed(35)
        m = nn.Sequential(nn.Linear(6,6),nn.Tanh(),nn.Linear(6,4)).eval()
        old = deepcopy(m.state_dict())
        data = [torch.randn(16,6) for _ in range(3)]
        groups = {"0":"a","2":"b"}
        p = fit_blocks(m,groups,data,data[-1],rank_step=2,probes=2)
        # Full rank exactly reconstructs the observed affine maps up to the ridge.
        full = p.plan(6*12+4*10+10,exact=True)
        self.assertEqual(full.ranks,{"0":6,"2":4})
        torch.testing.assert_close(p.compact(full)(data[0]),m(data[0]),rtol=1e-4,atol=1e-4)
        small = p.plan(54,minimum={"b":24},exact=True)
        student = p.compact(small)
        self.assertEqual(sum(z.numel() for z in student.parameters()),54)
        self.assertIsInstance(student[0],IOProjection)
        opt = torch.optim.AdamW(student.parameters(),lr=.001)
        student.train()
        student(data[0]).square().mean().backward()
        opt.step()
        torch.testing.assert_close(old,m.state_dict(),rtol=0,atol=0)
        self.assertFalse(torch.equal(student[0].up,p.compact(small)[0].up))
        with self.assertRaises(ValueError):
            fit_blocks(m.train(),groups,data,data[-1])

    def test_duplicate_targets_and_nesting(self):
        mod = nn.Linear(3,3)
        shared = nn.Sequential(mod,mod).eval()
        nested = nn.Sequential(nn.Sequential(mod)).eval()
        for m,groups in ((shared,{"0":1,"1":1}),(nested,{"0":1,"0.0":2})):
            with self.assertRaises(ValueError):
                fit_blocks(m,groups,[torch.randn(5,3)],torch.randn(2,3))
