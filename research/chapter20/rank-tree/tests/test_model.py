import io
import unittest

import torch
from wittrank import Config,LanguageModel
from witttree.metal import available
from witttree.inference import MetalLM
from witttree.model import TreeLM,projections


class ModelTest(unittest.TestCase):
    def setUp(self):
        torch.set_num_threads(1)
        torch.manual_seed(58)
        self.config = Config(width=16,vocab=8,context=6,groups=(8,4,4,2,2))
        self.m = TreeLM(self.config,({8:1},{},{2:2,4:2},{1:2,2:1},{2:3}))
        self.x = torch.randint(8,(3,6))
        with torch.no_grad():
            for _,_,p in projections(self.m):
                for e in p.edges.values():
                    e.up.normal_(std=.1)
        self.m.prepare()

    @torch.no_grad()
    def test_flat_import_and_initialization(self):
        torch.manual_seed(11)
        m = LanguageModel(self.m.config)
        torch.manual_seed(11)
        paired = TreeLM(self.config,self.m.layout)
        x = self.x
        self.assertTrue(torch.equal(m(x,x),paired(x,x)))
        for _,_,p in projections(m):
            if p.r:
                p.up.normal_(std=.1)
        converted = TreeLM.from_flat(m.prepare()).prepare()
        torch.testing.assert_close(m(x,x),converted(x,x),atol=0,rtol=0)
        self.assertTrue(torch.equal(converted.generate(x),m.generate(x)))
        self.assertIsNot(m.raw,converted.raw)

    @torch.no_grad()
    def test_dense_cache_causality_and_roundtrip(self):
        x,m = self.x,self.m
        full = m(x,x)
        torch.testing.assert_close(m.dense()(x,x),full,atol=3e-6,rtol=1e-5)
        perturbed = x.clone()
        perturbed[:,3:] = (perturbed[:,3:]+1)%8
        torch.testing.assert_close(m(x,perturbed)[:,:3],full[:,:3])
        q = m.rotation()
        mem = m.encode(x,q)
        cache = ({},{})
        cached = torch.cat([m.decode(x[:,i:i+1],mem,q,cache,i) for i in range(6)],1)
        torch.testing.assert_close(full,cached,atol=3e-6,rtol=1e-5)
        buf = io.BytesIO()
        m.save(buf,"abcdefgh")
        buf.seek(0)
        loaded,abc = TreeLM.load(buf)
        self.assertEqual(abc,"abcdefgh")
        self.assertEqual(m.layout,loaded.layout)
        self.assertTrue(torch.equal(loaded(x,x),full))
        self.assertIsNone(m.train().fixed)

    @unittest.skipUnless(available(),"MPS compiler unavailable")
    def test_metal_lm(self):
        packed = MetalLM(self.m).eval()
        x = self.x.to("mps")
        torch.testing.assert_close(packed(x,x).cpu(),self.m(self.x,self.x),atol=3e-5,rtol=1e-4)
        self.assertTrue(torch.equal(packed.generate(x).cpu(),self.m.generate(self.x)))
        with self.assertRaises(RuntimeError):
            packed.train()
