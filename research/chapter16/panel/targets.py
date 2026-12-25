from roots import base, neg
for row in (base/'panel/frozen.txt').read_text().splitlines():
    w = row.split()[0]
    print(w)
    print(neg(w))
