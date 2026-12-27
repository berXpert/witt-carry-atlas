"""Certify that the terminal measurements repeat from 132 zeros."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from runpy import run_path

here=Path(__file__).resolve().parent
rows=run_path(str(here.parent/"depth/check.py"))
with TemporaryDirectory() as temp:
    root=Path(temp)
    (root/"rows.hpp").write_text(rows["header"]("758"))
    run(["c++","-std=c++17","-DEX=6","-O3","-I",root,here/"certify.cpp",
         "-o",root/"cert"],check=True)
    run([root/"cert"],check=True)
