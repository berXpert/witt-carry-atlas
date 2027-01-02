import io
import unittest

import torch
from wittrank import Config,LanguageModel
from witttree.metal import available
from witttree.model import projections

from witthier.model import HierarchyLM,moments
from witthier.inference import PackedLM
from witthier.attention import route_model


class ModelTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(35)
        torch.set_num_threads(1)
        self.src = torch.randint(8,(3,8))
        self.y = torch.randint(8,(3,8))
        self.teacher = LanguageModel(Config(vocab=8,width=16,context=8)).prepare()
        self.covs = moments(self.teacher,[(self.src,self.y)])
        self.groups = (4,4,4,4,2)
        self.ranks = (0,0,3,0,3)

    def fit(self,name):
        return HierarchyLM.from_dense(self.teacher,self.groups,self.ranks,
                                      method=name,covariances=self.covs)

    def test_hooks_and_moment(self):
        self.assertEqual(len(self.covs),10)
        x = self.teacher.tokens(self.src)+self.teacher.source_pos
        z = self.teacher.norms[0](x).flatten(0,1).double()
        torch.testing.assert_close(self.covs["0.qkv"],z.T@z/len(z))
        with self.assertRaises(ValueError):
            moments(self.teacher,[])
        self.assertTrue(all(not p._forward_pre_hooks for _,_,p in projections(self.teacher)))

    @torch.no_grad()
    def test_teacher_preservation_and_calibration_fallback(self):
        ref = self.teacher(self.src,self.y)
        base = self.fit("fixed")
        new = self.fit("auto")
        for i,name,p in projections(self.teacher):
            def loss(m):
                e = (p.matrix()-getattr(m.layers[i],name).matrix()).double()
                return ((e@self.covs[f"{i}.{name}"])*e).sum()
            self.assertLessEqual(loss(new),loss(base)+1e-8)
        self.assertTrue(torch.equal(self.teacher(self.src,self.y),ref))

    @torch.no_grad()
    def test_save_and_causal_cache(self):
        m = self.fit("select")
        z = m(self.src,self.y)
        torch.testing.assert_close(z,m.dense()(self.src,self.y),atol=2e-6,rtol=1e-5)
        data = io.BytesIO()
        m.save(data,"abcdefgh")
        data.seek(0)
        loaded,abc = HierarchyLM.load(data)
        self.assertEqual(abc,"abcdefgh")
        self.assertTrue(torch.equal(loaded(self.src,self.y),z))
        for net in [loaded,route_model(loaded,mode="salient",block=4).prepare()]:
            q = net.rotation()
            mem = net.encode(self.src,q)
            cache = ({},{})
            preds = torch.cat([net.decode(self.y[:,t:t+1],mem,q,cache,t)
                               for t in range(8)],dim=1)
            torch.testing.assert_close(net(self.src,self.y),preds,atol=2e-6,rtol=1e-5)

    @unittest.skipUnless(available(),"Apple Metal compiler unavailable")
    @torch.no_grad()
    def test_packed(self):
        m = self.fit("learned")
        p = PackedLM(m)
        x,y = self.src.to("mps"),self.y.to("mps")
        torch.testing.assert_close(p(x,y).cpu(),m(self.src,self.y),atol=3e-5,rtol=1e-4)
        torch.testing.assert_close(p.generate(x).cpu(),m.generate(self.src))
        with self.assertRaises(RuntimeError):
            p.train()
