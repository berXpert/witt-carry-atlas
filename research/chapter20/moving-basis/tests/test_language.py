"""Finite checks on language windows, split isolation and bits per byte."""
from importlib.util import find_spec
import math
import unittest
import torch

from wittmove.language import LanguageWindows,language_metrics,train_tokenizer


class Metrics(unittest.TestCase):
    def test_weight_by_bytes(self):
        result = language_metrics(8*math.log(2.),4,8)
        self.assertAlmostEqual(result["ppl"],4.)
        self.assertAlmostEqual(result["bpb"],1.)
        for values in ((float("nan"),2,10),(-1.,1,2),(0.,0,5),(0.,1,-2)):
            with self.assertRaises(ValueError):
                language_metrics(*values)


@unittest.skipUnless(find_spec("tokenizers"),"optional tokenizers package")
class Windows(unittest.TestCase):
    def setUp(self):
        self.train = "the quick brown fox "*450
        self.valid = "Zürǐch! 🏠 "*50
        self.test = "To bed!?! "*50
        assert (len(self.train),len(self.valid),len(self.test))==(9000,500,500)
        self.c = LanguageWindows(self.train+self.valid+self.test,span=5,vocab_size=270)

    def test_train_only(self):
        other = LanguageWindows(self.train+"x"*1000,span=5,vocab_size=270)
        self.assertEqual(self.c.metadata["tokenizer"],other.metadata["tokenizer"])
        self.assertTrue(torch.equal(self.c.streams["train"],other.streams["train"]))
        for key,text in (("train",self.train),("valid",self.valid),("test",self.test)):
            ids = self.c.streams[key]
            self.assertEqual(self.c.tokenizer.decode(ids.tolist()),text)
            self.assertEqual(int(self.c.byte_lengths[ids].sum()),len(text.encode()))

    def test_batches(self):
        g = torch.Generator().manual_seed(35)
        x,t = self.c.batch(8,g)
        self.assertEqual(x.shape,(8,9))
        self.assertTrue(torch.equal(x[:,5:],t[:,:-1]))
        self.assertTrue(torch.equal(x,self.c.batch(8,g.manual_seed(35))[0]))
        for split in ("test","valid"):
            tokens = self.c.streams[split]
            targets = torch.cat([t.flatten() for _,t in self.c.batches(split,size=7)])
            self.assertTrue(torch.equal(targets,tokens[5:len(tokens)//5*5]))

    def test_reject_invalid(self):
        for size in (255,0):
            with self.assertRaises(ValueError):
                train_tokenizer(self.train,vocab_size=size)
        with self.assertRaises(ValueError):
            LanguageWindows("too short",span=10)
        with self.assertRaises(ValueError):
            self.c.batch(0,torch.Generator())
        with self.assertRaises(ValueError):
            list(self.c.batches("train"))
