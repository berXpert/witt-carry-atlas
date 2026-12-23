"""Check the data used by the movie and the streams in the final MP4."""
import csv
import json
import subprocess
from fractions import Fraction
from pathlib import Path

here = Path(__file__).resolve().parent
with (here / "../ternary/pairs/attainable-pairs.csv").open() as f:
    rows = list(csv.DictReader(f))
pairs = {(int(r["d"]), int(r["e"])): r["interior"] for r in rows}
assert len(rows) == len(pairs) == 903
assert all(1 <= min(p) <= max(p) <= 243 for p in pairs)
assert all((7*i, 8*i) not in pairs for i in range(1, 9))
assert pairs[63, 72] == "10220011"
assert Fraction(72, 63) == Fraction(8, 7)
print("Verified all 903 plotted pairs and the nine steps in the table.")

info = json.loads(subprocess.check_output([
    "ffprobe", "-v", "error", "-show_streams", "-of", "json",
    here / "Witt-Carry-Atlas-4K.mp4",
]))
video, audio = info["streams"]
assert (video["width"], video["height"]) == (3840, 2160)
assert video["codec_name"] == "h264" and video["pix_fmt"] == "yuv420p"
assert Fraction(video["avg_frame_rate"]) == 24
assert int(video["nb_frames"]) == 1152
assert audio["codec_name"] == "aac" and audio["channels"] == 2
assert int(audio["sample_rate"]) == 48000
assert all(abs(float(s["duration"]) - 48) < .001 for s in (video, audio))
print("Verified 48 seconds, 1152 UHD frames at 24 fps and stereo AAC.")
