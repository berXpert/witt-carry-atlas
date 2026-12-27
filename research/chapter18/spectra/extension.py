"""Finite checks only. Supply path to a compiled exploration/fast_suffix.cpp."""
from subprocess import check_output
import sys

from audit import contacts, first, load


def main(driver):
    graph, _, paths = load()
    words = []
    for i, path in paths.items():
        if graph[i][:2] != (16, 32):
            continue
        for digit in (1, 2):
            if graph[graph[i][2+digit]][:2] == (52, 48):
                for end in ("0011", "0022"):
                    words.append(path + str(digit) + end)
    assert words
    request = "".join(f"{w} {cap} 2\n" for word in words for w, cap in
                      [(word[:-5], 32), (word[:-4], 52), (word, 294)])
    lines = check_output([driver], input=request, text=True).splitlines()
    assert len(lines) == 3*len(words)
    print("alpha beta lambda J I coeff rho word")
    for i, word in enumerate(words):
        for offset, (d, e, cap) in enumerate([(16, 32, 32), (52, 48, 52), (252, 288, 294)]):
            A, B = (list(map(int, s)) for s in lines[3*i+offset].split())
            assert len(A) == len(B) == cap+1 and (first(A)[0], first(B)[0]) == (d, e)
        for record in contacts(A, B, 252, 288, 6):
            print(*record, word)


if __name__ == "__main__":
    if not __debug__:
        sys.exit("enable assertions")
    main(sys.argv[1])
