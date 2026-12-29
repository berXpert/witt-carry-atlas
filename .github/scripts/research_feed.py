"""Emit the schema-1 research feed for a single committed tree."""

import argparse
import json
import re
import subprocess
import sys


GLOBAL_INDEXES = (
    "README.md",
    "CHECKS.md",
    "research/ROADMAP.md",
    "research/CONJECTURES.md",
    "research/OPEN-QUESTIONS.md",
    "research/HANDOFF.md",
    "research/CONNECTIONS.md",
)
# Chapter indexes and one level of track roadmaps, never experiment READMEs.
INDEX = re.compile(
    r"research/(chapter[0-9]+)/(?:README\.md|(?:[A-Za-z0-9_-]+/)?ROADMAP\.md)"
)


def git(*args):
    return subprocess.check_output(["git", *args])


def latest(sha, *paths):
    # Compare merges to their first parent. Report when a change landed on
    # the source branch, even when its subject names a different chapter.
    record = git("log", "-1", "--first-parent", "--format=%H%x00%cI%x00%s",
                 sha, "--", *paths).decode("utf-8")
    commit, date, subject = record.rstrip("\n").split("\0")
    return {"sha": commit, "date": date, "subject": subject.strip()}


def build_feed(revision):
    if git("rev-parse", "--is-shallow-repository").strip() != b"false":
        raise ValueError("Research activity requires full Git history")
    sha = git("rev-parse", "--verify", "--end-of-options",
              revision + "^{commit}").decode("ascii").strip()

    blobs = dict.fromkeys(GLOBAL_INDEXES)
    chapters = set()
    tree = git("ls-tree", "-rz", sha, "--", "README.md", "CHECKS.md", "research")
    for entry in tree.split(b"\0")[:-1]:
        header, name = entry.split(b"\t", 1)
        path = name.decode("utf-8", errors="surrogateescape")
        match = INDEX.fullmatch(path)
        if match:
            chapters.add(match[1])
        elif path not in GLOBAL_INDEXES:
            continue
        mode, _, oid = header.split()
        if mode not in (b"100644", b"100755"):
            raise ValueError(f"Expected a regular file: {path}")
        blobs[path] = oid

    docs = {}
    for path, oid in blobs.items():
        if oid is None:
            raise ValueError(f"Missing research index: {path}")
        content = git("cat-file", "blob", oid).decode("utf-8")
        if not content.strip():
            raise ValueError(f"Empty research index: {path}")
        docs[path] = content

    return {
        "schema": 1,
        **latest(sha),
        "docs": docs,
        "chapter_activity": {
            chapter: latest(sha, f"research/{chapter}/") for chapter in sorted(chapters)
        },
        "doc_activity": {path: latest(sha, path) for path in docs},
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", nargs="?", default="HEAD")
    feed = build_feed(parser.parse_args().revision)
    sys.stdout.buffer.write((json.dumps(feed, ensure_ascii=False) + "\n").encode("utf-8"))
