"""Summarize the two saved activation-only projection studies."""
import json
from pathlib import Path
from statistics import mean,median


def report():
    folder = Path(__file__).resolve().parents[1]/"results"
    for prefix in ("observe","observe-equal"):
        rows = [json.loads((folder/f"{prefix}-{seed}.json").read_text()) for seed in (35,58,81)]
        print(prefix,"mean validation / test PPL, bytes, CPU ms at batch 1 / batch 16 / generate 32")
        for name in rows[0]["scores"]:
            scores = [r["scores"][name] for r in rows]
            print(name,*(round(mean(s[k]["ppl"] for s in scores),5) for k in ("valid","test")),
                  [s["bytes"] for s in scores],
                  *(round(median(median(r["timing_ms"][name][k]) for r in rows),4)
                    for k in ("batch1","batch16","generate32")))
        print("median fit and search times",
              *(round(median(r["meta"][k] for r in rows),4) for k in ("fit_seconds","search_seconds")))
        for method in rows[0]["meta"]["diagnostics"]:
            d = [r["meta"]["diagnostics"][method] for r in rows]
            print(method,"KL",mean(x["kl"] for x in d),
                  "mean logit error",mean(x["logits_relative"] for x in d))
            if method=="sensitive":
                print(*[x["ranks"] for x in d])
        if prefix=="observe":
            print("previous tree before",mean(r["scores"]["prior_tree"]["before"] for r in rows))
        else:
            print("equal before",mean(r["before"]["test"]["ppl"] for r in rows))


if __name__=="__main__":
    report()
