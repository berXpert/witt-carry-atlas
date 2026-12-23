#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 score.py
ffmpeg -loglevel error -y -i picture.mp4 -i score.wav \
  -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart \
  -metadata title="Witt Carry Atlas — The Search for 8/7" \
  -metadata comment="A ternary Witt word, a ninefold scale, and the rational realization theorem." \
  Witt-Carry-Atlas-4K.mp4
python3 verify.py
ffmpeg -v error -xerror -i Witt-Carry-Atlas-4K.mp4 -f null -
