"""Compute local A rows, report time and SHA-256 of the ascending trits."""
import argparse
import hashlib
import resource
import subprocess
import sys
import time


def replay(driver, a, b, c, cap):
    word = "1"*a + "2" + "1"*b + "2"
    start = time.perf_counter()
    out = subprocess.check_output([driver, word, str(c), str(cap)])
    elapsed = time.perf_counter() - start
    if not out.endswith(b"\n") or len(out) != cap+2 or out[:-1].strip(b"012"):
        raise ValueError("invalid trit output")
    row = out[:-1]
    first = row.lstrip(b"0")
    order = len(row)-len(first) if first else f">{cap}"
    sign = {b"": "?", b"1": "+", b"2": "-"}[first[:1]]
    digest = hashlib.sha256(row).hexdigest()
    print(a, b, word, c, cap, order, sign, f"{elapsed:.3f}", digest,
          sep="\t", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("driver")
    parser.add_argument("--shell", type=int, choices=[8, 14, 20, 26])
    args = parser.parse_args()
    print("a\tb\tword\tcenter\tinclusive_cap\torder\tsign\tseconds\tsha256",
          flush=True)
    for total, cap in [(8, 432), (14, 11664), (20, 314928), (26, 8503056)]:
        if args.shell is not None and args.shell != total:
            continue
        for a in range(5, total, 6):
            for center in (0, 1):
                replay(args.driver, a, total-a, center, cap)
    print("child max RSS (native units)",
          resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss, file=sys.stderr)


if __name__ == "__main__":
    main()
