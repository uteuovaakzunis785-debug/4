"""Synthesised 120 BPM funky loop + cartoon SFX for the giraffe dance (10 s).

    python music.py out.wav
"""
import sys
import wave
import numpy as np

SR = 44100
DUR = 10.0
N = int(SR * DUR)
BEAT = 0.5
rng = np.random.default_rng(7)


def t_(d):
    return np.arange(int(SR * d)) / SR


def lowpass(x, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty_like(x)
    s = 0.0
    for i, v in enumerate(x):
        s = (1 - a) * v + a * s
        y[i] = s
    return y


def highpass(x, fc):
    return x - lowpass(x, fc)


def place(buf, sig, at, gain=1.0, pan=0.0):
    i = int(at * SR)
    if i >= N:
        return
    sig = sig[: N - i] * gain
    buf[0, i:i + len(sig)] += sig * np.sqrt(0.5 * (1 - pan))
    buf[1, i:i + len(sig)] += sig * np.sqrt(0.5 * (1 + pan))


def note(n):  # midi -> Hz
    return 440.0 * 2 ** ((n - 69) / 12)


def kick():
    t = t_(0.35)
    f = 45 + 110 * np.exp(-t * 30)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 9) * 1.0 + 0.3 * np.sin(ph * 2) * np.exp(-t * 40)


def clap():
    t = t_(0.25)
    nz = highpass(rng.standard_normal(len(t)), 900)
    env = np.exp(-t * 22) * (1 + 0.6 * (np.sin(2 * np.pi * 90 * t) > 0) * (t < 0.03))
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * 0.4
    return (nz * 0.22 * env + body)


def hat(open_=False):
    t = t_(0.18 if open_ else 0.05)
    nz = highpass(rng.standard_normal(len(t)), 6000)
    return nz * np.exp(-t * (18 if open_ else 70)) * 0.09


def bass(freq, d):
    t = t_(d)
    ph = 2 * np.pi * freq * t
    saw = 2 * ((freq * t) % 1) - 1
    sig = 0.55 * saw + 0.6 * np.sin(ph)
    sig = lowpass(sig, 650)
    env = np.minimum(1, t / 0.005) * np.exp(-t * 4.5)
    return sig * env * 0.6


def marimba(freq, d=0.45):
    t = t_(d)
    sig = (np.sin(2 * np.pi * freq * t) + 0.35 * np.sin(2 * np.pi * freq * 4 * t) * np.exp(-t * 30)
           + 0.12 * np.sin(2 * np.pi * freq * 10 * t) * np.exp(-t * 60))
    return sig * np.exp(-t * 7) * np.minimum(1, t / 0.002) * 0.32


def chord_stab(freqs, d=0.22):
    t = t_(d)
    sig = sum(np.sign(np.sin(2 * np.pi * f * t)) * 0.5 + np.sin(2 * np.pi * f * 1.003 * t) for f in freqs)
    sig = lowpass(sig, 2200)
    return sig * np.exp(-t * 14) * np.minimum(1, t / 0.004) * 0.08


def whoosh(d=0.55, up=True):
    t = t_(d)
    nz = rng.standard_normal(len(t))
    # moving band: crude by mixing lowpassed noise with swept cutoff segments
    out = np.zeros_like(nz)
    seg = 256
    a_prev = 0.0
    s = 0.0
    for i0 in range(0, len(nz), seg):
        frac = i0 / len(nz)
        fc = 300 + 5000 * (frac if up else 1 - frac)
        a = np.exp(-2 * np.pi * fc / SR)
        for i in range(i0, min(i0 + seg, len(nz))):
            s = (1 - a) * nz[i] + a * s
            out[i] = s
    env = np.sin(np.pi * t / d) ** 2
    return highpass(out, 200) * env * 0.9


def boing(f0=220, d=0.5, rise=2.2):
    t = t_(d)
    f = f0 * (1 + (rise - 1) * (1 - np.exp(-t * 6))) * (1 + 0.08 * np.sin(2 * np.pi * 14 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + 0.3 * np.sin(2 * ph)) * np.exp(-t * 5) * np.minimum(1, t / 0.005) * 0.28


def pop():
    t = t_(0.08)
    f = 900 - 6000 * t
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 50) * 0.22


def slide_whistle(f0, f1, d):
    t = t_(d)
    f = f0 * (f1 / f0) ** (t / d) * (1 + 0.01 * np.sin(2 * np.pi * 6 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.05) * 0.16


def main(out):
    buf = np.zeros((2, N))
    nbeats = int(DUR / BEAT)
    # chords per bar (4 beats = 2 s): F, Dm, Bb, C, F
    prog = [(53, [65, 69, 72]), (50, [62, 65, 69]), (46, [58, 62, 65]), (48, [60, 64, 67]), (53, [65, 69, 72])]
    for b in range(nbeats):
        tb = b * BEAT
        place(buf, kick(), tb, 0.9)
        if b % 2 == 1:
            place(buf, clap(), tb, 0.55, 0.1)
        for k in range(2):
            place(buf, hat(open_=(k == 1 and b % 4 == 3)), tb + k * BEAT / 2, 0.5 if k else 0.35, -0.3)
        root, ch = prog[min(b // 4, 4)]
        # bass: syncopated 8ths
        # (offset in beats, interval in semitones)
        pat = [(0, 0), (0.75, 12)] if b % 2 == 0 else [(0.5, 7), (0.75, 10)]
        for off, iv in pat:
            place(buf, bass(note(root - 12 + iv), 0.22), tb + off * BEAT, 0.8)
        if b % 2 == 1:
            place(buf, chord_stab([note(n) for n in ch]), tb + BEAT / 2, 1.0, 0.25)
    # playful marimba melody (F major pentatonic), 16th grid
    mel = [72, None, 69, 72, None, 74, 72, None, 77, None, 74, 72, 69, None, 67, 69,
           70, None, 69, 70, None, 74, 70, None, 67, None, 69, 70, 72, None, None, None]
    step = BEAT / 2
    for i in range(int(DUR / step)):
        n = mel[i % len(mel)]
        if n is not None and not (1.95 < i * step < 2.6):
            place(buf, marimba(note(n)), i * step, 1.0, 0.35 * np.sin(i))
    # cartoon SFX synced with the animation
    for at in (1.85, 5.85, 8.85):
        place(buf, whoosh(0.6), at, 0.5)
    place(buf, boing(260, 0.6, 2.0), 2.4, 1.0)
    place(buf, slide_whistle(500, 1400, 0.4), 6.35, 1.0)
    place(buf, boing(200, 0.7, 2.6), 9.4, 1.0)
    for at in (0.95, 1.45, 5.3):
        place(buf, slide_whistle(400, 900, 0.18), at, 0.9)
    for at in (4.0, 4.5, 5.0):
        place(buf, boing(140, 0.25, 1.6), at - 0.02, 0.7)
    for at in (1.75, 2.9, 4.55, 5.95, 8.35, 9.7):
        place(buf, pop(), at, 0.8)
    # master
    buf *= 0.9 / np.max(np.abs(buf))
    buf = np.tanh(buf * 1.4) / np.tanh(1.4)
    fade = np.ones(N)
    fl = int(0.35 * SR)
    fade[-fl:] = np.linspace(1, 0, fl)
    buf *= fade
    pcm = (buf.T * 32000).astype(np.int16)
    with wave.open(out, 'wb') as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "music.wav")
