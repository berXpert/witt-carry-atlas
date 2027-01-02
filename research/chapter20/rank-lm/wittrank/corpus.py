"""Fixed Tiny Shakespeare split and causal prefix/continuation windows."""
from hashlib import sha256
from operator import index
from pathlib import Path


SOURCE = "https://raw.githubusercontent.com/karpathy/char-rnn/master/data/tinyshakespeare/input.txt"
SHA256 = "86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed"


def verify(data, expected=SHA256):
    digest = sha256(data).hexdigest()
    if expected is not None and digest != expected:
        raise ValueError(f"unexpected corpus SHA-256 {digest}, expected {expected}")
    return digest


def _positive(n):
    n = index(n)
    if n < 1:
        raise ValueError("batch size and context must be positive")
    return n


class Corpus:
    """Use contiguous 90%, 5%, 5% splits of UTF-8 text, preserving newlines.

    The default checksum pins the benchmark. For other local text supply its
    own expected_sha256 or explicitly use None. No automatic network access.
    At length c, the encoder sees x[0:c], decoder inputs are x[c-1:2c-1],
    and each decoder position predicts the next character x[c:2c].
    """

    def __init__(self, path="dist/shakespeare.txt", context=32, *, expected_sha256=SHA256):
        import torch

        self.context = _positive(context)
        raw = Path(path).read_bytes()
        self.sha256 = verify(raw, expected_sha256)
        text = raw.decode("utf-8")
        n = len(text)
        a, b = (9*n)//10, (19*n)//20
        if min(a, b-a, n-b) < 2*self.context:
            raise ValueError("every split needs a full source and target window")
        self.alphabet = "".join(sorted(set(text[:a])))
        self.vocab = len(self.alphabet)
        ids = {char: i for i, char in enumerate(self.alphabet)}
        if set(text[a:]).difference(ids):
            raise ValueError("held-out text contains symbols absent from training")
        # Build independent stores so no possible window can cross a split.
        self.train, self.valid, self.test = (
            torch.tensor([ids[c] for c in s], dtype=torch.long, device="cpu")
            for s in (text[:a], text[a:b], text[b:])
        )

    def _windows(self, split, starts):
        import torch

        c = self.context
        samples = split[starts[:, None] + torch.arange(2*c, device="cpu")]
        return samples[:, :c], samples[:, c-1:2*c-1], samples[:, c:]

    def batch(self, size, generator):
        """Sample training windows uniformly with replacement, using a CPU RNG."""
        import torch

        high = len(self.train) - 2*self.context + 1
        starts = torch.randint(high, (_positive(size),), generator=generator, device="cpu")
        return self._windows(self.train, starts)

    def batches(self, split, size=64):
        """Score complete nonoverlapping target windows, retaining the last partial batch."""
        import torch

        if split not in ("valid", "test"):
            raise ValueError("evaluation split must be valid or test")
        data = self.valid if split == "valid" else self.test
        c = self.context
        starts = torch.arange(0, len(data)-2*c+1, c, device="cpu")
        for rows in starts.split(_positive(size)):
            yield self._windows(data, rows)
