"""Optional train-only byte-pair vocabulary and reproducible language windows."""
from hashlib import sha256
import math
from operator import index

import torch


def train_tokenizer(text, *, vocab_size=1024):
    """Train an invertible ByteLevel BPE. Requires the optional tokenizers package."""
    from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers
    if not text or index(vocab_size)<256:
        raise ValueError("expected training text and at least 256 byte tokens")
    t = Tokenizer(models.BPE())
    t.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False,trim_offsets=False)
    t.decoder = decoders.ByteLevel()
    trainer = trainers.BpeTrainer(vocab_size=vocab_size,show_progress=False,
                                  initial_alphabet=pre_tokenizers.ByteLevel.alphabet())
    t.train_from_iterator([text],trainer=trainer)
    return t


class LanguageWindows:
    """The last span positions score consecutive targets in a two-span window.

    Byte counts require an unmodified ByteLevel alphabet with no special
    tokens or merge suffix. Validate exact round-trips on every split.
    """
    def __init__(self,text,*,span=64,vocab_size=1024):
        n = len(text)
        splits = (0,9*n//10,19*n//20,n)
        self.span = index(span)
        if self.span<1 or splits[1]==0:
            raise ValueError("positive span and nonempty training split required")
        t = train_tokenizer(text[:splits[1]],vocab_size=vocab_size)
        self.tokenizer = t
        self.vocab = t.get_vocab_size()
        self.byte_lengths = torch.tensor([len(t.id_to_token(i)) for i in range(self.vocab)])
        self.streams = {}
        self.metadata = {"tokenizer":sha256(t.to_str().encode()).hexdigest(),
                         "vocab":self.vocab,"span":self.span,"splits":{}}
        for name,left,right in zip(("train","valid","test"),splits,splits[1:]):
            original = text[left:right]
            ids = t.encode(original).ids
            if len(ids)<2*self.span:
                raise ValueError("split shorter than a complete example")
            if t.decode(ids)!=original:
                raise ValueError("tokenizer does not round-trip the input")
            tokens = torch.tensor(ids,dtype=torch.long)
            self.streams[name] = tokens
            nbytes = int(self.byte_lengths[tokens].sum())
            if nbytes!=len(original.encode()):
                raise ValueError("token lengths failed byte accounting")
            self.metadata["splits"][name] = dict(chars=len(original),tokens=len(ids),bytes=nbytes,
                                                  hash=sha256(tokens.numpy().tobytes()).hexdigest())

    def _rows(self,split,starts):
        words = self.streams[split][starts[:,None]+torch.arange(2*self.span)]
        return words[:,:-1].contiguous(),words[:,self.span:].contiguous()

    def batch(self,size,gen):
        if index(size)<1:
            raise ValueError("expected a positive batch size")
        starts = torch.randint(len(self.streams["train"])-2*self.span+1,(size,),generator=gen)
        return self._rows("train",starts)

    def batches(self,split,size=8):
        if split not in ("valid","test") or index(size)<1:
            raise ValueError("choose an evaluation split and positive batch size")
        starts = torch.arange(0,len(self.streams[split])-2*self.span+1,self.span)
        for block in starts.split(size):
            yield self._rows(split,block)


def language_metrics(nats,targets,nbytes):
    """Cross entropy per token and transmitted bits per scored source byte."""
    if not math.isfinite(nats) or nats<0 or index(targets)<1 or index(nbytes)<1:
        raise ValueError("expected finite loss and positive counts")
    return dict(nats=nats,tokens=targets,bytes=nbytes,ppl=math.exp(nats/targets),
                bpb=nats/(nbytes*math.log(2)))
