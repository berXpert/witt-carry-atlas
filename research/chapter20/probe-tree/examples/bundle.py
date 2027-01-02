"""Assemble the portable demo from the local offline wheels and checkpoints."""
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED


START = """# Try wittprobe

Use a Python 3.10+ environment with PyTorch and NumPy. With those two dependencies already installed the following runs offline.

~~~sh
python3 -m pip install --no-index --no-deps wheels/*.whl
python3 -B -m examples.demo --mixed --prompt "What is thy name?"
python3 -B -m examples.report
python3 -B -m unittest discover -s tests -v
~~~

Add `--width 1048576` to the demo to fit a million-wide operator. Allow several GiB of free RAM. The demo creates a shuffled reference, exposes only products to the solver and checks held-out answers. The mixed-rank option runs a separate width-512 example. The two small character models generate 32 characters each. They are research checkpoints and can repeat text.

README.md describes the API. FINDINGS.md includes comparisons, assumptions and full training instructions. The package source is included under source/. The larger training replay needs the earlier packages and checkpoints. The included demo and tests do not.
"""


def build():
    for p in Path(".").glob("*.md"):
        for url in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            target = url.split("#")[0]
            if target and not target.startswith("https"):
                assert Path(target).exists(),(p,target)
    for path in Path("results").glob("*.json"):
        json.loads(path.read_text())
    siblings = Path("../../../..")
    packages = {"wittrank":"rank-lm","witttree":"rank-tree","witthier":"learn-tree","wittprobe":None}
    with ZipFile("dist/wittprobe-demo.zip","w",compression=ZIP_DEFLATED) as bundle:
        bundle.writestr("START.md",START)
        for package,folder in packages.items():
            base = Path(__file__).resolve().parents[2]/folder if folder else Path(".")
            if folder and not base.is_dir():
                base = siblings/f"witt-vela-{folder}"/"research/chapter20"/folder
            wheel = base/"dist"/f"{package}-0.1.0-py3-none-any.whl"
            bundle.write(wheel,"wheels/"+wheel.name)
        for variant in ("interleave","interleave_random"):
            bundle.write(f"dist/rewire-tree-{variant}-35.pt")
        for pattern in ("*.md","results/*.json","examples/*.py","tests/*.py"):
            for path in sorted(Path(".").glob(pattern)):
                bundle.write(path)
        for pattern in ("wittprobe/*.py","pyproject.toml","setup.cfg","README.md"):
            for path in sorted(Path(".").glob(pattern)):
                bundle.write(path,"source/"+str(path))


if __name__=="__main__":
    build()
