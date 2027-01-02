"""Check split isolation, target coverage and decoder alignment without fetching text."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from examples.get_text import get_text
from wittrank.corpus import Corpus, SHA256

try:
    import torch
except ModuleNotFoundError:
    torch = None


TEXT = Path(__file__).resolve().parents[1] / "dist" / "shakespeare.txt"


class DownloadTests(unittest.TestCase):
    def test_mismatch_never_replaces_or_writes_bad_data(self):
        with TemporaryDirectory() as folder, patch("examples.get_text.urlopen") as fetch:
            path = Path(folder)/"tiny.txt"
            with self.assertRaises(FileNotFoundError):
                get_text(path)
            fetch.assert_not_called()
            fetch.return_value.__enter__.return_value.read.return_value = b"damaged"
            with self.assertRaises(ValueError):
                get_text(path, download=True)
            self.assertFalse(path.exists())
            path.write_bytes(b"keep this")
            with self.assertRaises(ValueError):
                get_text(path, download=True)
            self.assertEqual(path.read_bytes(), b"keep this")
            fetch.assert_called_once()


@unittest.skipUnless(torch, "requires PyTorch")
class CorpusTests(unittest.TestCase):
    def setUp(self):
        d = TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.path = Path(d.name)/"sample.txt"
        self.text = ("abcXYZ\n "*127)[:1001]
        self.path.write_text(self.text, encoding="utf-8")
        self.c = Corpus(self.path, context=7, expected_sha256=None)

    def test_boundaries_and_training_alphabet(self):
        c = self.c
        self.assertEqual(c.alphabet, "".join(sorted(set(self.text[:900]))))
        for seq, ref in ((c.train, self.text[:900]), (c.valid, self.text[900:950]),
                         (c.test, self.text[950:])):
            self.assertEqual("".join(c.alphabet[i] for i in seq.tolist()), ref)
        with self.assertRaises(ValueError):
            Corpus(self.path, context=7)
        self.path.write_text(self.text[:-1] + "!", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "absent from training"):
            Corpus(self.path, context=7, expected_sha256=None)

    def test_random_windows(self):
        c = self.c
        c.train = torch.arange(len(c.train))
        g = torch.Generator().manual_seed(35)
        x,y,t = c.batch(64, g)
        self.assertEqual(x.shape, (64,7))
        self.assertEqual(t.dtype, torch.long)
        self.assertEqual(t.device.type, "cpu")
        self.assertTrue(torch.equal(t, x+7))
        self.assertTrue(torch.equal(y, t-1))
        self.assertTrue(t.max() < len(c.train))
        self.assertFalse(torch.equal(x,c.batch(64,g)[0]))
        self.assertTrue(torch.equal(x,c.batch(64,torch.Generator().manual_seed(35))[0]))
        # Explicitly test both endpoints, including the last allowed start.
        with patch("torch.randint",return_value=torch.tensor([0,886])) as draw:
            x,_,t = c.batch(2,g)
            self.assertEqual(draw.call_args.args[0],887)
            self.assertEqual(int(x.min()),0)
            self.assertEqual(int(t.max()),899)

    def test_target_coverage(self):
        c = self.c
        c.valid = torch.arange(900,950)
        c.test = torch.arange(950,1001)
        for part, start in (("valid",900),("test",950)):
            batches = list(c.batches(part,size=4))
            self.assertEqual([len(x) for x,_,_ in batches],[4,2])
            x,y,t = (torch.cat(rows) for rows in zip(*batches))
            self.assertTrue(torch.equal(x+7,t))
            self.assertTrue(torch.equal(t-1,y))
            self.assertTrue(torch.equal(t.flatten(),torch.arange(start+7,start+49)))
            self.assertTrue(torch.equal(t,next(c.batches(part,size=8))[2]))
        for split in ("train","unknown"):
            with self.assertRaises(ValueError):
                list(c.batches(split))

    @unittest.skipUnless(TEXT.exists(),"download Tiny Shakespeare first")
    def test_reference_corpus(self):
        c = Corpus(TEXT)
        self.assertEqual(get_text(TEXT),(SHA256,1115394))
        self.assertEqual((c.vocab,len(c.train),len(c.valid),len(c.test)),(65,1003854,55770,55770))
        for split in ("valid","test"):
            windows = list(c.batches(split))
            self.assertEqual(len(windows),28)
            t = torch.cat([z for _,_,z in windows]).flatten()
            self.assertEqual(len(t),55712)
            self.assertTrue(torch.equal(t,getattr(c,split)[32:55744]))
