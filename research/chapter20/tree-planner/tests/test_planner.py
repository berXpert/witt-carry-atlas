"""Independent controls for measured representation selection."""
import unittest
from dataclasses import replace

import torch
from wittalgebra import Tree
from wittplan.planner import (
    Candidate, profile, select, dense_candidates, toeplitz_candidate, operator_candidate,
    operator_candidates, product_candidates,
)


class Planner(unittest.TestCase):
    def setUp(self):
        self.gen = torch.Generator().manual_seed(35)
        self.x = torch.randn(6,32,dtype=torch.float64,generator=self.gen)

    def test_cost_horizon(self):
        # Use known costs instead of a wall-clock assertion.
        ref = lambda x:2*x
        choices = [operator_candidate("ordinary",ref,nbytes=64),
                   operator_candidate("reuse",ref,nbytes=32,setup_s=1.)]
        table = profile(ref,choices,self.x,batch=2,repeats=1)
        self.assertGreaterEqual(table.records[1].setup_s,1.)
        table = replace(table,records=(replace(table.records[0],setup_s=0.,call_s=.01),
                                       replace(table.records[1],setup_s=1.,call_s=.001)))
        self.assertEqual(table.frontier(),((1,"ordinary"),(112,"reuse")))
        self.assertEqual(table.frontier(max_bytes=32),((1,"reuse"),))
        self.assertEqual(table.choose().name,"ordinary")
        plan = table.choose(calls=200)
        self.assertEqual(plan.name,"reuse")
        self.assertAlmostEqual(plan.total_s,1.2)
        self.assertEqual(table.choose(max_bytes=32).name,"reuse")
        self.assertEqual(table.choose(setup_paid=True).name,"reuse")
        torch.testing.assert_close(plan(self.x.reshape(2,3,32)),2*self.x.reshape(2,3,32))
        with self.assertRaises(ValueError):
            plan(self.x.float())

    def test_failed_candidates(self):
        ref = lambda x:x
        def boom():
            raise ArithmeticError("invalid pivot")
        def mutate(x):
            return x.zero_()
        def huge():
            raise AssertionError("over-budget builder must be skipped")
        choices = [
            Candidate("huge",huge,min_bytes=5000),
            Candidate("overflow",lambda:(ref,3000)),
            Candidate("invalid",boom),
            Candidate("malformed",lambda:(lambda x:x[:,:-1],12)),
            Candidate("nan",lambda:(lambda x:x*float("nan"),8)),
            Candidate("bad",lambda:(mutate,12)),
            Candidate("safe",lambda:(ref,16)),
        ]
        source = self.x.clone()
        table = profile(ref,choices,self.x,batch=4,repeats=2,max_bytes=16)
        self.assertEqual(table.choose().name,"safe")
        self.assertIn("before build",table.records[0].reason)
        self.assertIn("invalid pivot",table.records[2].reason)
        self.assertTrue(all(r.reason for r in table.records[:-1]))
        torch.testing.assert_close(self.x,source)
        with self.assertRaisesRegex(ValueError,"no feasible"):
            table.choose(max_bytes=12)

    def test_accuracy_and_zero_outputs(self):
        x = self.x.clone()
        x[0] = 0.
        yes = operator_candidate("exact",lambda z:z,nbytes=4)
        near = operator_candidate("near",lambda z:.95*z,nbytes=2)
        biased = operator_candidate("biased",lambda z:z+1e-6,nbytes=1)
        table = profile(lambda z:z,[yes,near,biased],x,repeats=1,batch=4)
        self.assertEqual(table.choose(rtol=.01).name,"exact")
        self.assertEqual(table.choose(max_bytes=2,rtol=.06).name,"near")
        self.assertGreater(table.records[2].error,1.)
        with self.assertRaises(ValueError):
            table.choose(rtol=1e-3,max_bytes=2)

    def test_fft_nonsymmetric_and_invalid_structure(self):
        col,row = self.x[:2].clone()
        row[0] = col[0]
        i = torch.arange(32)
        d = i[:,None]-i
        a = torch.where(d>=0,col[d.abs()],row[d.abs()])
        ref = lambda x:x@a.T
        small = select(ref,[toeplitz_candidate(col,row)],self.x,batch=4,rtol=1e-10,repeats=2)
        fresh = torch.randn(32,dtype=self.x.dtype,generator=self.gen)
        torch.testing.assert_close(small(fresh),ref(fresh))
        self.assertEqual(small.nbytes,66*8)
        a[5,7] += .01
        catalog = profile(ref,dense_candidates(a),self.x,batch=2,repeats=1)
        self.assertIn("not Toeplitz",catalog.records[-1].reason)
        self.assertIn(catalog.choose().name,("torch","numpy"))

    def test_low_rank_rectangular(self):
        a = (torch.randn(17,3,dtype=self.x.dtype,generator=self.gen)
             @ torch.randn(3,32,dtype=self.x.dtype,generator=self.gen))
        options = dense_candidates(a,ranks=(1,3))
        chosen = select(lambda x:x@a.T,options,self.x,max_bytes=3*(17+32)*8,rtol=1e-10,repeats=1)
        self.assertEqual(chosen.name,"svd-3")
        fresh = torch.randn(4,32,dtype=self.x.dtype,generator=self.gen)
        torch.testing.assert_close(chosen(fresh),fresh@a.T)

    def test_implicit_expansion_guard(self):
        never = operator_candidates(lambda x:x,2**24,torch.float64,nbytes=0)
        with self.assertRaisesRegex(ValueError,"max_dense_bytes"):
            never[1].build()
        options = operator_candidates(lambda x:2*x,32,torch.float64,nbytes=10)
        table = profile(lambda x:2*x,options,self.x,repeats=1)
        self.assertEqual(table.records[1].nbytes,32*32*8)
        self.assertEqual(table.records[1].error,0.)

    def test_product_storage_and_failure(self):
        def tree(order,r):
            u = torch.randn(2,16,r,dtype=self.x.dtype,generator=self.gen)
            v = torch.randn(2,16,r,dtype=self.x.dtype,generator=self.gen)
            return Tree(torch.eye(8,dtype=self.x.dtype).repeat(4,1,1),{2:(u,v)},order)
        a,b = tree(torch.arange(32),1),tree(torch.arange(32),2)
        ref = lambda x:a(b(x))
        options = product_candidates(a,b,ranks=(1,))
        table = profile(ref,options,self.x,batch=2,repeats=1)
        for choice,record in zip(options[:4],table.records[:4]):
            self.assertIsNone(record.reason)
            self.assertLess(record.error,1e-10)
            self.assertEqual(choice.min_bytes,record.nbytes)
        self.assertGreater(table.records[-1].error,.01)
        c = tree(torch.arange(32).roll(1),1)
        table = profile(lambda x:a(c(x)),product_candidates(a,c),self.x,repeats=1)
        self.assertIn(table.choose().name,("chain","lazy"))
        self.assertIn("incompatible",table.records[-1].reason)
        table = profile(ref,product_candidates(a,b,max_compiled_bytes=0),self.x,repeats=1)
        self.assertIn("max_compiled_bytes",table.records[-1].reason)

    def test_shared_sequence_and_fallback(self):
        from wittplan.planner import sequence_candidates
        order = torch.arange(32)
        u = torch.ones(2,16,1,dtype=self.x.dtype)*.1
        a = Tree(torch.eye(8,dtype=self.x.dtype).repeat(4,1,1),{2:(u,u)},order)
        b = a.shifted(.3)
        seq = sequence_candidates([a,b,a],power=2)
        table = profile(lambda x:a(b(a(a(b(a(x)))))),seq,self.x,repeats=1)
        self.assertEqual(table.records[0].nbytes,a.nbytes+b.nbytes)
        self.assertIsNone(table.records[1].reason)
        self.assertLess(table.records[1].error,1e-9)
        c = Tree(b.leaves,b.edges,order.roll(1))
        table = profile(lambda x:a(c(x)),sequence_candidates([a,c]),self.x,repeats=1)
        self.assertEqual(table.choose().name,"sequence")
        self.assertIsNotNone(table.records[1].reason)

    def test_directional_challenge(self):
        # A narrow important direction can escape random probes.
        source = torch.randn(16,4096,generator=self.gen)
        def reference(x):
            y = x.clone()
            y[:,0] *= 2
            return y
        cheap = operator_candidate("identity",lambda x:x,nbytes=0)
        choice = select(reference,[cheap],source,rtol=.1,repeats=1)
        challenge = torch.zeros(1,4096)
        challenge[:,0] = 1
        self.assertEqual(float((choice(challenge)-reference(challenge)).norm()/
                               reference(challenge).norm()),.5)
        with self.assertRaisesRegex(ValueError,"no feasible"):
            select(reference,[cheap],torch.cat((source,challenge)),rtol=.1,repeats=1)

    def test_configuration_errors(self):
        fn = lambda x:x
        option = operator_candidate("a",fn,nbytes=0)
        with self.assertRaises(ValueError):
            profile(fn,[option,option],self.x)
        with self.assertRaises(ValueError):
            profile(fn,[option],self.x,batch=7)
        with self.assertRaises(ValueError):
            profile(lambda x:x/0,[option],self.x)
        with self.assertRaises(ValueError):
            select(fn,[option],self.x,calls=0)
        with self.assertRaises(ValueError):
            Candidate("x",None)


if __name__=="__main__":
    unittest.main()
