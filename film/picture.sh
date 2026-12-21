#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
bash build.sh
./atlas 3840 0 1152 1 | ffmpeg -v error -y -f rawvideo -pixel_format bgra \
  -video_size 3840x2160 -framerate 24 -i - -vf 'scale=out_color_matrix=bt709,format=yuv420p' \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 \
  -c:v libx264 -preset veryfast -crf 15 -g 48 -threads 8 picture.mp4
