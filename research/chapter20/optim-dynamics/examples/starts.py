"""Parameter digests in canonical coordinates."""
from hashlib import sha256


SEEDS = (35,58,81,104,127,150)


def digest(m):
    h = sha256()
    for k,p in m.named_parameters():
        h.update(k.encode())
        h.update(p.detach().numpy().tobytes())
    return h.hexdigest()
