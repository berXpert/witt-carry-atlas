"""Deterministic, commit-pinned text discovery index and first-parent receipts.
Only Git-tracked Markdown, Lean and TeX are indexed; other paths have metadata.
Run with Python 3.10+ from a complete Git checkout (or partial checkout + --tree-json).
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import unicodedata

SOURCE = "berXpert/witt-carry-atlas"
SCHEMA = 1
SHARD_LIMIT = 1_500_000
LINES = 42
OVERLAP = 6
CHARS = 7200
TERM_LIMIT = 48
SHA = re.compile(r"^[0-9a-f]{40}$")
DECL = re.compile(r"^\s*(?:(?:private|protected|noncomputable|unsafe|partial|local|scoped)\s+)*(?:theorem|lemma|def|abbrev|structure|class|inductive|instance|axiom|opaque)\s+([\w][\w.′'’]*)", re.UNICODE)
CLAIM = re.compile(r"\bC\d+\.\d+[a-z]?\b", re.I)
TOKEN = re.compile(r"[\w]+(?:[.′'’-][\w]+)*", re.UNICODE)
STOP = set("the a an and or if then else of in on at to from for by as is are was were be been being it its this that these those with without into not no can could may might would should which what who where when why how have has had do does did all any one two three first second other same each both only than there their our we you your also using use used see let have such so et al through over under after before between per just about more less proof theorem lemma def example by sorry simp exact apply intro rw have unfold fun type true false string nat bool list option none some namespace end section import set variable variables".split())
EXCLUDED = {".git", ".lake", "lake-packages", "node_modules", "__pycache__", ".venv", "dist", "build", "cache", "caches"}


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def dumps(value):
    return (json.dumps(value, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n").encode("utf-8")


def write_json(out, path, value):
    data = dumps(value)
    dest = out / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    return data


def git_tree(repo, sha, tree_json=None):
    # --long consults every blob. In a sparse/partial clone use the explicitly
    # pinned GitHub tree response to avoid fetching binary datasets merely to
    # learn their sizes. Cross-check all path and object identities against Git.
    sizes = None
    if tree_json:
        response = json.loads(Path(tree_json).read_text())
        assert response.get("truncated") is False, "truncated GitHub tree"
        assert response["sha"] in (sha, git(repo, "rev-parse", sha + "^{tree}").decode().strip()), "unrelated tree response"
        sizes = {(x["path"], x["sha"]): x.get("size", 0) for x in response["tree"] if x["type"] != "tree"}
    args = ["ls-tree", "-r", "-z"] + ([] if sizes is not None else ["--long"]) + [sha]
    rows = []
    for row in git(repo, *args).split(b"\0"):
        if not row:
            continue
        header, p = row.split(b"\t", 1)
        mode, typ, oid, *size = header.decode().split()
        path = p.decode("utf-8")
        count = sizes[(path, oid)] if sizes is not None else (int(size[0]) if size and size[0] != "-" else 0)
        rows.append((path, mode, typ, oid, count))
    if sizes is not None:
        assert len(rows) == len(sizes), "Git tree inventory incomplete or mismatched"
    return sorted(rows)


def indexed_kind(path, mode, typ):
    if typ != "blob" or mode not in ("100644", "100755") or set(path.split("/")[:-1]) & EXCLUDED:
        return "Inventory"
    return {".md": "Markdown", ".lean": "Lean", ".tex": "TeX"}.get(Path(path).suffix.lower(), "Inventory")


def chapter(path):
    match = re.search(r"(?:^|/)chapter0*(\d+)(?=[/_.-]|$)", path, re.I)
    return str(int(match[1])) if match else ""


def norm_words(text):
    normalized = unicodedata.normalize("NFKC", text).casefold()
    found = TOKEN.findall(normalized)
    terms = []
    for token in found:
        if not 2 <= len(token) <= 100 or token in STOP or token.isdecimal():
            continue
        terms.append(token)
        for term in re.split(r"[_.'′’-]", token):
            if 3 <= len(term) <= 80 and term not in STOP and not term.isdecimal() and term != token:
                terms.append(term)
    return terms


def text_lines(data):
    # Match GitHub line numbers: newline LF; CRLF is decoded as the same lines.
    text = data.decode("utf-8")
    lines = text.split("\n")
    if lines[-1:] == [""]:
        lines.pop()
    return [line.removesuffix("\r") for line in lines]


def doc_chunks(path, kind, ch, lines):
    context = Path(path).stem
    title = context
    headings, named = [], []
    declares = 0
    for line in lines:
        name = None
        md_heading = re.match(r"^#{1,6}\s+(.+?)\s*$", line) if kind == "Markdown" else None
        tex_heading = re.match(r"\\(?:chapter|section|subsection|subsubsection)\*?\{(.+?)\}", line) if kind == "TeX" else None
        decl = DECL.match(line) if kind == "Lean" else None
        if decl:
            name = decl[1]
            declares += 1
        if md_heading or tex_heading or name:
            context = (md_heading or tex_heading)[1] if not name else name
            if title == Path(path).stem:
                title = context
        headings.append(context[:250])
        named.append(list(dict.fromkeys(([name] if name else []) + CLAIM.findall(line))))
    names = list(dict.fromkeys(name for row in named for name in row))
    chunks = []
    start = 0
    while start < len(lines):
        end = min(start + LINES, len(lines))
        # Limit long passages independently of line count. Preserve exact complete
        # lines, and fail on a gigantic line instead of silently truncating it.
        n = 0
        for i in range(start, end):
            n += len(lines[i]) + 1
            if n > CHARS and i > start:
                end = i
                break
        content = "\n".join(lines[start:end])
        chunks.append({"path": path, "first": start+1, "last": end, "kind": kind,
                       "chapter": ch, "title": headings[start], "content": content,
                       "names": list(dict.fromkeys(name for row in named[start:end] for name in row))})
        if end == len(lines):
            break
        start = max(start+1, end-OVERLAP)
    return title[:250], names, declares, chunks


def bucket(path):
    return hashlib.sha256(path.encode("utf-8")).hexdigest()[0]


def write_sharded(out, prefix, field, sha, rows):
    groups = defaultdict(list)
    for row in rows:
        groups[bucket(row["path"])].append(row)
    info = []
    row_paths = {}
    for key in sorted(groups):
        buffer, count, size = [], 0, 0
        overhead = len(dumps({"schema": SCHEMA, "sha": sha, field: []}))
        def flush():
            nonlocal count, buffer, size
            if not buffer:
                return
            path = f"{prefix}/{key}-{count:03}.json"
            data = write_json(out, path, {"schema": SCHEMA, "sha": sha, field: buffer})
            assert len(data) <= SHARD_LIMIT, f"oversized shard {path}"
            info.append({"path": path, "count": len(buffer), "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
            for item in buffer:
                row_paths[(item["path"], item["first"], item["last"])] = path
            buffer, size, count = [], 0, count+1
        for row in groups[key]:
            n = len(dumps(row))
            if n+overhead > SHARD_LIMIT:
                raise ValueError(f"source line exceeds shard budget: {row['path']}:{row['first']}")
            if buffer and size+n+overhead > SHARD_LIMIT:
                flush()
            buffer.append(row)
            size += n
        flush()
    return info, row_paths


def catalog_rows(chunks, row_paths):
    terms = [Counter(norm_words(c["content"])) for c in chunks]
    df = Counter(term for row in terms for term in row)
    n = len(chunks)
    for c, freq in zip(chunks, terms):
        # Exact declaration/claim tokens and distinctive source words. The bounded
        # catalog is discovery, not exhaustive substring/regex search.
        priority = list(dict.fromkeys(norm_words(" ".join(c["names"]) + " " + c["title"])))
        rank = sorted(freq, key=lambda w: (-((1+math.log(freq[w])) * math.log(1+(n-df[w]+.5)/(df[w]+.5)) * (1+0.08*min(12,len(w)))), w))
        words = list(dict.fromkeys(priority + rank))[:TERM_LIMIT]
        excerpt = re.sub(r"\s+", " ", c["content"]).strip()
        if len(excerpt) > 220:
            excerpt = excerpt[:219] + "…"
        yield {**{k:v for k,v in c.items() if k != "content"},
               "shard": row_paths[(c["path"], c["first"], c["last"])],
               "excerpt": excerpt, "keywords": words}


def metadata(repo, sha):
    date, subject = git(repo, "show", "-s", "--format=%cI%n%s", sha).decode("utf-8").rstrip("\n").split("\n", 1)
    return date, subject


def first_parent(repo, sha):
    # Read the commit header so a shallow local bootstrap records the same
    # parent as a complete CI checkout. Do not need to fetch the parent object.
    for line in git(repo, "cat-file", "-p", sha).splitlines():
        if not line:
            break
        if line.startswith(b"parent "):
            return line.split()[1].decode()
    return None


def diff_changes(repo, parent, sha):
    raw = git(repo, "diff-tree", "--no-commit-id", "--raw", "-r", "-z", "-M", "--no-abbrev", parent, sha).split(b"\0")
    changes = []
    i = 0
    label = {"A":"added", "M":"modified", "D":"deleted", "R":"renamed"}
    while i < len(raw) and raw[i]:
        _om, _nm, old, new, code = raw[i].decode().split()
        i += 1
        p = raw[i].decode("utf-8")
        i += 1
        oldpath = None
        if code[0] in "RC":
            oldpath, p = p, raw[i].decode("utf-8")
            i += 1
        value = {"status": label.get(code[0], "other"), "path": p,
                 "oldSha": old if int(old, 16) else None, "newSha": new if int(new, 16) else None}
        if oldpath is not None:
            value["oldPath"] = oldpath
        changes.append(value)
    return sorted(changes, key=lambda x: (x["path"], x["status"]))


def receipt(repo, sha, parent, kind, changes):
    date, subject = metadata(repo, sha)
    counts = {k: 0 for k in ("added", "modified", "deleted", "renamed", "other")}
    for change in changes:
        counts[change["status"]] += 1
    return {"schema": SCHEMA, "sha": sha, "parent": parent, "date": date,
            "subject": subject, "kind": kind, "counts": counts, "changedCount": len(changes), "changes": changes}


def receipt_summary(r):
    return {"path": f"receipts/{r['sha']}.json", **{k:v for k,v in r.items() if k not in ("schema", "changes")}}


def receipts(repo, out, sha, tree, previous, bootstrap_base=None):
    existing = []
    if previous:
        old = json.loads(git(repo, "show", previous + ":manifest.json"))
        assert old["schema"] == SCHEMA and SHA.fullmatch(old["sha"]), "invalid preceding manifest"
        lineage = git(repo, "rev-list", "--first-parent", sha).decode().splitlines()
        if old["sha"] not in lineage:
            raise ValueError("prior index source is not on current first-parent lineage; refusing rewrite")
        assert old["receipts"] and old["receipts"][-1]["sha"] == old["sha"], "missing latest prior receipt"
        last = None
        for r in old["receipts"]:
            assert SHA.fullmatch(r["sha"]) and r["path"] == f"receipts/{r['sha']}.json"
            payload = git(repo, "show", previous + ":" + r["path"])
            parsed = json.loads(payload)
            assert receipt_summary(parsed) == r and parsed["schema"] == SCHEMA, "prior receipt metadata mismatch"
            assert last is None and parsed["kind"] == "bootstrap" or last is not None and parsed["parent"] == last, "receipt lineage gap"
            assert len(parsed["changes"]) == parsed["changedCount"] == sum(parsed["counts"].values()), "inconsistent receipt counts"
            dest = out / r["path"]
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(payload)
            existing.append(r)
            last = r["sha"]
        assert len({r["sha"] for r in existing}) == len(existing), "duplicate receipts"
        new = list(reversed(lineage[:lineage.index(old["sha"])]))
        for commit in new:
            parent = first_parent(repo, commit)
            r = receipt(repo, commit, parent, "commit", diff_changes(repo, parent, commit))
            assert parent == existing[-1]["sha"], "new receipt lineage gap"
            summary = receipt_summary(r)
            write_json(out, summary["path"], r)
            existing.append(summary)
        return existing
    # Start history at the first independently built dashboard baseline;
    # the workflow's initial run may already be several main commits ahead.
    # Never fabricate change receipts for the period before that baseline.
    start = sha
    if bootstrap_base:
        start = git(repo, "rev-parse", bootstrap_base + "^{commit}").decode().strip()
        lineage = git(repo, "rev-list", "--first-parent", sha).decode().splitlines()
        if start not in lineage:
            raise ValueError("bootstrap baseline is not on current first-parent lineage; refusing rewrite")
    baseline_tree = tree if start == sha else git_tree(repo, start)
    changes = [{"status":"added", "path": path, "oldSha":None, "newSha":oid} for path,mode,typ,oid,count in baseline_tree]
    r = receipt(repo, start, first_parent(repo, start), "bootstrap", changes)
    summary = receipt_summary(r)
    write_json(out, summary["path"], r)
    existing.append(summary)
    if start != sha:
        for commit in reversed(lineage[:lineage.index(start)]):
            parent = first_parent(repo, commit)
            assert parent == existing[-1]["sha"], "bootstrap receipt lineage gap"
            r = receipt(repo, commit, parent, "commit", diff_changes(repo, parent, commit))
            summary = receipt_summary(r)
            write_json(out, summary["path"], r)
            existing.append(summary)
    return existing


def build(repo, out, sha=None, previous=None, tree_json=None, source=SOURCE, bootstrap_base=None):
    sha = git(repo, "rev-parse", (sha or "HEAD") + "^{commit}").decode().strip()
    assert SHA.fullmatch(sha), "source must resolve to a full commit SHA"
    if out.exists() and any(out.iterdir()):
        raise ValueError("choose a fresh/empty output directory")
    out.mkdir(parents=True, exist_ok=True)
    tree = git_tree(repo, sha, tree_json)
    date, _ = metadata(repo, sha)
    files, chunks = [], []
    documents, declarations = 0, 0
    # Read immutable Git object IDs from the source tree, not working-tree bytes.
    # --batch keeps Git subprocess count independent of the document count.
    with subprocess.Popen(["git", "-C", str(repo), "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as batch:
        for path, mode, typ, oid, size in tree:
            kind = indexed_kind(path, mode, typ)
            row = {"path":path, "kind":kind, "chapter":chapter(path), "sha":oid,
                   "bytes":size, "lines":0, "shards":[]}
            files.append(row)
            if kind == "Inventory":
                continue
            batch.stdin.write((oid+"\n").encode()); batch.stdin.flush()
            hdr = batch.stdout.readline().decode().strip().split()
            assert len(hdr) == 3 and hdr[0] == oid and hdr[1] == "blob", f"missing source blob {path}"
            data = batch.stdout.read(int(hdr[2]))
            assert len(data) == size and batch.stdout.read(1) == b"\n", f"source size mismatch {path}"
            lines = text_lines(data)
            title,names,decl,parts = doc_chunks(path, kind, row["chapter"], lines)
            row.update(lines=len(lines), title=title, names=names)
            documents += 1; declarations += decl
            chunks.extend(parts)
        batch.stdin.close()
        assert batch.wait() == 0, "source Git reads failed"
    shard_info, row_paths = write_sharded(out, "shards", "chunks", sha, chunks)
    file_shards = defaultdict(set)
    for (path, _, _), shard in row_paths.items():
        file_shards[path].add(shard)
    for row in files:
        row["shards"] = sorted(file_shards[row["path"]])
    catalog_info, _ = write_sharded(out, "catalog", "entries", sha, list(catalog_rows(chunks, row_paths)))
    history = receipts(repo, out, sha, tree, previous, bootstrap_base)
    manifest = {"schema":SCHEMA, "sha":sha,"date":date,"source":source,"documents":documents,
                "chunks":len(chunks),"declarations":declarations,"files":files,
                "shards":shard_info,"catalogs":catalog_info,"receipts":history}
    write_json(out,"manifest.json",manifest)
    verify_output(out,sha)
    return manifest



def verify_output(out, expected_sha=None):
    """Verify on-disk integrity, complete source-line coverage and all locators.

    This does not prove the mathematical claims and never promotes evidence.
    Source bytes are checked against Git's immutable blob IDs during build.
    """
    m = json.loads((out/"manifest.json").read_bytes())
    assert m["schema"] == SCHEMA and SHA.fullmatch(m["sha"]), "bad manifest identity"
    assert expected_sha is None or m["sha"] == expected_sha, "source identity mismatch"
    files = {x["path"]: x for x in m["files"]}
    assert len(files) == len(m["files"]), "duplicate file path"
    assert sum(f["kind"] != "Inventory" for f in files.values()) == m["documents"], "wrong indexed count"
    assert all(SHA.fullmatch(f["sha"]) for f in files.values()), "invalid file identity"
    paths = {"manifest.json"}
    located, covered, file_shards = {}, defaultdict(set), defaultdict(set)
    seen = set()
    for prefix, field, key in (("shards", "chunks", "shards"), ("catalog", "entries", "catalogs")):
        for item in m[key]:
            path = item["path"]
            assert re.fullmatch(prefix + r"/[0-9a-f]-[0-9]+\.json", path) and path not in paths, "invalid/duplicate shard path"
            paths.add(path)
            raw = (out/path).read_bytes()
            assert len(raw) == item["bytes"] <= SHARD_LIMIT and hashlib.sha256(raw).hexdigest() == item["sha256"], f"bad shard digest: {path}"
            p = json.loads(raw)
            assert p["schema"] == SCHEMA and p["sha"] == m["sha"] and len(p[field]) == item["count"], "mixed revision or shard count"
            for c in p[field]:
                doc = files[c["path"]]
                k = (c["path"], c["first"], c["last"])
                assert doc["kind"] != "Inventory" and c["kind"] == doc["kind"] and c["chapter"] == doc["chapter"]
                assert 1 <= c["first"] <= c["last"] <= doc["lines"], "out-of-range line locator"
                if prefix == "shards":
                    assert k not in located, "duplicate chunk"
                    assert len(c["content"].split("\n")) == c["last"]-c["first"]+1, "truncated chunk"
                    located[k] = (path,c)
                    covered[c["path"]].update(range(c["first"],c["last"]+1))
                    file_shards[c["path"]].add(path)
                else:
                    assert k not in seen and k in located, "duplicate/missing catalog locator"
                    seen.add(k)
                    dest, chunk = located[k]
                    assert c["shard"] == dest and c["names"] == chunk["names"] and c["title"] == chunk["title"], "catalog disagrees with passage"
                    assert isinstance(c["keywords"],list) and len(c["keywords"]) <= TERM_LIMIT and len(c["excerpt"]) <= 220, "catalog budget exceeded"
    assert len(located) == len(seen) == m["chunks"], "incomplete catalog or passage count"
    for name, doc in files.items():
        assert doc["shards"] == sorted(file_shards[name]), "file-to-shard lookup disagrees"
        assert len(covered[name]) == doc["lines"], f"line coverage gap in {name}"
        if doc["kind"] == "Inventory":
            assert doc["lines"] == 0 and doc["shards"] == [], "inventory-only path has passages"
    last = None
    for index, summary in enumerate(m["receipts"]):
        assert SHA.fullmatch(summary["sha"]) and summary["path"] == f"receipts/{summary['sha']}.json" and summary["path"] not in paths
        paths.add(summary["path"])
        r = json.loads((out/summary["path"]).read_bytes())
        assert r["schema"] == SCHEMA and receipt_summary(r) == summary, "receipt summary mismatch"
        assert r["kind"] == ("bootstrap" if index == 0 else "commit"), "invalid receipt kind"
        assert index == 0 or r["parent"] == last, "receipt chain gap"
        assert len(r["changes"]) == r["changedCount"] == sum(r["counts"].values()), "receipt counts disagree"
        last = r["sha"]
    assert last == m["sha"], "receipt head disagrees with source commit"
    assert paths == {p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file()}, "unexpected output paths"
    return m

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--repo", type=Path, default=Path.cwd())
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--sha")
    start=p.add_mutually_exclusive_group()
    start.add_argument("--previous", help="Git object for previous generated branch snapshot (not source commit)")
    start.add_argument("--bootstrap-base", help="Initial indexed main source SHA for first-publish catch-up")
    p.add_argument("--tree-json", help="Pinned full GitHub tree inventory for a local partial checkout only")
    p.add_argument("--source", default=SOURCE)
    p.add_argument("--verify", action="store_true", help="Verify an existing output tree instead of generating it")
    a=p.parse_args()
    m=verify_output(a.out.resolve(),a.sha) if a.verify else build(a.repo.resolve(), a.out.resolve(), a.sha, a.previous, a.tree_json, a.source, a.bootstrap_base)
    print(json.dumps({k:m[k] for k in ("sha","documents","chunks","declarations")}|{"files":len(m["files"]),"shards":len(m["shards"]),"catalogs":len(m["catalogs"]),"receipts":len(m["receipts"])},indent=2))


if __name__ == "__main__":
    main()
