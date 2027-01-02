"""Prepare the three official WikiText-2 raw splits with a train-only BPE."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import torch
from wittmove.language import LanguageWindows

ROOT = Path("dist/long")
REV = "b08601e04326c79dfdd32d625aee71d232d685c3"
SUMS = {
    "train":"e83889baabc497075506f91975be5fac0d45c5290b6b20582c8cd1e853d0c9f7",
    "validation":"204929b7ff9d6184953f867dedb860e40aa69c078fc1e54b3baaa8fb28511c4c",
    "test":"5f1bea067869d04849c0f975a2b29c4ff47d867f484f5010ea5e861eab246d91",
}
N = 512
SIZE = 1024
SPAN = 64


def prepare(download=False):
    import pyarrow.parquet as pq
    import tokenizers
    from tokenizers import Tokenizer,decoders,models,pre_tokenizers,trainers
    ROOT.mkdir(exist_ok=True)
    t = Tokenizer(models.BPE())
    t.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False,trim_offsets=False)
    t.decoder = decoders.ByteLevel()
    trainer = trainers.BpeTrainer(vocab_size=SIZE,show_progress=False,
                                   initial_alphabet=pre_tokenizers.ByteLevel.alphabet())
    info = dict(revision=REV,tokenizers=tokenizers.__version__,vocab=SIZE,span=SPAN,
                eval_windows=N,splits={})
    streams = {}
    for name,expected in SUMS.items():
        path = ROOT/f"{name}.parquet"
        if download and not path.exists():
            from urllib.request import urlopen
            url = f"https://huggingface.co/datasets/Salesforce/wikitext/resolve/{REV}/wikitext-2-raw-v1/{name}-00000-of-00001.parquet"
            with urlopen(url,timeout=60) as response:
                raw = response.read()
            if sha256(raw).hexdigest()!=expected:
                raise ValueError("unexpected parquet digest")
            path.write_bytes(raw)
        assert sha256(path.read_bytes()).hexdigest()==expected
        rows = pq.read_table(path,columns=["text"])["text"].to_pylist()
        if name=="train":
            t.train_from_iterator(rows,trainer=trainer)
            assert t.get_vocab_size()==SIZE
            lengths = torch.tensor([len(t.id_to_token(i)) for i in range(SIZE)])
            info["tokenizer"] = sha256(t.to_str().encode()).hexdigest()
            t.save(str(ROOT/"vocab.json"),pretty=False)
        ids = []
        for text in rows:
            tokens = t.encode(text).ids
            assert t.decode(tokens)==text
            ids.extend(tokens)
        key = "valid" if name=="validation" else name
        stream = streams[key] = torch.tensor(ids,dtype=torch.long)
        nbytes = sum(len(x.encode()) for x in rows)
        assert lengths[stream].sum().item()==nbytes
        info["splits"][key] = dict(rows=len(rows),tokens=len(ids),bytes=nbytes,source=expected,
                                    digest=sha256(stream.numpy().tobytes()).hexdigest())
        print(key,info["splits"][key],flush=True)
    torch.save(dict(lengths=lengths,streams=streams,metadata=info),ROOT/"data.pt")
    Path("results/long-data.json").write_text(json.dumps(info,indent=2)+"\n")


class LongCorpus(LanguageWindows):
    def __init__(self):
        obj = torch.load(ROOT/"data.pt",weights_only=True)
        self.streams = obj["streams"]
        self.byte_lengths = obj["lengths"]
        self.metadata = obj["metadata"]
        self.span,self.vocab = SPAN,SIZE

    def starts(self,split):
        if split not in ("valid","test"):
            raise ValueError("require a held-out split")
        n = len(self.streams[split])//SPAN-1
        if n<N:
            raise ValueError("not enough evaluation windows")
        return (torch.arange(N)*(n-1)//(N-1))*SPAN

    def batches(self,split,size=8):
        for starts in self.starts(split).split(size):
            yield self._rows(split,starts)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--download",action="store_true")
    torch.set_num_threads(1)
    prepare(cli.parse_args().download)
