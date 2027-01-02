"""Independently rescore the archived Tiny Shakespeare checkpoints on CPU.

Run from rank-tree with .venv/bin/python -B examples/baselines.py.
The earlier rank-lm folder must contain its recorded metrics and local checkpoints.
This script performs no optimization. It reads the two splits with identical
non-overlapping labels and uses float64 log probabilities from float32 logits.
"""
import argparse
import ast
from dataclasses import asdict
from hashlib import sha256
import json
import math
from pathlib import Path
import platform
from statistics import mean, stdev

import torch
import wittcommon
import wittrank
from wittrank import Corpus, LanguageModel


ROOT = Path(__file__).resolve().parents[1]
PREVIOUS = ROOT.parent/"rank-lm"
if not PREVIOUS.is_dir():
    PREVIOUS = ROOT.parents[3] / "witt-vela-rank-lm/research/chapter20/rank-lm"
SEEDS = (35, 58, 81)
VARIANTS = ("dense", "dense64", "r8", "adaptive8", "budget8", "joint8", "jointFixed",
            "wideblocks", "recovered", "wide-dense", "wide-joint8")
SPLITS = ("valid", "test")


def check(condition, description):
    if not condition:
        raise ValueError(description)


def file_hash(path):
    return sha256(path.read_bytes()).hexdigest()


def references(results):
    logs = {}
    for line in (results/"wide.txt").read_text().splitlines():
        row = line.split()
        if line.startswith("seed "):
            seed = int(row[1])
        elif " Config(" in line:
            current = logs["wide-"+row[0], seed] = {"params": int(row[-1])}
        elif row and row[0] in SPLITS:
            current[row[0]] = ast.literal_eval(line[line.index("{"):])
    for line in (results/"tune.txt").read_text().splitlines()[1:]:
        seed, name, count, _, valid, test = line.split()
        if name == "projected":
            logs["recovered", int(seed)] = {
                "params": int(count), "valid": {"ppl": float(valid)},
                "test": {"ppl": float(test)}}
    for line in (results/"check.txt").read_text().splitlines():
        if line.startswith("recovered "):
            seed = int(line.split()[1])
            logs["recovered", seed]["test"] = ast.literal_eval(line[line.index("{"):])
    for name in VARIANTS:
        for seed in SEEDS:
            if (name, seed) not in logs:
                row = json.loads((results/f"{name}-{seed}.json").read_text())
                check((row["name"], row["seed"], row["steps"], row["batch"])
                      == (name, seed, 1200, 16), f"protocol mismatch {name}-{seed}")
                logs[name, seed] = row
    return logs


def windows(c, split):
    data = getattr(c, split)
    x, y, z = (torch.cat(t) for t in zip(*c.batches(split)))
    check(tuple(x.shape) == (1741, 32), "expected 1741 full windows")
    check(torch.equal(x.flatten(), data[:55712]), "encoder context misaligned")
    check(torch.equal(y.flatten(), data[31:55743]), "decoder input misaligned")
    check(torch.equal(z.flatten(), data[32:55744]), "target misaligned")
    return tuple(zip(x.split(64), y.split(64), z.split(64)))


def summarize(nll, correct, n):
    avg = nll / n
    return dict(n=n, nll=avg, bpc=avg/math.log(2), ppl=math.exp(avg), acc=correct/n)


def score(batches, predict):
    total, correct, n = 0., 0, 0
    for source, prefix, target in batches:
        logits = predict(source, prefix)
        logp = logits.double().log_softmax(dim=-1)
        total -= logp.gather(-1, target.unsqueeze(-1)).sum().item()
        correct += (logits.argmax(-1) == target).sum().item()
        n += target.numel()
    check(n == 55712, "evaluation length mismatch")
    return summarize(total, correct, n)


def simple_controls(c, batches):
    vocab = c.vocab
    seen = c.train.bincount(minlength=vocab)
    transitions = (vocab*c.train[:-1]+c.train[1:]).bincount(minlength=vocab**2)
    # No unknowns in this pinned corpus. Add 0.1 per bigram cell.
    counts = {"unigram": seen.double().log(),
              "bigram_add_0.1": (transitions.reshape(vocab,vocab).double()+.1).log()}
    out = {}
    for name, weights in counts.items():
        def predict(source, prefix):
            if weights.ndim == 1:
                return weights.expand(*prefix.shape, vocab)
            return weights[prefix]
        out[name] = {s: score(batches[s], predict) for s in SPLITS}
    return out


