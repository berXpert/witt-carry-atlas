# Audit 01 — An outside reading of Witt Carry Atlas

**Date:** 23 December 2026
**Audited revision:** [2b601637aff5cd1a9058403ebe41d9eea2968848](https://github.com/berXpert/witt-carry-atlas/commit/2b601637aff5cd1a9058403ebe41d9eea2968848)
**Status:** AI-assisted, bounded review; not specialist peer review or a fresh Lean kernel build.

- [Read the five-page paper (PDF)](Witt-Carry-Atlas-Audit.pdf)
- [LaTeX source](Witt-Carry-Atlas-Audit.tex)
- [Independent adversarial replay](independent-replay.cjs) and [recorded output](independent-results.txt)
- [Reproduction and limitations](REPRODUCE.md)
- [File checksums](SHA256SUMS)

Three readers, an adversarial tester and a final AI referee examined selected claims, under coordination by Vela. The independent adversarial sweep covered 647 short words across primes 2, 3 and 5 and a separate 8/7 path. No substantive contradiction was found in the sampled claims; the paper records missing/ambiguous scope conditions, stale status labels and remaining proof obligations.

The paper preserves the audit's original findings. Only the publication label was changed in the rendered report. Documentation fixes and two research reductions were subsequently merged in [8e60ae4](https://github.com/berXpert/witt-carry-atlas/commit/8e60ae4f29ff6ab5c71aaef06a0b7ea5d9bc5597); see the [live follow-up](../../audit-followup.md). No audit was rerun for publication.
