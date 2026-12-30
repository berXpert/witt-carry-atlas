"""Read a published Atlas index; propose bounded, reproducible scout candidates.

This program only writes a local queue artifact. No AI calls, proof claims,
checkout changes, publication, or automatic merges.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import date, datetime, timezone
import hashlib
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import unicodedata

REPO = "berXpert/witt-carry-atlas"
SCHEMA = 1
LEDGER = "research/knowledge/scouts/ledger.json"
RECORDS = "research/knowledge/scouts/records/"
QUESTION_FILES = ("research/OPEN-QUESTIONS.md", "OPEN-QUESTIONS.md")
MAX_CANDIDATES = 24
MAX_PER_PROBLEM = 2
RECENT_RECEIPTS = 12
SHA = re.compile(r"[0-9a-f]{40}\Z")
DIGEST = re.compile(r"[0-9a-f]{64}\Z")
LINK = re.compile(r"\[([^\]\n]+)\]\(([^\s)]+)\)")
WORDS = re.compile(r"[a-z][a-z0-9]+")
STOP = set("""
the and that this from with into onto after before above below which what why
how when where whether whose does could would should have been being are for
not all every some both any two three one four five six seven eight nine
each only same more less first second third other than then them their they
these there here next prior earlier newer still remains remain prove proof
proofs theorem theorems lemma lemmas independently independent replay review
research result results verify verified check checks checked computation
compute calculation calculations source method example examples explicit
exact already chapter chapters atlas witt carry carries word words using
use used test tests tested lead leading finite general possible sufficient
necessary target original through across level levels length lengths case
cases question questions open read reads file files record records path
paths scope issue markdown lean status table tables code README github git
together derive derived deriving derivation explain explains explanation
common ever exclude excluded excluding inclusion including include included
well work working roadmap freeze always attain attained attaining enough
could valid invalid already actual stronger weaker sufficient sufficiently
suffice require required necessary effectively likely possible possibility
remaining separately separate similarly compare comparison improve
improvement alternative specific precise identify identifying predict
prediction predictions determine determining recover recovering
reported bounded unbounded arbitrary full complete current recent

