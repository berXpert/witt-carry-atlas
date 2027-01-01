"""Where do the learned low-rank paths matter? Remove them without retraining."""
import copy

import torch
from wittrank import LanguageModel,Projection
from wittrank.corpus import Corpus
from examples.train import evaluate


@torch.no_grad()
def remove(model,modules,keep_local=False):
    """Zero selected corrections, optionally absorbing their diagonal tiles first."""
    m = copy.deepcopy(model)
    for i in modules:
        for p in m.layers[i].modules():
            if not isinstance(p,Projection) or not p.r:
                continue
            if keep_local:
                c = (p.up@p.down).reshape(p.parts,p.g,p.bo,p.g,p.bi)
                for j in range(p.g):
                    p.blocks[j] += c[:,j,:,j,:]
            p.up.zero_()
    return m.prepare()


@torch.no_grad()
def check():
    torch.set_num_threads(1)
    c = Corpus()
    print("PPL without retraining, same 55,712 test labels")
    print("variant seed intact no_cross_block_correction no_correction no_attention_correction "
          "no_ff_correction no_decoder_self_correction no_decoder_ff_correction shifted_source")
    for variant in ("r8","joint8"):
        for seed in (35,58,81):
            m,_ = LanguageModel.load(f"dist/{variant}-{seed}.pt")
            numbers = [evaluate(m,c,"test")["ppl"]]
            for modules,keep in [(range(5),True),(range(5),False),([0,2,3],False),
                                 ([1,4],False),([2],False),([4],False)]:
                a = remove(m,modules,keep)
                numbers.append(evaluate(a,c,"test")["ppl"])
            # Keep decoder inputs fixed. Rotate the preceding text within a batch.
            total = num = 0
            for src,ids,y in c.batches("test"):
                scores = m(src.roll(1,0),ids)
                total += torch.nn.functional.cross_entropy(
                    scores.flatten(0,1),y.flatten(),reduction="sum").item()
                num += y.numel()
            numbers.append(float(torch.tensor(total/num).exp()))
            print(variant,seed,*(f"{x:.5f}" for x in numbers),flush=True)


if __name__=="__main__":
    check()
