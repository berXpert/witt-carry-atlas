"""Offline integration tests using disposable Git repositories."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().with_name("research_feed.py")
C14 = "research/chapter14/ROADMAP.md"
C15 = "research/chapter15/README.md"
C16 = "research/chapter16/README.md"
K = "research/chapter18/contact-class/ROADMAP.md"
D = "research/chapter18/duality/ROADMAP.md"
CONNECTIONS = "research/CONNECTIONS.md"
INDEXES = [
    "README.md", "CHECKS.md", "research/ROADMAP.md", "research/CONJECTURES.md",
    "research/OPEN-QUESTIONS.md", "research/HANDOFF.md", CONNECTIONS,
    "research/chapter01/ROADMAP.md", C14, C15, C16,
    "research/chapter18/README.md", "research/chapter18/ROADMAP.md", K, D,
]


class ResearchFeed(unittest.TestCase):
    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.repo, text=True).strip()

    def write(self, path, text):
        file = self.repo / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding="utf-8")

    def commit(self, subject):
        self.git("add", "-A")
        self.git("commit", "-qm", subject)
        return self.git("rev-parse", "HEAD")

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name) / "source"
        self.repo.mkdir()
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        self.docs = {path: f"# {path} · π\n" for path in INDEXES}
        self.docs.update({C14: "## Cycle 24 results\n", K: "K8\n", D: "D8\n"})
        for path, text in self.docs.items():
            self.write(path, text)
        self.base = self.commit("Initial indexes")

    def generate(self, *args, check=True):
        return subprocess.run([sys.executable, "-I", str(SCRIPT), *args],
                              cwd=self.repo, capture_output=True, check=check)

    def reject(self, reason):
        result = self.generate(check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, b"")
        self.assertIn(reason, result.stderr.decode())

    def test_coverage_and_schema(self):
        for path in [
            "research/chapter18/contact-class/k8/README.md",
            "research/chapter18/duality/formal8/ROADMAP.md",
            "research/chapter18/experiment/README.md",
            "research/chapter18/ROADMAP.md.bak",
            "research/chapter18x/ROADMAP.md",
            "research/other/ROADMAP.md",
        ]:
            self.write(path, "out of scope")
        self.write("research/chapter19/new-track/ROADMAP.md", "New")
        sha = self.commit("New track")
        feed = json.loads(self.generate().stdout)
        self.assertEqual(feed["schema"], 1)
        self.assertEqual(feed["sha"], sha)
        self.assertEqual(feed["subject"], "New track")
        self.assertEqual(feed["date"], self.git("show", "-s", "--format=%cI", sha))
        self.assertEqual(feed["docs"], {**self.docs, "research/chapter19/new-track/ROADMAP.md": "New"})
        self.assertEqual(feed["doc_activity"].keys(), feed["docs"].keys())
        self.assertEqual(set(feed["chapter_activity"]), {
            "chapter01", "chapter14", "chapter15", "chapter16", "chapter18", "chapter19"})

    def test_pinned_tree_ignores_later_commits_and_dirty_files(self):
        before = self.generate().stdout
        self.write(K, "K9")
        self.commit("Newer revision")
        self.write(D, "Uncommitted")
        self.write("research/chapter99/README.md", "Untracked")
        self.assertEqual(self.generate(self.base).stdout, before)
        self.assertEqual(json.loads(self.generate().stdout)["docs"], {**self.docs, K: "K9"})

    def test_merge_and_unrelated_head(self):
        self.git("checkout", "-qb", "topic")
        self.write(K, "K9")
        self.write(C15, "Revised")
        self.commit("Topic")
        self.git("checkout", "-q", "main")
        self.git("merge", "-q", "--no-ff", "topic", "-m", "Merge Chapter 16")
        landed = self.git("rev-parse", "HEAD")
        self.write(CONNECTIONS, "Cross-chapter links")
        tip = self.commit("Chapter 14 in subject only")
        feed = json.loads(self.generate().stdout)
        activity = feed["chapter_activity"]
        merged = {"sha": landed, "subject": "Merge Chapter 16",
                  "date": self.git("show", "-s", "--format=%cI", landed)}
        self.assertEqual(feed["sha"], tip)
        self.assertEqual(activity["chapter15"], merged)
        self.assertEqual(activity["chapter18"], merged)
        self.assertEqual(activity["chapter14"]["sha"], self.base)
        self.assertEqual(activity["chapter16"]["sha"], self.base)
        self.assertEqual(feed["doc_activity"][K], merged)
        self.assertEqual(feed["doc_activity"][D]["sha"], self.base)
        self.assertEqual(feed["doc_activity"][CONNECTIONS]["sha"], tip)

    def test_non_index_work_only_advances_its_chapter(self):
        self.write("research/chapter15/proof/check.py", "# New evidence")
        sha = self.commit("Add proof check")
        feed = json.loads(self.generate().stdout)
        self.assertEqual(feed["chapter_activity"]["chapter15"]["sha"], sha)
        self.assertEqual(feed["doc_activity"][C15]["sha"], self.base)
        self.assertEqual(feed["docs"], self.docs)

    def test_invalid_indexes(self):
        self.write(D, " \n\t")
        self.commit("Blank roadmap")
        self.reject("Empty research index: " + D)
        (self.repo / D).unlink()
        (self.repo / D).symlink_to("../ROADMAP.md")
        self.commit("Symlink")
        self.reject("Expected a regular file: " + D)
        (self.repo / D).unlink()
        (self.repo / CONNECTIONS).unlink()
        self.commit("Missing required file")
        self.reject("Missing research index: " + CONNECTIONS)

    def test_shallow_history_fails_closed(self):
        self.write(K, "K9")
        self.commit("Only one track changed")
        shallow = self.repo.parent / "shallow"
        self.git("clone", "-q", "--depth=1", self.repo.as_uri(), str(shallow))
        self.repo = shallow
        self.reject("requires full Git history")


if __name__ == "__main__":
    unittest.main()