""".casefold().split())
# Narrow pilot deliberately addresses abstract Witt carry, coding and
# Frobenius questions. Other Atlas areas need an explicit scope expansion.
TOPIC = re.compile(r"^research/(chapter(?:15|16|17|18|19)|frobenius)/")
OUT_OF_SCOPE = re.compile(
    r"\b(?:integer[- ]factor(?:ing|ization)|factoring|cryptographic|mersenne|"
    r"rsa|password|exploit)\b", re.I
)
STATES = {"finding", "negative", "refuted", "superseded", "reviewed"}
# Domain terms are transparent retrieval features, not an ontology or a
# claim that two passages share a mathematical implication.
DOMAIN = set("""
active inactive digit ternary binary sibling prefix suffix pivot reading
erasure loss distance protection redundancy parity code decoder encoder
measure measurement probe context checksum linear quadratic cubic quartic
matrix rank scalar tensor product multiplication depth coefficient polynomial
kernel dimension space subspace plane basis support balanced vector
projection orientation cancellation contact symmetry sign descent transition
zero order ratio residue trace frobenius hahn newton artin schreier
operator conjugacy lift extension field orbit derivative differential
cartier transport functional finite inequality boundary
""".split())
EVIDENCE_EXCLUDED = {"roadmap.md", "freeze.md", "open-questions.md", "handoff.md"}



def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def hash_bytes(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True,
                       separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def is_sha(value):
    return isinstance(value, str) and bool(SHA.fullmatch(value))


def path_ok(value):
    return (isinstance(value, str) and bool(value) and ":" not in value
            and "\\" not in value and "\x00" not in value
            and all(part not in {"", ".", ".."} for part in value.split("/")))


def topic(path):
    match = TOPIC.match(path)
    return match[1] if match else None


def text_lines(data):
    lines = data.decode("utf-8").split("\n")
    if lines[-1:] == [""]:
        lines.pop()
    return [line.removesuffix("\r") for line in lines]


def normalize(text):
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())


def tokens(text):
    # Deliberately transparent lexical retrieval, not semantic inference.
    out = set()
    for word in WORDS.findall(normalize(text)):
        if len(word) < 4 or word in STOP or len(word) > 80:
            continue
        if word in {"indices", "matrices"}:
            word = {"indices":"index", "matrices":"matrix"}[word]
        elif len(word) > 5 and word.endswith("ies"):
            word = word[:-3] + "y"
        elif len(word) > 5 and word.endswith(("xes", "ches", "shes", "sses")):
            word = word[:-2]
        elif len(word) > 5 and word.endswith("s") and not word.endswith(("ss", "us", "is")):
            word = word[:-1]
        if word not in STOP:
            out.add(word)
    return out


def plain(text):
    return LINK.sub(r"\1", text)


def tree(repo, commit):
    result = {}
    for row in git(repo, "ls-tree", "-r", "-z", commit).split(b"\0"):
        if not row:
            continue
        header, path = row.split(b"\t", 1)
        mode, kind, oid = header.decode("ascii").split()
        path = path.decode("utf-8")
        require(path_ok(path) and is_sha(oid) and path not in result,
                f"invalid tree entry: {path}")
        result[path] = (oid, mode, kind)
    return result


def blob(repo, commit, path):
    require(is_sha(commit) and path_ok(path), "unsafe Git locator")
    return git(repo, "show", f"{commit}:{path}")


def oid_for(repo, commit, path):
    require(is_sha(commit) and path_ok(path), "unsafe Git locator")
    oid = git(repo, "rev-parse", "--verify", f"{commit}:{path}").decode().strip()
    require(is_sha(oid), f"invalid object ID: {path}")
    return oid


def url(source, path, first=None, last=None):
    base = f"https://github.com/{REPO}/blob/{source}/{path}"
    return base + (f"#L{first}-L{last}" if first is not None else "")


class Index:
    def __init__(self, repo, source, publication):
        self.repo, self.source, self.publication = repo, source, publication
        require(is_sha(source) and is_sha(publication), "expected immutable commit SHAs")
        self.raw_manifest = blob(repo, publication, "manifest.json")
        self.manifest = m = json.loads(self.raw_manifest)
        require(m.get("schema") == 1 and m.get("source") == REPO,
                "unknown index schema or repository")
        require(m.get("sha") == source, "stale or unrelated index publication")
        self.source_date = datetime.fromisoformat(
            m["date"].replace("Z", "+00:00")).astimezone(timezone.utc).date()
        self.tree = tree(repo, source)
        self.files = {}
        for f in m["files"]:
            path = f["path"]
            require(path not in self.files and path in self.tree and
                    self.tree[path][0] == f["sha"], f"manifest tree mismatch: {path}")
            require(isinstance(f["lines"], int) and f["lines"] >= 0,
                    f"invalid line metadata: {path}")
            self.files[path] = f
        require(set(self.files) == set(self.tree), "incomplete manifest inventory")
        self.descriptors = {}
        for group, prefix in (("catalogs", "catalog/"), ("shards", "shards/")):
            for item in m[group]:
                path = item["path"]
                require(path_ok(path) and path.startswith(prefix) and
                        path not in self.descriptors and
                        isinstance(item["bytes"], int) and 0 < item["bytes"] <= 1500000 and
                        isinstance(item["count"], int) and item["count"] >= 0 and
                        DIGEST.fullmatch(item["sha256"]), "invalid shard descriptor")
                self.descriptors[path] = item
        self.receipts = m["receipts"]
        require(bool(self.receipts), "missing receipt history")
        seen = set()
        for i, r in enumerate(self.receipts):
            sha = r["sha"]
            require(is_sha(sha) and sha not in seen and
                    r["path"] == f"receipts/{sha}.json" and
                    r["kind"] == ("bootstrap" if i == 0 else "commit"),
                    "invalid receipt identity")
            if i:
                require(r["parent"] == self.receipts[i-1]["sha"],
                        "receipt lineage gap")
            seen.add(sha)
        require(self.receipts[-1]["sha"] == source,
                "receipt head differs from source")
        ancestry = git(repo, "rev-list", "--first-parent", source).decode().splitlines()
        require(list(reversed(ancestry[:len(self.receipts)])) ==
                [r["sha"] for r in self.receipts], "receipts not first-parent history")
        self.ancestry = set(ancestry)
        self.shard_cache = {}
        self.source_cache = {}

    def source_lines(self, path):
        require(path in self.files and self.files[path]["kind"] != "Inventory",
                f"not an indexed source: {path}")
        if path not in self.source_cache:
            data = blob(self.repo, self.source, path)
            lines = text_lines(data)
            require(len(lines) == self.files[path]["lines"],
                    f"source line count mismatch: {path}")
            self.source_cache[path] = lines
        return self.source_cache[path]

    def load_shard(self, path, field):
        desc = self.descriptors[path]
        data = blob(self.repo, self.publication, path)
        require(len(data) == desc["bytes"] and hash_bytes(data) == desc["sha256"],
                f"shard integrity failure: {path}")
        value = json.loads(data)
        require(value["schema"] == 1 and value["sha"] == self.source and
                len(value[field]) == desc["count"], f"shard identity/count failure: {path}")
        return value[field]

    def loc(self, row):
        path, first, last = row["path"], row["first"], row["last"]
        require(path in self.files and self.files[path]["kind"] != "Inventory" and
                isinstance(first, int) and isinstance(last, int) and
                1 <= first <= last <= self.files[path]["lines"],
                f"invalid passage locator: {path}:{first}-{last}")
        return path, first, last

    def load_catalog(self):
        rows, seen = [], set()
        for desc in self.manifest["catalogs"]:
            for row in self.load_shard(desc["path"], "entries"):
                loc = self.loc(row)
                require(loc not in seen and row["shard"] in self.descriptors and
                        row["shard"].startswith("shards/") and
                        row["shard"] in self.files[row["path"]]["shards"] and
                        isinstance(row["keywords"], list) and len(row["keywords"]) <= 48,
                        f"bad catalog locator: {loc}")
                seen.add(loc)
                rows.append(row)
        require(len(rows) == self.manifest["chunks"], "catalog coverage mismatch")
        return rows

    def passage(self, row):
        key = self.loc(row)
        path, first, last = key
        shard = row["shard"]
        if shard not in self.shard_cache:
            entries = {}
            for c in self.load_shard(shard, "chunks"):
                k = self.loc(c)
                require(k not in entries, "duplicate passage")
                entries[k] = c
            self.shard_cache[shard] = entries
        require(key in self.shard_cache[shard], "catalog has no actual passage")
        passage = self.shard_cache[shard][key]
        exact = "\n".join(self.source_lines(path)[first-1:last])
        require(passage["content"] == exact and passage["title"] == row["title"] and
                passage["names"] == row["names"], f"passage disagrees with source: {key}")
        return self.citation(path, first, last, exact, passage["title"])

    def citation(self, path, first, last, text, title=None):
        return {
            "path": path, "first": first, "last": last, "text": text,
            "title": title or self.files[path]["title"],
            "blobSha": self.files[path]["sha"],
            "textSha256": hash_bytes(text.encode("utf-8")),
            "url": url(self.source, path, first, last),
        }

    def recent(self):
        recent = [r for r in self.receipts if r["kind"] == "commit"][-RECENT_RECEIPTS:]
        changed = {}
        for i, summary in enumerate(recent, 1):
            detail = json.loads(blob(self.repo, self.publication, summary["path"]))
            fields = ("sha", "parent", "date", "subject", "kind", "counts", "changedCount")
            # Some schema-1 receipts include additional fields; don't accept
            # a mismatch in any shared summary values.
            for field in fields:
                if field in summary:
                    require(detail.get(field) == summary[field],
                            f"receipt summary mismatch: {field}")
            changes = detail["changes"]
            require(isinstance(changes, list) and len(changes) == summary["changedCount"],
                    "receipt count mismatch")
            counts = Counter()
            for c in changes:
                name, status = c["path"], c["status"]
                require(path_ok(name) and status in
                        {"added", "modified", "renamed", "deleted", "other"},
                        "invalid receipt change")
                counts[status] += 1
                if status == "deleted":
                    changed.pop(name, None)
                else:
                    if status == "renamed":
                        require(path_ok(c.get("oldPath")), "invalid rename source")
                        changed.pop(c["oldPath"], None)
                    changed[name] = (i, summary["sha"])
            require(all(counts[k] == v for k, v in detail["counts"].items()),
                    "receipt status totals mismatch")
        return changed, recent


def ledger(index):
    value = (json.loads(blob(index.repo, index.source, LEDGER))
             if LEDGER in index.files else {"schema": 1, "records": [], "holds": []})
    require(value.get("schema") == 1 and isinstance(value.get("records"), list)
            and isinstance(value.get("holds", []), list), "invalid scout ledger schema")
    records = list(value["records"])
    # Independent append-only record files avoid merge conflicts between
    # unrelated candidate draft PRs. Base ledger is for seeds and manual holds.
    for path in sorted(index.tree):
        if not path.startswith(RECORDS) or not path.endswith(".json"):
            continue
        filename = path[len(RECORDS):]
        require("/" not in filename and index.tree[path][1] in ("100644", "100755"),
                f"invalid individual scout record path: {path}")
        record = json.loads(blob(index.repo, index.source, path))
        require(isinstance(record, dict) and record.get("id") == filename[:-5],
                f"scout record filename must match record ID: {path}")
        records.append(record)
    seen, suppressed_pairs, suppressed_ids = set(), set(), set()
    for r in records:
        ident, state, revision = r["id"], r["status"], r["sourceSha"]
        require(isinstance(ident, str) and ident and ident not in seen and
                state in STATES and revision in index.ancestry and is_sha(revision),
                "invalid/duplicate ledger record or non-main source")
        seen.add(ident)
        require(path_ok(r["reportPath"]) and r["reportPath"] in index.tree and
                index.tree[r["reportPath"]][2] == "blob" and
                isinstance(r["summary"], str) and bool(r["summary"].strip()),
                "ledger report or summary missing")
        ev = r["evidencePath"]
        targets = [r["problemPath"]] + r.get("relatedProblemPaths", [])
        require(all(path_ok(p) for p in [ev, *targets]), "invalid ledger path")
        evidence_oid = oid_for(index.repo, revision, ev)
        for p in targets:
            problem_oid = oid_for(index.repo, revision, p)
            suppressed_pairs.add((p, problem_oid, ev, evidence_oid))
        if r.get("candidateId"):
            cid = r["candidateId"]
            require(isinstance(cid, str) and DIGEST.fullmatch(cid),
                    "invalid ledger candidate ID")
            suppressed_ids.add(cid)
    holds = []
    for h in value.get("holds", []):
        prefix = h["pathPrefix"].rstrip("/")
        require(path_ok(prefix) and isinstance(h["reason"], str) and h["reason"].strip(),
                "invalid hold")
        until = date.fromisoformat(h["until"]) if h.get("until") else None
        if not until or index.source_date <= until:
            holds.append({"pathPrefix": prefix, "reason": h["reason"],
                          **({"until": until.isoformat()} if until else {})})
    return records, suppressed_pairs, suppressed_ids, holds


def question_blocks(lines):
    """Retain explicit question paragraphs and list items with exact lines."""
    first, block = None, []
    for i, line in enumerate(lines, 1):
        starts = not line.strip() or line.startswith("#") or re.match(r"^\s*(?:[-*+] |\d+\. )", line)
        if starts and block:
            yield first, i-1, "\n".join(block)
            first, block = None, []
        if line.strip() and not line.startswith("#"):
            if first is None:
                first = i
            block.append(line)
    if block:
        yield first, len(lines), "\n".join(block)


def held(path, holds):
    return any(path == h["pathPrefix"] or path.startswith(h["pathPrefix"] + "/")
               for h in holds)


def questions(index, holds):
    found, seen = [], set()
    for registry in QUESTION_FILES:
        if registry not in index.files:
            continue
        for first, last, text in question_blocks(index.source_lines(registry)):
            clean = plain(text)
            if "?" not in clean or len(text) > 6000 or OUT_OF_SCOPE.search(clean):
                continue
            targets = []
            context = {}
            segments = re.split(r"(?<=[?!.])\s+", text)
            for i, segment in enumerate(segments):
                for _, href in LINK.findall(segment):
                    context[href] = plain(segment + (
                        " " + segments[i+1]
                        if "?" not in segment and i+1 < len(segments)
                        and "?" in segments[i+1] else ""))
            target_context = {}
            for _, href in LINK.findall(text):
                rel = href.split("#", 1)[0]
                if not rel or ":" in rel or rel.startswith("/"):
                    continue
                p = posixpath.normpath(posixpath.join(posixpath.dirname(registry), rel))
                if path_ok(p) and topic(p) and p in index.files and index.files[p]["kind"] != "Inventory":
                    if p not in targets:
                        targets.append(p)
                    target_context.setdefault(p, []).append(context.get(href, clean))
            # Every eligible target named in the explicit question is retained.
            # For long multi-question paragraphs, cap the links to avoid noise.
            for p in targets[:4]:
                if held(p, holds):
                    continue
                ident = (p, normalize(clean))
                if ident in seen:
                    continue
                seen.add(ident)
                terms = tokens(" ".join(target_context[p])) | tokens(index.files[p]["title"])
                if len(terms) >= 2:
                    found.append((p, index.citation(registry, first, last, text),
                                  terms, set(targets)))
    return found


def read_previous(index, previous):
    if not previous:
        return set()
    require(is_sha(previous), "invalid previous publication SHA")
    old = json.loads(blob(index.repo, previous, "queue.json"))
    require(old.get("schema") == SCHEMA and old.get("repository") == REPO and
            old.get("sourceSha") in index.ancestry and
            is_sha(old.get("indexPublicationSha")),
            "previous queue diverged from source main")
    return {(c["problem"]["path"], c["evidence"]["path"])
            for c in old["candidates"]}


def build(repo, source, publication, previous=None):
    index = Index(repo, source, publication)
    records, suppressed_pairs, suppressed_ids, holds = ledger(index)
    recent, receipts = index.recent()
    previous_pairs = read_previous(index, previous)
    qrows = questions(index, holds)
    catalog = index.load_catalog()
    entries = []
    df = Counter()
    for row in catalog:
        p = row["path"]
        t = topic(p)
        if (not t or p in QUESTION_FILES or held(p, holds)
                or PurePosixPath(p).name.casefold() in EVIDENCE_EXCLUDED
                or OUT_OF_SCOPE.search(row["excerpt"])):
            continue
        terms = tokens(" ".join(row["keywords"]) + " " + row["title"] + " " +
                       row["excerpt"] + " " + " ".join(row["names"]))
        if len(terms) < 2:
            continue
        entries.append((row, t, terms))
        df.update(terms)
    n = len(entries)
    # Integer rarity score: frequent words cannot dominate a discriminating match.
    weight = {term: max(1, 1000*n // (n + 24*count)) for term, count in df.items()}
    proposed = []
    for target, question, qterms, linked in qrows:
        scores = []
        target_recent = recent.get(target)
        for row, group, eterms in entries:
            path = row["path"]
            if group == topic(target) or path in linked:
                continue
            evidence_recent = recent.get(path)
            if receipts and not (target_recent or evidence_recent or
                                 (target, path) in previous_pairs):
                continue
            pair = (target, index.files[target]["sha"], path, index.files[path]["sha"])
            if pair in suppressed_pairs:
                continue
            shared = qterms & eterms
            if len(shared) < 2 or len(shared & DOMAIN) < 2:
                continue
            discriminating = sum(df[s] <= max(3, n//3) for s in shared)
            if not discriminating:
                continue
            # Sum top five lexical signals only, to avoid rewarding verbose questions.
            base_score = sum(sorted((weight[s] + (200 if s in DOMAIN else 0)
                                     for s in shared), reverse=True)[:5])
            recency = max((target_recent or (0, None))[0], (evidence_recent or (0, None))[0])
            priority = base_score + 20*recency
            scores.append((priority, tuple(sorted(shared, key=lambda s: (s not in DOMAIN, -weight[s], s))),
                           row))
        scores.sort(key=lambda x: (-x[0], x[2]["path"], x[2]["first"], x[2]["last"]))
        # Cheap catalog ranking first; materialize exact, verified passages
        # only as the final queue is selected. This bounds lazy Git reads.
        seen_docs = set()
        for priority, terms, row in scores:
            path = row["path"]
            if path in seen_docs:
                continue
            seen_docs.add(path)
            proposed.append((priority, terms, target, question, row))
            if len(seen_docs) >= 8:
                break
    proposed.sort(key=lambda x: (-x[0], x[2], x[4]["path"], x[4]["first"],
                                 x[3]["path"], x[3]["first"]))
    chosen, problems, evidences, pairs_seen = [], Counter(), Counter(), set()
    for priority, terms, target, question, row in proposed:
        path = row["path"]
        if (target, path) in pairs_seen or problems[target] >= MAX_PER_PROBLEM or evidences[path] >= 2:
            continue
        evidence = index.passage(row)
        if OUT_OF_SCOPE.search(evidence["text"]):
            continue
        cid = hash_bytes(json_bytes({
            "questionPath": question["path"], "question": question["text"],
            "problemPath": target, "problemBlobSha": index.files[target]["sha"],
            "evidencePath": path, "evidence": evidence["text"]
        }))
        if cid in suppressed_ids:
            continue
        pairs_seen.add((target, path))
        problems[target] += 1
        evidences[path] += 1
        changed = [{"path": p, "receiptSha": recent[p][1]}
                   for p in dict.fromkeys([target, path]) if p in recent]
        chosen.append({
            "id": cid, "state": "queued", "priority": priority,
            "question": question,
            "problem": {"path": target, "topic": topic(target),
                        "blobSha": index.files[target]["sha"],
                        "title": index.files[target]["title"],
                        "url": url(source, target)},
            "evidence": {**evidence, "topic": topic(path),
                         "kind": index.files[path]["kind"]},
            "match": {"sharedTerms": list(terms[:10]),
                      "method": "bounded lexical retrieval; not a mathematical implication",
                      "changed": changed},
            "instruction": "Test one precise transfer; cite both pinned passages, use a positive and negative control, report a finite result or no finding, and stop."
        })
        if len(chosen) == MAX_CANDIDATES:
            break
    return {
        "schema": SCHEMA, "repository": REPO, "sourceSha": source,
        "indexPublicationSha": publication,
        "indexManifestSha256": hash_bytes(index.raw_manifest),
        "sourceDate": index.manifest["date"],
        "receiptWindow": [r["sha"] for r in receipts],
        "policy": {
            "maxCandidates": MAX_CANDIDATES, "maxPerProblem": MAX_PER_PROBLEM,
            "recentReceiptLimit": RECENT_RECEIPTS,
            "scope": ["chapter15", "chapter16", "chapter17", "chapter18", "chapter19", "frobenius"],
            "mode": "lexical suggestions only; review before promotion; no automatic execution"
        },
        "counts": {"catalogEntries": len(catalog), "explicitQuestions": len(qrows),
                   "eligibleEvidencePassages": n, "consideredCandidates": len(proposed),
                   "ledgerRecords": len(records), "queued": len(chosen)},
        "activeHolds": holds, "candidates": chosen
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--source", required=True)
    parser.add_argument("--publication", required=True)
    parser.add_argument("--previous")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    require(not args.out.exists(), "output directory must be fresh")
    result = build(args.repo, args.source, args.publication, args.previous)
    args.out.mkdir(parents=True)
    data = json_bytes(result)
    (args.out / "queue.json").write_bytes(data)
    print(json.dumps({"sourceSha": result["sourceSha"],
                      "indexPublicationSha": result["indexPublicationSha"],
                      **result["counts"], "sha256": hash_bytes(data)}, indent=2))


if __name__ == "__main__":
    main()
