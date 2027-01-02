"""Create a local distribution with the five previous wheels, demos and records."""
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED


START = """# wittplan

See README.md for the API and FINDINGS.md for benchmarks and limitations.
The core demo and tests work offline in an environment with NumPy and PyTorch.

~~~sh
python3 -m pip install --no-index --no-deps wheels/*.whl
python3 -B -m examples.demo --plan
python3 -B -m examples.report
python3 -B -m unittest discover -s tests -v
~~~

See SCALE.md to run the optional student checkpoints with upstream nanochat.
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
    with ZipFile("dist/wittplan-demo.zip","w",compression=ZIP_DEFLATED) as z:
        z.writestr("START.md",START)
        for pkg in ("wittrank","witttree","witthier","wittprobe","wittalgebra","wittplan"):
            base = Path("dist") if pkg=="wittplan" else Path("dist/wheels")
            name = pkg+"-0.1.0-py3-none-any.whl"
            z.write(base/name,"wheels/"+name)
        for model in ("scale-balanced-35","scale-balancedquarter-35","scale-balancedeighth-35","scale-balanced-300-35"):
            z.write("dist/"+model+".pt")
        for pattern in ("*.md","results/*.json","examples/*.py","tests/*.py"):
            for path in sorted(Path(".").glob(pattern)):
                if path.suffix==".md":
                    z.writestr(str(path),path.read_text().replace("](wittplan/","](source/wittplan/"))
                else:
                    z.write(path)
        for pattern in ("wittplan/*.py","pyproject.toml","setup.cfg","README.md"):
            for path in sorted(Path(".").glob(pattern)):
                z.write(path,"source/"+str(path))


if __name__=="__main__":
    main()
