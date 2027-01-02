"""Run python examples/get_text.py --download to obtain the pinned text.

With no flag, only verify an existing file. An existing mismatch is never
overwritten. Training and evaluation read the local file without fetching it.
"""
import argparse
from pathlib import Path
import sys
from urllib.request import urlopen

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from wittrank.corpus import SOURCE, verify


def get_text(path, *, download=False):
    path = Path(path)
    if path.exists():
        data = path.read_bytes()
    else:
        if not download:
            raise FileNotFoundError(f"missing {path}, use --download to obtain the corpus")
        with urlopen(SOURCE, timeout=45) as response:
            data = response.read(2_000_000)
        verify(data)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as f:
            f.write(data)
    return verify(data), len(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--path", type=Path, default=Path("dist/shakespeare.txt"))
    parser.add_argument("--download", action="store_true")
    args = parser.parse_args()
    digest, size = get_text(args.path, download=args.download)
    print(args.path, size, "bytes, SHA-256", digest)
