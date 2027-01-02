"""Create a local distribution with the seven previous wheels, demos and records."""
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED


START = """# wittmove

See README.md for the API and FINDINGS.md for benchmarks and limitations.
The core demo and tests work offline in an environment with NumPy, PyTorch and SciPy.

~~~sh
python3 -m pip install --no-index --no-deps wheels/*.whl
python3 -B -m examples.demo
python3 -B -m examples.report
python3 -B -m unittest discover -s tests -v
~~~

See README.md to run the optional checkpoints with upstream nanochat.
No corpus or third-party nanochat code is bundled. The new package source is
under source/. The earlier research packages are supplied as wheels.
"""


def main():
    for doc in Path(".").glob("*.md"):
        for url in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
            target = url.split("#")[0]
            if target and not target.startswith("https"):
                assert Path(target).exists(),(doc,target)
    for path in Path("results").glob("*.json"):
        json.loads(path.read_text())
    with ZipFile("dist/wittmove-demo.zip","w",compression=ZIP_DEFLATED) as z:
        z.writestr("START.md",START)
        for pkg in ("wittrank","witttree","witthier","wittprobe","wittalgebra","wittplan","wittlearn","wittmove"):
            base = Path("dist") if pkg=="wittmove" else Path("dist/wheels")
            name = pkg+"-0.1.0-py3-none-any.whl"
            z.write(base/name,"wheels/"+name)
        for model in ("move-pairs-35","initial-300-50-35","rank-release-24-35",
                      "large-pairs-35"):
            z.write("dist/"+model+".pt")
        z.write("dist/large-vocab.json")
        for pattern in ("*.md","results/*.json","examples/*.py","tests/*.py"):
            for path in sorted(Path(".").glob(pattern)):
                if path.suffix==".md":
                    z.writestr(str(path),path.read_text().replace("](wittmove/","](source/wittmove/"))
                else:
                    z.write(path)
        for pattern in ("wittmove/*.py","pyproject.toml","setup.cfg","README.md"):
            for path in sorted(Path(".").glob(pattern)):
                z.write(path,"source/"+str(path))


if __name__=="__main__":
    main()
