# Reproducing the paired classification

Read witt-pair-classification.md first. Digit strings are in increasing Witt index order. Import them as text, preserving leading zeros. An empty interior is a real witness. In pairs243.txt each line has d, e, and successor indices on 0, 1, 2. Number rows from zero, starting at row zero. Label 244 means strictly above 243. The two smaller graphs use the same convention with their own cutoff plus one.

Python 3.10 or later with assertions enabled suffices for the quick checks. Run in the extracted directory.

~~~sh
python3 query.py 7,8 63,72 d=257 w=1011 w=1022
python3 atlas.py
python3 audit.py
python3 orders.py
python3 ghost.py
~~~

For the full new computations run bash run.sh on Linux with GNU C++17, several GB of RAM and several minutes available. This rebuilds the paired graphs and the new seven- and eight-unit calculations. The independent raw-row comparison uses cutoff 81. The proof note describes the older computations reused for the larger first-order exclusions. The prior folder includes their reports and separate reproduction instructions. Their own historical statements of open questions describe the stage at which each was written. Optional plot.py uses NumPy and Matplotlib.
