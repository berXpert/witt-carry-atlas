"""Verify logged validation choices, checkpoints and dense equivalence."""
import json
from pathlib import Path
from statistics import mean,stdev

import torch

from wittrank import Corpus,LanguageModel,calibrate
from examples.train import VARIANTS,configuration,evaluate


@torch.no_grad()
def run():
    if not __debug__:
        raise RuntimeError("keep assertions enabled")
    torch.set_num_threads(1)
    c = Corpus()
    data = {v:[] for v in VARIANTS}
    batch = next(c.batches("test",8))[:2]
    err = 0.
    for seed in (35,58,81):
        layout = json.loads(Path(f"results/allocation-{seed}.json").read_text())
        dense,_ = LanguageModel.load(f"dist/dense-{seed}.pt")
        info = calibrate(dense,c)
        assert info.groups == tuple(layout["groups"])
        for measured,saved in zip(info.penalties,layout["penalties"]):
            assert all(abs(v-saved[str(g)])<1e-6 for g,v in measured.items())
        assert info.ranks == (0,0,20,0,20)
        print("validation",seed,info.groups,info.ranks)
        for v in VARIANTS:
            name = f"{v}-{seed}"
            row = json.loads(Path(f"results/{name}.json").read_text())
            m,alphabet = LanguageModel.load(f"dist/{name}.pt")
            params = sum(p.numel() for p in m.parameters())
            assert params==row["params"] and alphabet==c.alphabet and row["sha256"]==c.sha256
            assert row["steps"]==1200 and row["batch"]==16
            cfg = configuration(v,layout["groups"] if v.startswith("adaptive") else layout)
            assert cfg==m.config
            result = evaluate(m,c,"test")
            assert result["n"] == 55712 and abs(result["nll"]-row["test"]["nll"])<1e-6
            ref,y = m(*batch),m.dense()(*batch)
            torch.testing.assert_close(ref,y,rtol=1e-4,atol=1e-4)
            err = max(err,float((ref-y).abs().max()))
            data[v].append(row)
        m,_ = LanguageModel.load(f"dist/recovered-{seed}.pt")
        print("recovered",seed,evaluate(m,c,"test"))
    print("48 checkpoints passed, largest absolute logit difference in export sample",err)
    print("name params valid_ppl test_ppl sample_sd bpc percent_correct test_by_seed")
    for v,rows in data.items():
        p = [r["test"]["ppl"] for r in rows]
        metrics = [mean(r["valid"]["ppl"] for r in rows),mean(p),stdev(p),
                   mean(r["test"]["bpc"] for r in rows),100*mean(r["test"]["acc"] for r in rows)]
        print(v,rows[0]["params"],*(f"{x:.5f}" for x in metrics+p))


if __name__=="__main__":
    run()
