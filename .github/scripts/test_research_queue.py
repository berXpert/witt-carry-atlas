"""Integration tests for the actual queue CLI and index publication objects."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
INDEX = HERE / "knowledge_index.py"
QUEUE = HERE / "research_queue.py"
REPO = "berXpert/witt-carry-atlas"
TARGET = "research/chapter16/probe/README.md"
EVIDENCE = "research/chapter15/erasure/README.md"
ALT = "research/chapter18/recovery/README.md"
QUESTION = "research/OPEN-QUESTIONS.md"
LEDGER = "research/knowledge/scouts/ledger.json"
REPORT = "research/knowledge/scouts/a.md"


def run(cwd, *args, env=None):
    return subprocess.check_output(args, cwd=cwd, env=env,
                                   stderr=subprocess.STDOUT).decode().strip()


def git(repo, *args, env=None):
    return run(repo, "git", *args, env=env)


def put(root, p, data):
    path = root / p
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data)


def put_json(root, p, value):
    put(root, p, json.dumps(value))


class QueueTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.repo = self.root / "source"
        self.repo.mkdir()
        git(self.repo, "init", "-b", "main")
        git(self.repo, "config", "user.name", "Test")
        git(self.repo, "config", "user.email", "test@example.invalid")
        put(self.repo, QUESTION,
            "# Questions\n\n## Chapter 16\n\n"
            "Can [sparse sibling erasure](chapter16/probe/README.md) resolve "
            "the protected pivot coefficient obstruction?\n"
            "Does the rank recover in a restricted window?\n\n"
            "This paragraph reports a result, not a question.\n")
        put(self.repo, TARGET, "# Protected pivot coefficient\n"
            "The sibling erasure obstruction remains unresolved.\n")
        put(self.repo, EVIDENCE, "# Binary sibling erasure\n"
            "Sparse protected pivot coefficients separate sibling pairs. "
            "An erasure obstruction follows from the inactive prefix.\n")
        put(self.repo, ALT, "# Trusted context recovery\n"
            "A protected pivot coefficient distinguishes sibling erasure in "
            "a sparse decoder; control the obstruction.\n")
        put(self.repo, "research/chapter16/same.md",
            "# Same chapter\nProtected pivot coefficient sparse sibling erasure obstruction.\n")
        put(self.repo, "research/chapter17/unrelated.md",
            "# Unrelated\nGeometric smooth manifold spectral holonomy.\n")
        put(self.repo, "research/chapter14/outside.md",
            "# Outside pilot\nSparse sibling erasure pivot coefficient.\n")
        self.base = self.commit("Baseline")
        self.serial = 0

    def tearDown(self):
        self.tmp.cleanup()

    def commit(self, message):
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-m", message)
        return git(self.repo, "rev-parse", "HEAD")

    def generated_commit(self, root, parent=None):
        self.serial += 1
        env = os.environ | {"GIT_INDEX_FILE": str(self.root / f"index{self.serial}"),
                            "GIT_DIR": str(self.repo / ".git"),
                            "GIT_WORK_TREE": str(root)}
        git(root, "read-tree", "--empty", env=env)
        git(root, "add", "-A", "-f", env=env)
        tree = git(root, "write-tree", env=env)
        return git(self.repo, "commit-tree", tree,
                   *(["-p", parent] if parent else []), "-m", "Generated output")

    def index(self, label, source=None, previous=None):
        out = self.root / label
        args = ["--previous", previous] if previous else ["--bootstrap-base", self.base]
        run(self.repo, sys.executable, "-I", str(INDEX), "--out", str(out),
            "--sha", source or git(self.repo, "rev-parse", "HEAD"), *args)
        return self.generated_commit(out, previous), out

    def queue(self, label, publication, previous=None, source=None):
        out = self.root / label
        run(self.repo, sys.executable, "-I", str(QUEUE),
            "--source", source or git(self.repo, "rev-parse", "HEAD"),
            "--publication", publication, "--out", str(out),
            *(["--previous", previous] if previous else []))
        return json.loads((out / "queue.json").read_bytes()), out

    def assert_candidate(self, c, source):
        self.assertEqual(c["problem"]["path"], TARGET)
        self.assertIn(c["evidence"]["path"], [EVIDENCE, ALT])
        self.assertNotEqual(c["problem"]["topic"], c["evidence"]["topic"])
        self.assertGreaterEqual(len(c["match"]["sharedTerms"]), 2)
        self.assertEqual(c["state"], "queued")
        for k in ["question", "evidence"]:
            doc = c[k]
            text = git(self.repo, "show", f"{source}:{doc['path']}").splitlines()
            self.assertEqual(doc["text"], "\n".join(text[doc["first"]-1:doc["last"]]))
            self.assertIn(source, doc["url"])
            self.assertEqual(doc["blobSha"], git(self.repo, "rev-parse", f"{source}:{doc['path']}"))

    def test_bootstrap_cross_chapter_and_determinism(self):
        pub, _ = self.index("idx")
        q, a = self.queue("a", pub)
        q2, b = self.queue("b", pub)
        self.assertEqual((a/"queue.json").read_bytes(), (b/"queue.json").read_bytes())
        self.assertEqual(q["sourceSha"], self.base)
        self.assertEqual(q["indexPublicationSha"], pub)
        self.assertEqual(len(q["candidates"]), 2)
        for c in q["candidates"]:
            self.assert_candidate(c, self.base)
        self.assertEqual(git(self.repo, "status", "--porcelain"), "")
        # Uncommitted changes to question/evidence cannot affect the output.
        put(self.repo, EVIDENCE, "# Uncommitted fake claim\n")
        _, c = self.queue("c", pub)
        self.assertEqual((a/"queue.json").read_bytes(), (c/"queue.json").read_bytes())

    def test_receipt_catchup_and_stable_ids(self):
        basepub, _ = self.index("idx1")
        first, first_out = self.queue("q1", basepub)
        prior = self.generated_commit(first_out)
        put(self.repo, "README.md", "# Unrelated edit\n")
        now = self.commit("Unrelated main change")
        pub, _ = self.index("idx2", previous=basepub)
        q, _ = self.queue("q2", pub, previous=prior)
        self.assertEqual(q["receiptWindow"], [now])
        self.assertEqual({c["id"] for c in first["candidates"]},
                         {c["id"] for c in q["candidates"]})
        # A fresh relevant evidence change is recognized, not a fake bootstrap add.
        put(self.repo, EVIDENCE, (self.repo/EVIDENCE).read_text()+"New sparse sibling correction.\n")
        change = self.commit("Evidence update")
        pub2, _ = self.index("idx3", previous=pub)
        q2, _ = self.queue("q3", pub2)
        c = next(x for x in q2["candidates"] if x["evidence"]["path"] == EVIDENCE)
        self.assertEqual(c["match"]["changed"], [{"path":EVIDENCE,"receiptSha":change}])
        old = next(x for x in first["candidates"] if x["evidence"]["path"] == EVIDENCE)
        self.assertNotEqual(c["id"], old["id"])

    def test_ledger_pair_suppression_and_holds(self):
        pub, _ = self.index("idx1")
        q, output = self.queue("q1", pub)
        previous = self.generated_commit(output)
        put(self.repo, REPORT, "# Reviewed finite exclusion\n")
        record = {"id":"a","status":"negative","sourceSha":self.base,
                  "problemPath":TARGET,"evidencePath":EVIDENCE,"reportPath":REPORT,
                  "summary":"Finite negative result only"}
        put_json(self.repo, LEDGER, {"schema":1,"records":[record],
                                      "holds":[{"pathPrefix":"research/chapter18/",
                                                "reason":"active investigator"}]})
        self.commit("Record reviewed scout and manual hold")
        pub2, _ = self.index("idx2", previous=pub)
        q2, q2out = self.queue("q2", pub2, previous=previous)
        self.assertEqual(q2["counts"]["ledgerRecords"],1)
        self.assertEqual(len(q2["activeHolds"]),1)
        self.assertEqual(q2["candidates"], [])
        # The exact evidence pair becomes eligible after a genuine edit,
        # not just an unrelated merge. A reviewed ledger still retains its record.
        put(self.repo, EVIDENCE, (self.repo/EVIDENCE).read_text()+"Sparse pivot sibling case update.\n")
        self.commit("New evidence for prior negative")
        pub3, _ = self.index("idx3", previous=pub2)
        q3, _ = self.queue("q3", pub3, previous=self.generated_commit(q2out, previous))
        self.assertEqual(len(q3["candidates"]),1)
        self.assertEqual(q3["candidates"][0]["evidence"]["path"], EVIDENCE)
        # A problem hold also removes that case even though evidence is recent.
        put_json(self.repo, LEDGER, {"schema":1,"records":[record],
                                     "holds":[{"pathPrefix":"research/chapter16/probe",
                                               "reason":"owner hold"}]})
        self.commit("Hold target")
        pub4, _ = self.index("idx4", previous=pub3)
        q4, _ = self.queue("q4", pub4)
        self.assertEqual(q4["candidates"], [])

    def test_individual_records_and_problem_change(self):
        pub, _ = self.index("idx1")
        q, output = self.queue("q1", pub)
        previous = self.generated_commit(output)
        records = []
        for c, ident in zip(q["candidates"], ["one", "two"]):
            report = f"research/knowledge/scouts/{ident}.md"
            put(self.repo, report, "# Scoped finding\n")
            record = {"id":ident,"status":"finding","sourceSha":self.base,
                      "problemPath":TARGET,"evidencePath":c["evidence"]["path"],
                      "reportPath":report,"summary":"Bounded test", "candidateId":c["id"]}
            put_json(self.repo, f"research/knowledge/scouts/records/{ident}.json", record)
            records.append(record)
        self.commit("Integrate two unrelated record files")
        pub2, _ = self.index("idx2", previous=pub)
        q2, _ = self.queue("q2", pub2, previous=previous)
        self.assertEqual(q2["counts"]["ledgerRecords"],2)
        self.assertEqual(q2["candidates"],[])
        # Changing the actual linked problem produces a new eligible candidate
        # even when question and evidence passage text have not changed.
        put(self.repo, TARGET, (self.repo/TARGET).read_text()+"New boundary.\n")
        self.commit("New problem source")
        pub3, _ = self.index("idx3", previous=pub2)
        q3, _ = self.queue("q3", pub3)
        self.assertEqual(len(q3["candidates"]),2)
        self.assertTrue({c["id"] for c in q3["candidates"]}.isdisjoint(
            {r["candidateId"] for r in records}))
        # A duplicate ID across shared ledger and append-only file fails closed.
        put_json(self.repo, LEDGER, {"schema":1,"records":[records[0]],"holds":[]})
        self.commit("Duplicate invalid ID")
        pub4, _ = self.index("idx4", previous=pub3)
        with self.assertRaises(subprocess.CalledProcessError) as ctx:
            self.queue("dup",pub4)
        self.assertIn("invalid/duplicate ledger record",ctx.exception.output.decode())
        self.assertFalse((self.root/"dup").exists())

    def test_stale_tampered_and_divergent(self):
        pub, index_out = self.index("idx")
        put(self.repo, "README.md", "# Main advanced\n")
        new = self.commit("Advance")
        with self.assertRaises(subprocess.CalledProcessError) as ctx:
            self.queue("stale", pub)
        self.assertIn("stale or unrelated index", ctx.exception.output.decode())
        self.assertFalse((self.root/"stale").exists())
        currentpub, currentout = self.index("current", previous=pub)
        desc = json.loads((currentout/"manifest.json").read_text())["catalogs"][0]
        p = currentout/desc["path"]
        p.write_bytes(p.read_bytes()+b" ")
        broken = self.generated_commit(currentout, currentpub)
        with self.assertRaises(subprocess.CalledProcessError) as ctx:
            self.queue("broken", broken)
        self.assertIn("shard integrity failure", ctx.exception.output.decode())
        self.assertFalse((self.root/"broken").exists())
        git(self.repo, "checkout", "-b", "divergent", self.base)
        put(self.repo, "README.md", "# Different history\n")
        divergence = self.commit("Different history")
        git(self.repo, "checkout", "main")
        otherpub, _ = self.index("different-index", source=divergence)
        _, differentout = self.queue("different-q", otherpub, source=divergence)
        prior = self.generated_commit(differentout)
        with self.assertRaises(subprocess.CalledProcessError) as ctx:
            self.queue("divergent", currentpub, previous=prior)
        self.assertIn("diverged from source main", ctx.exception.output.decode())
        self.assertEqual(git(self.repo, "rev-parse", "HEAD"),new)


if __name__ == "__main__":
    unittest.main()
