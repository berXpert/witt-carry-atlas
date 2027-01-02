"""Create a local distribution with the four previous wheels, demos and records."""
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED


START = """# wittalgebra

See README.md for the API and FINDINGS.md for benchmarks and limitations.
The core demo and tests work offline in an environment with NumPy and PyTorch.

~~~sh
python3 -m pip install --no-index --no-deps wheels/*.whl
python3 -B -m examples.demo
python3 -B -m examples.observe_demo
python3 -B -m examples.report
python3 -B -m unittest discover -s tests -v
~~~

See NANOCHAT.md to run the optional second checkpoint with upstream nanochat.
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
    with ZipFile("dist/wittalgebra-demo.zip","w",compression=ZIP_DEFLATED) as z:
        z.writestr("START.md",START)
        for pkg in ("wittrank","witttree","witthier","wittprobe","wittalgebra"):
            base = Path("dist") if pkg=="wittalgebra" else Path("dist/wheels")
            name = pkg+"-0.1.0-py3-none-any.whl"
            z.write(base/name,"wheels/"+name)
        for model in ("observe-35","nano-35"):
            z.write("dist/"+model+".pt")
        for pattern in ("*.md","results/*.json","examples/*.py","tests/*.py"):
            for path in sorted(Path(".").glob(pattern)):
                z.write(path)
        for pattern in ("wittalgebra/*.py","pyproject.toml","setup.cfg","README.md"):
            for path in sorted(Path(".").glob(pattern)):
                z.write(path,"source/"+str(path))


if __name__=="__main__":
    main()
