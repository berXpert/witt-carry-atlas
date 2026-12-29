"""PYTHONPATH=k11:k10:k9:k8:k7:k5. The six signed ratio trits are retained."""
from functools import lru_cache
from pathlib import Path
import json
import contact
import contact23


@lru_cache(None)
def lookup():
    return json.loads(Path(__file__).with_name('keys.json').read_text())


def save(A,B):
    return lookup()[contact.measure(A,B)]


def decode(saved,suffix,legacy=False):
    return contact23.decode(('small',saved),suffix,legacy)