def sampling(c):
    """Fingerprints of the prior sampling protocol, reconstructed without training."""
    records = {}
    for label, steps, size, offset in (("main",1200,16,1000), ("wide",256,8,1000),
                                       ("additional_recovery",300,16,8000)):
        digests = {}
        for seed in SEEDS:
            rng = torch.Generator().manual_seed(seed+offset)
            h = sha256()
            for _ in range(steps):
                src, _, y = c.batch(size, rng)
                h.update(torch.cat((src,y),1).byte().numpy().tobytes())
            digests[seed] = h.hexdigest()
        records[label] = dict(steps=steps, batch=size, targets=steps*size*32,
                              generator_seed_offset=offset, windows_sha256=digests)
    return records


@torch.no_grad()
def evaluate(previous):
    torch.set_num_threads(1)
    c = Corpus(ROOT/"dist/shakespeare.txt")
    check(c.sha256 == file_hash(previous/"dist/shakespeare.txt"), "corpus bytes differ")
    check((len(c.train),len(c.valid),len(c.test),c.vocab) == (1003854,55770,55770,65),
          "unexpected split sizes")
    batches = {s: windows(c,s) for s in SPLITS}
    logs = references(previous/"results")
    out = dict(
        source="rank-lm b249d1df5fb11008b97d0c00c938408926daefe1",
        runtime=dict(torch=str(torch.__version__), wittrank=wittrank.__version__,
                     wittcommon=wittcommon.__version__, python=platform.python_version(),
                     machine=platform.machine(), torch_cpu_threads=1),
        corpus=dict(sha256=c.sha256, bytes=(ROOT/"dist/shakespeare.txt").stat().st_size,
                    vocab=c.vocab, train=len(c.train), valid=len(c.valid), test=len(c.test),
                    context=c.context, scored_per_split=55712,
                    target_sha256={s: sha256(getattr(c,s)[32:55744].byte().numpy().tobytes()
                                             ).hexdigest() for s in SPLITS}),
        pairing="Reconstructed source+target uint8 ID hashes from archived sampling protocol. "
                "Recovered uses main dense weights then the additional recovery stream.",
        sampling=sampling(c), controls=simple_controls(c,batches),
        tolerances=dict(nll=1e-6, bpc=2e-6, ppl=2e-5, acc=1e-12, n=0),
        seeds=SEEDS, checkpoints={}, means={})
    for name in VARIANTS:
        rows = out["checkpoints"][name] = {}
        for seed in SEEDS:
            label = f"{name}-{seed}"
            path = previous/"dist"/f"{label}.pt"
            ref = logs[name,seed]
            m, alphabet = LanguageModel.load(path)
            check(alphabet == c.alphabet and m.config.context == c.context, label)
            count = sum(p.numel() for p in m.parameters())
            check(count == ref["params"], "parameter count mismatch "+label)
            cfg = json.loads(json.dumps(asdict(m.config)))
            if "config" in ref:
                check(cfg == ref["config"] and ref["sha256"] == c.sha256, label)
            elif name == "recovered":
                check(cfg == logs["jointFixed",seed]["config"], label)
            else:
                small = logs[name.split("-")[1],seed]["config"]
                check(cfg["width"] == 768 and cfg["groups"] == small["groups"] and
                      cfg["rank"] == [8*r for r in (small["rank"] or [0]*5)], label)
            x, y = (b[:2] for b in batches["valid"][0][:2])
            baseline = m(x,y)
            old = m.to_wittcommon()(x,y)
            torch.testing.assert_close(baseline, old, atol=1e-4, rtol=1e-4)
            row = rows[seed] = dict(
                sha256=file_hash(path), params=count, config=cfg,
                sample_export_max_abs=float((baseline-old).abs().max()))
            for split in SPLITS:
                metrics = row[split] = score(batches[split], m)
                for key,value in ref[split].items():
                    check(abs(metrics[key] - value) <= out["tolerances"][key],
                          f"{label} {split} {key}: {metrics[key]} vs {value}")
            print(label, count, row["valid"]["ppl"], row["test"]["ppl"], flush=True)
        check(len({row["sha256"] for row in rows.values()}) == len(SEEDS), name)
        out["means"][name] = dict(params=rows[35]["params"])
        for split in SPLITS:
            averages = {k:mean(row[split][k] for row in rows.values())
                        for k in ("nll","bpc","ppl","acc")}
            averages["sample_sd_ppl"] = stdev(row[split]["ppl"] for row in rows.values())
            out["means"][name][split] = averages
    return out


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--previous",type=Path,default=PREVIOUS)
    cli.add_argument("--output",type=Path,default=ROOT/"results/baselines.json")
    args = cli.parse_args()
    result = evaluate(args.previous)
    args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
