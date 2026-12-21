"""An original miniature for felt keys, glass, low strings and mechanical foley."""
import wave
import numpy as np

rate = 48000
size = rate * 48
mix = np.zeros((size, 2))
rng = np.random.default_rng(10220011)
tau = 2 * np.pi


def timebase(length):
    return np.arange(round(rate * length)) / rate


def put(start, samples, pan=0):
    i = round(rate * start)
    n = min(size - i, len(samples))
    if n > 0:
        mix[i:i+n] += samples[:n, None] * np.sqrt([.5-.48*pan, .5+.48*pan])


def hz(midi):
    return 440 * 2 ** ((midi - 69) / 12)


def bell(start, midi, gain=.12, pan=.14, length=2.1):
    t = timebase(length)
    a = tau * hz(midi) * t
    v = (np.sin(a) + .27*np.sin(a*2.004)*np.exp(-4*t)
         + .19*np.sin(a*3.013)*np.exp(-8*t)
         + .12*np.sin(a*5.29)*np.exp(-16*t))
    put(start, gain*v*np.exp(-6*t/length)*(1-np.exp(-230*t)), pan)


def strings(start, duration, notes, intensity):
    t = timebase(duration)
    env = np.sin(np.pi*t/duration)**1.38
    for k, note in enumerate(notes):
        f = hz(note)
        for side in (-1, 1):
            angle = tau*f*(1+.0017*side)*t + .051*np.sin(t*25+note)
            v = np.sin(angle) + .23*np.sin(angle*2+.7) + .13*np.sin(angle*3+.3)
            v += .064*np.sin(angle*5)*np.sin(3*t)
            put(start, intensity*(.047 if k else .065)*env*v, side*.63)


def click(start, power=1, pan=-.34):
    t = timebase(.21)
    noise = rng.normal(size=len(t))
    body = np.sin(tau*(92*t-49*t*t+.37*(1-np.exp(-90*t))))
    put(start, power*(.21*body*np.exp(-25*t)+.067*noise*np.exp(-126*t)), pan)
    put(start+.035, power*.061*np.sin(tau*810*t)*np.exp(-61*t), pan)


def slide(start, duration, lo, hi, gain=.07, pan=0):
    t = timebase(duration)
    a = tau*(lo*t+(hi-lo)*t*t/(2*duration))
    put(start, gain*np.sin(np.pi*t/duration)**2*(np.sin(a)+.23*np.sin(2.01*a)), pan)


def air(start, duration, gain, pan):
    t = timebase(duration)
    noise = rng.normal(size=len(t))
    soft = np.convolve(noise, np.hanning(95)/6, mode='same')
    put(start, soft*np.sin(np.pi*t/duration)**3*gain, pan)


# A three-note figure returns at different scales.
for start, duration, chord, amp in [
    (0, 5.4, [38, 57, 62, 64, 69], .84),
    (3.5, 5.5, [35, 54, 62, 66], .77),
    (7, 5.7, [31, 50, 59, 62, 69], .78),
    (10.8, 5.4, [33, 52, 57, 62, 64], .8),
    (14.2, 5.6, [35, 54, 57, 62, 69], .78),
    (18, 4.8, [31, 50, 59, 62, 66], .86),
    (21.32, 4.2, [30, 49, 55, 58], .68),
    (25.1, 4.5, [28, 52, 59, 66], .82),
    (27.1, 5.6, [33, 52, 57, 62, 64], .91),
    (31.58, 5.6, [38, 54, 57, 62, 69], 1.12),
    (34.66, 5.7, [35, 54, 62, 64, 69], .82),
    (38, 5.4, [31, 50, 59, 62, 69], .87),
    (40.5, 4.3, [33, 52, 61, 64, 69], .74),
    (42.38, 5.62, [26, 50, 57, 62, 66, 76], 1.04),
]:
    strings(start, duration, chord, amp)

for beat, melody in [
    (.88, [62, 69, 76, 0, 74, 0, 69, 66, 64, 0, 62]),
    (6.5, [66, 69, 74, 0, 71, 0, 66, 0, 62]),
    (11, [59, 62, 69, 0, 64, 0, 0, 57, 66, 0, 74, 0, 71, 0, 69]),
    (18.95, [62, 69, 76, 0, 74, 0, 73]),
    (24.72, [59, 0, 64, 66, 0, 69]),
    (36.08, [74, 71, 69, 0, 66, 64, 62]),
    (40.45, [62, 69, 76, 0, 73, 0, 74, 69, 66, 0, 62]),
]:
    for i, m in enumerate(melody):
        if m:
            bell(beat+i*.49, m, .137 if i % 2 == 0 else .092, -.27+.18*(i % 4))

# Contact and recoil, in sync with the posing animation.
for i in range(10):
    at = .4 + (i+1)*.49
    click(at, .44+.11*(i%2))
    slide(at-.31, .25, 230, 390, .019, -.45)
for at in [5.78, 12.72, 20.64, 26.67, 34.1, 38.93]:
    air(at, .76, .026, -.14)
for i in range(3):
    bell(6.61+.22*i, [78, 81, 86][i], .043, .53, .86)
for at, midi in [(14.8, 81), (16.58, 78)]:
    bell(at, midi, .068, .57)
for at in [22.41, 28.21, 33.74]:
    click(at, 1.21, -.12)
    slide(at-.43, .38, 348, 157, .036, -.34)
slide(22.41, .75, 455, 119, .123)
slide(22.68, .59, 315, 92, .065)
bell(22.44, 40, .172)
slide(25.53, .37, 305, 622, .041, -.54)
slide(25.85, .25, 521, 816, .032, -.54)

for j, note in enumerate([50, 57, 62, 64, 66, 69, 74, 76, 81]):
    at = 28.23 + j*.5
    click(at, .55, .07)
    bell(at, note, .15, -.21+.083*j, 1.48)
    bell(at+.246, note+12, .048, .31, .45)
    bell(at, 33 if j < 8 else 38, .105, 0, .86)
air(30.7, 2.3, .045, .17)
for j, note in enumerate([38, 57, 62, 66, 69, 74, 81, 86]):
    bell(32.24+.066*j, note, .168-j*.011, .6-.15*j, 3.3)
slide(32.93, .53, 345, 795, .049, -.49)
for j, digit in enumerate("10220011"):
    bell(34.69+.095*j, [69, 74, 78][int(digit)], .082, .21+j*.06, .51)
for i in range(44):
    bell(39.56+i*.054, rng.choice([74, 78, 81, 83, 86, 90, 93]), .029, rng.uniform(-.68,.81), .58)
for j, note in enumerate([38, 57, 62, 69, 76, 86]):
    bell(43.47+j*.145, note, .129-j*.01, .46-j*.17, 4.36)

# A short stereo reflection field and a long, quiet tail.
dry = mix.copy()
for tap in range(60):
    offset = round(rate*(.067 + .037*tap + rng.uniform(-.013,.013)))
    mix[offset:] += dry[:-offset, ::-1 if tap % 2 else 1]*.115*np.exp(-tap/16)
mix *= np.minimum(1, np.arange(size)[::-1]/(rate*1.32))[:, None]
mix = np.tanh(mix*1.83)
mix *= .88/np.max(np.abs(mix))
with wave.open("score.wav", "wb") as file:
    file.setparams((2, 2, rate, size, 'NONE', ''))
    file.writeframes(np.int16(mix*32767).tobytes())
