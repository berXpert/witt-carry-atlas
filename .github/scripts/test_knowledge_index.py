"""Tests for actual CLI, immutable source, deterministic shards and receipts."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "knowledge_index.py"


def run(cwd, *args, env=None):
    return subprocess.check_output(args, cwd=cwd, env=env, stderr=subprocess.STDOUT).decode().strip()


def git(repo,*args,env=None):
    return run(repo,"git",*args,env=env)


def load(root,path):
    return json.loads((root/path).read_text())


def put(root,path,text):
    p=root/path; p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text)


def build(repo,out,*args):
    run(repo,sys.executable,"-I",str(SCRIPT),"--repo",str(repo),"--out",str(out),*args)
    return load(out,"manifest.json")


def generated_commit(repo,out,index,parent=None):
    # Same output-only Git plumbing as the workflow; source checkout untouched.
    env=os.environ|{"GIT_INDEX_FILE":str(index),"GIT_DIR":str(repo/".git"),"GIT_WORK_TREE":str(out)}
    git(out,"read-tree","--empty",env=env)
    git(out,"add","-A","-f",env=env)
    tree=git(out,"write-tree",env=env)
    return git(repo,"commit-tree",tree,*(["-p",parent] if parent else []),"-m","Generated test output")


def all_bytes(path):
    return {str(p.relative_to(path)):p.read_bytes() for p in path.rglob('*') if p.is_file()}


class IndexTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.root=Path(self.tmp.name)
        self.repo=self.root/"source";self.repo.mkdir()
        git(self.repo,"init","-b","main")
        git(self.repo,"config","user.email","test@example.invalid")
        git(self.repo,"config","user.name","Test")
        put(self.repo,"README.md","# Atlas\nCross-cutting study\n")
        put(self.repo,"research/chapter18/README.md","# Contact\nC18.47: Cancellation along Witt arc.\n"+"\n".join("Sparse Frobenius coefficient recovery "+str(i) for i in range(90))+"\n")
        put(self.repo,"research/chapter18/old.md","# Renamable\nUnique payload that will be preserved in the moved file.\n")
        put(self.repo,"research/chapter18/remove.md","# Delete me\n")
        put(self.repo,"lean/WittCarryAtlas/Contact.lean","namespace Atlas\n\ntheorem jet_contact (n : Nat) : n = n := rfl\n\nend Atlas\n")
        put(self.repo,"research/audit.tex","\\section{Audit}\nCertificate\n")
        put(self.repo,"research/chapter18/check.py","print('not a prose passage')\n")
        put(self.repo,"lean/.lake/packages/dependency/Some.lean","theorem hidden_dependency : True := trivial\n")
        put(self.repo,"data.dat","binary metadata only")
        git(self.repo,"add","-A");git(self.repo,"commit","-m","Baseline")
        self.base=git(self.repo,"rev-parse","HEAD")

    def tearDown(self):self.tmp.cleanup()

    def test_full_index_and_determinism(self):
        out=self.root/"a"; m=build(self.repo,out)
        self.assertEqual(m["sha"],self.base)
        self.assertEqual(m["source"],"berXpert/witt-carry-atlas")
        self.assertEqual(m["documents"],6)
        self.assertEqual(m["declarations"],1)
        self.assertEqual(len(m["files"]),9)
        file={x["path"]:x for x in m["files"]}
        self.assertEqual(file["research/chapter18/check.py"]["kind"],"Inventory")
        self.assertEqual(file["lean/.lake/packages/dependency/Some.lean"]["lines"],0)
        self.assertEqual(file["research/chapter18/README.md"]["chapter"],"18")
        self.assertIn("jet_contact",file["lean/WittCarryAtlas/Contact.lean"]["names"])
        chunks=[]; catalog=[]
        for kind,field,tail in (("shards","chunks",chunks),("catalogs","entries",catalog)):
            for shard in m[kind]:
                data=(out/shard["path"]).read_bytes()
                self.assertEqual(len(data),shard["bytes"])
                self.assertLessEqual(len(data),1_500_000)
                self.assertEqual(hashlib.sha256(data).hexdigest(),shard["sha256"])
                p=json.loads(data);self.assertEqual(p["sha"],self.base)
                self.assertEqual(len(p[field]),shard["count"])
                tail.extend((shard["path"],c) for c in p[field])
        self.assertEqual(len(chunks),m["chunks"])
        self.assertEqual(len(chunks),len(catalog))
        index={(c["path"],c["first"],c["last"]):(sp,c) for sp,c in chunks}
        coverage={}
        for _,cat in catalog:
            k=(cat["path"],cat["first"],cat["last"])
            sp,c=index[k];self.assertEqual(cat["shard"],sp)
            self.assertEqual(cat["title"],c["title"])
            self.assertLessEqual(len(cat["keywords"]),48)
            self.assertLessEqual(len(cat["excerpt"]),220)
            lines=(self.repo/c["path"]).read_text().splitlines()
            self.assertEqual(c["content"],"\n".join(lines[c["first"]-1:c["last"]]))
            coverage.setdefault(c["path"],set()).update(range(c["first"],c["last"]+1))
        for path,covered in coverage.items(): self.assertEqual(covered,set(range(1,file[path]["lines"]+1)))
        self.assertTrue(any("frobenius" in c["keywords"] for _,c in catalog))
        self.assertTrue(any("c18.47" in c["keywords"] for _,c in catalog))
        self.assertTrue(any("jet_contact" in c["names"] for _,c in chunks))
        second=self.root/"b"; build(self.repo,second)
        self.assertEqual(all_bytes(out),all_bytes(second))
        # Working-tree edits cannot alter the commit-pinned corpus.
        put(self.repo,"README.md","Uncommitted mutation\n")
        third=self.root/"c";build(self.repo,third)
        self.assertEqual(all_bytes(out),all_bytes(third))
        self.assertEqual(m["receipts"][0]["kind"],"bootstrap")
        self.assertEqual(m["receipts"][0]["changedCount"],9)

    def test_catches_up_all_first_parent_commits(self):
        a=self.root/"a"; first=build(self.repo,a)
        old=generated_commit(self.repo,a,self.root/"a.idx")
        git(self.repo,"checkout","-b","science")
        put(self.repo,"research/chapter18/new.md","# Added on branch\n")
        git(self.repo,"mv","research/chapter18/old.md","research/chapter18/moved.md")
        git(self.repo,"rm","research/chapter18/remove.md")
        git(self.repo,"add","-A");git(self.repo,"commit","-m","Branch research")
        side=git(self.repo,"rev-parse","HEAD")
        git(self.repo,"checkout","main")
        put(self.repo,"README.md","# Atlas\nA direct correction\n")
        git(self.repo,"add","-A");git(self.repo,"commit","-m","Direct edit")
        direct=git(self.repo,"rev-parse","HEAD")
        git(self.repo,"merge","--no-ff","science","-m","Integrate research")
        merge=git(self.repo,"rev-parse","HEAD")
        put(self.repo,"research/chapter18/new.md","# Added on branch\nFollow-up\n")
        git(self.repo,"add","-A");git(self.repo,"commit","-m","Follow-up")
        latest=git(self.repo,"rev-parse","HEAD")
        b=self.root/"b"; m=build(self.repo,b,"--previous",old)
        self.assertEqual(m["sha"],latest)
        self.assertEqual([r["sha"] for r in m["receipts"]],[self.base,direct,merge,latest])
        self.assertNotIn(side,[r["sha"] for r in m["receipts"]])
        self.assertEqual(m["receipts"][2]["parent"],direct)
        self.assertEqual(m["receipts"][2]["counts"],{"added":1,"modified":0,"deleted":1,"renamed":1,"other":0})
        orig=first["receipts"][0]["path"]
        self.assertEqual((a/orig).read_bytes(),(b/orig).read_bytes())
        detailed=load(b,m["receipts"][2]["path"])["changes"]
        rename=next(c for c in detailed if c["status"]=="renamed")
        self.assertEqual(rename["oldPath"],"research/chapter18/old.md")
        self.assertEqual(rename["path"],"research/chapter18/moved.md")
        self.assertEqual(rename["oldSha"],rename["newSha"])
        deleted=next(c for c in detailed if c["status"]=="deleted")
        self.assertIsNone(deleted["newSha"])
        # First deployment after the dashboard baseline must catch up every
        # intervening commit even if no generated branch exists yet.
        first_publish=self.root/"initial-catchup"; build(self.repo,first_publish,"--bootstrap-base",self.base)
        self.assertEqual(all_bytes(b),all_bytes(first_publish))
        with self.assertRaises(subprocess.CalledProcessError) as ctx:
            build(self.repo,self.root/"bad-bootstrap","--bootstrap-base",side)
        self.assertIn("refusing rewrite",ctx.exception.output.decode())
        newer=generated_commit(self.repo,b,self.root/"b.idx",old)
        c=self.root/"c"; build(self.repo,c,"--previous",newer)
        self.assertEqual(all_bytes(b),all_bytes(c))
        self.assertEqual(git(self.repo,"rev-parse","HEAD"),latest)
        self.assertEqual(git(self.repo,"status","--porcelain"),"")
        # Refuse history rewrites and stale main builds, retaining old output.
        with self.assertRaises(subprocess.CalledProcessError) as ctx:
            build(self.repo,self.root/"diverged","--sha",self.base,"--previous",newer)
        self.assertIn('refusing rewrite',ctx.exception.output.decode())


if __name__ == "__main__":
    unittest.main()
