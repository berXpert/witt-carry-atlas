set -eu
if [[ -f run184.sh ]]; then bash run184.sh; fi
python -c 'import numpy as n; n.save("new112.npy",n.loadtxt("graph112.txt",dtype=int))'
python join112.py
if [[ ${DEEP:-0} == 1 ]]; then
  g++ -O3 quick112.cpp -lgmpxx -lgmp -o quick112
  for arg in 'quick112 base 200000 80000' 'quick112 small 110000 50000' 'quick112 hard 405000 162000'; do
    set -- $arg
    ./"$1" 0 "$3" <"$2.in" >fresh112
    cmp fresh112 "$2.0"
    ./"$1" 1 "$4" <"$2.in" >fresh112
    cmp fresh112 "$2.1"
  done
  if [[ -f trace624.py ]]; then python build112.py; fi

fi
python census112.py
python growth112.py
python reverse112.py
python delay112.py
