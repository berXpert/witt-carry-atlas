# Witt Carry Atlas · The Search for 8/7

A 48-second animated short for an Apple silicon Mac. The surveyor finds that
the ratio survives even though its smallest integer pair is impossible.
An original synthesized score follows the steps of the search. All exposition
is on screen.

The local master is [Witt-Carry-Atlas-4K.mp4](Witt-Carry-Atlas-4K.mp4).
The repository keeps the source and ignores the generated media.

## Reproduce

Start at the repository root. The production Mac used an M1 Pro with
Metal 4 support, macOS 27.2.1, Clang with the macOS SDK, the system
Baskerville, Avenir Next and Menlo fonts, Python 3 with NumPy, and FFmpeg
with libx264, AAC and ffprobe. Run on macOS 26 or newer with a Metal 4
device and SDK. No precompiled shader library or external artwork is needed.

```sh
cd film
bash picture.sh
bash finish.sh
```

The first script builds the program and streams full-size BGRA frames
directly into the encoder. The second synthesizes the music and effects,
muxes the master, checks the data and stream metadata, and decodes the
entire file for errors. Both scripts replace their generated outputs.
For a quick review with the same frame numbers and timing, use

```sh
bash build.sh
./atlas 960 0 1152 1 | ffmpeg -y -f rawvideo -pixel_format bgra \
  -video_size 960x540 -framerate 24 -i - -pix_fmt yuv420p dailies.mp4
```

The four arguments are width (multiple of 16), first frame, exclusive end
and stride. A frame lasts 1/24 second.

## Design and edit

| Seconds | Action and camera |
| --- | --- |
| 0–6 | Track the surveyor across the deck, easing to a stop by the reader. |
| 6–13 | Push in as the surveyor introduces the three digits and the last coordinate. |
| 13–21 | Arc out to see the two measurements and the hand gesture. |
| 21–27 | Follow the first press down, hold on the failed pair, then rise with the head. |
| 27–34.5 | Advance with the scale changes and pull back for the jump on nine. |
| 34.5–39.5 | Hold on the eight digits and the reduction of 72/63. |
| 39.5–48 | Retreat to reveal the finite atlas alongside the general theorem. |

Review used timed frame sequences from the preview and closer inspection of
the action beats. Changes included the final stride and hand placement,
delayed recoil, more room above the character, earlier equation timing and
a longer pause between failure and the next press.

`main.mm` compiles Metal shading language at runtime using MTL4Compiler,
creates a Metal 4 command queue, allocator, argument table and residency set,
and builds a bounding volume hierarchy per frame. `action.hpp` poses the
articulated character, solves the elbow and knee bends, and choreographs the
camera. `lens.metal` intersects analytic surfaces in compute shaders.
Each surface pixel samples three short paths with a stochastic diffuse or
glossy bounce and shadow rays toward a finite angular light. Environment
highlights and the reader glow are art-directed. A geometry-aware filter
reduces sampling noise before bloom and tone mapping. Some grain remains,
particularly in glossy reflections. `titles.hpp` composites Core Text
and plots the actual CSV. `score.py` generates the stereo soundtrack.

## Mathematical sources

The integrated base was `16d935a39e786cb22c72902163b2bfb566458902`.
The [experiment](../README.md#the-experiment) uses Witt addition over
F₃[t], with the digits in low-to-high order. The input [t] is (t, 0, …).
The final coordinate U(w) gives d by its first nonzero exponent. Appending
a zero gives e by the first nonzero exponent of U(w0) − U(w).

From the repository root, reproduce the nine displayed tests with

```sh
(cd ternary/pairs && python3 query.py 7,8 14,16 21,24 28,32 35,40 42,48 49,56 56,64 63,72 w=10220011)
```

The first eight pairs fail. The ninth has witness `10220011`.
[Milestone 08.2](../lean/STATUS.md#milestone-082-results) certifies the
minimum multiplier across all word lengths. The final chart shows the
903 distinct [tabulated pairs](../ternary/pairs/attainable-pairs.csv)
with both coordinates from 1 through 243 inclusive. Gold marks (63, 72).
The claim for every rational at least one comes from the separate
[Lean realization theorem](../lean/WittCarryAtlas/Ratios/Realization.lean).
No changes to the research or Lean sources are required.
