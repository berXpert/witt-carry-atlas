"""Adapt the scratch driver for the wider window and five previous rows."""
from pathlib import Path

text = Path('wide.cpp').read_text()
for old, new in [
    ("12'754'584", "22'320'522"),
    ("Wide(1)<<119", "Wide(1)<<121"),
    ("c<p[15]", "c<p[16]"),
    ("if (j+1==word.size())", "if (j+5>=word.size() && j<word.size())"),
]:
    assert text.count(old) == 1
    text = text.replace(old, new)
print(text)
