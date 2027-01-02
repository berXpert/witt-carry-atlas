"""Freeze the observed baseline digests and losses from the prior worktree."""
import argparse
from pathlib import Path
import json

import torch
from examples.trajectory import digest
from examples.model import reload_model
from examples.report import SEEDS,OLD


def archive(prev):
    rows = {}
    for s in SEEDS:
        old = json.loads((prev/"results"/f"large-fixed-{s}.json").read_text())
        m,_ = reload_model(prev/"dist"/f"large-fixed-{s}.pt")
        rows[s] = dict(initial=old["initial_sha256"],digest=digest(m),trace=old["train"]["trace"])
    Path("results/references.json").write_text(json.dumps(dict(commit=OLD,runs=rows),indent=2)+"\n")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("previous",type=Path)
    torch.set_num_threads(1)
    archive(cli.parse_args().previous)
