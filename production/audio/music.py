import numpy as np, json, wave
SR = 44100
D = json.load(open('subs.json')); TOTAL = D['total']
N = int(TOTAL * SR)
rng = np.random.default_rng(3)
mus = np.zeros((2, N)); sfx = np.zeros((2, N)); amb = np.zeros((2, N))

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
NAMES = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'D#': 3, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'Gb': 6, 'G': 7, 'G#': 8, 'Ab': 8, 'A': 9, 'A#': 10, 'Bb': 10, 'B': 11}
def m(n):  # 'A4' -> midi
    name, octv = n[:-1], int(n[-1]); return 12 * (octv + 1) + NAMES[name]

def put(buf, t0, sig, pan=0.0, gain=1.0):
    i = int(t0 * SR)
    if i >= N: return
    sig = sig[: N - i]
    l = np.cos((pan + 1) * np.pi / 4); r = np.sin((pan + 1) * np.pi / 4)
    buf[0, i:i + len(sig)] += sig * l * gain * 1.414
    buf[1, i:i + len(sig)] += sig * r * gain * 1.414

def piano(note, dur, vel=.5):
    f = hz(m(note)); L = dur + 1.6; t = np.arange(int(L * SR)) / SR; s = np.zeros_like(t)
    for k in range(1, 9):
        fk = f * k * np.sqrt(1 + .0004 * k * k)
        if fk > 12000: break
        s += np.sin(2 * np.pi * fk * t + k) * (1 / k ** 1.3) * np.exp(-t * (0.9 + .45 * k) * (1 + f / 900))
    s *= np.minimum(1, t / .004)
    rel = np.clip((t - dur) / 1.2, 0, 1); s *= (1 - rel) ** 2
    return s * vel * .35

def strings(note, dur, vel=.3, att=1.8, rel=2.5, bright=6):
    f = hz(m(note)); L = dur + rel; t = np.arange(int(L * SR)) / SR; s = np.zeros_like(t)
    vib = .0035 * np.sin(2 * np.pi * 5.1 * t + rng.random() * 6) * np.minimum(1, t / 1.5)
    for d in (-.004, 0, .005):
        ph = 2 * np.pi * f * (1 + d) * (t + np.cumsum(vib) / SR)
        for k in range(1, bright + 1):
            if f * k > 9000: break
            s += np.sin(ph * k + k * d * 100) / k ** 1.6
    env = np.minimum(1, t / att) * np.clip((L - t) / rel, 0, 1) ** 1.5
    return s * env * vel * .12

def cello(note, dur, vel=.4):
    return strings(note, dur, vel, att=.9, rel=1.8, bright=9)

def pluck(note, vel=.35):
    f = hz(m(note)); t = np.arange(int(.9 * SR)) / SR; s = np.zeros_like(t)
    for k in range(1, 7): s += np.sin(2 * np.pi * f * k * t) / k ** 1.4 * np.exp(-t * (6 + 3 * k))
    return s * np.minimum(1, t / .002) * vel * .4

def chord(t0, notes, dur, vel=.25, fn=strings, spread=.6):
    for j, n in enumerate(notes): put(mus, t0, fn(n, dur, vel), pan=(j / max(1, len(notes) - 1) - .5) * spread)

def arp(t0, notes, beat, bars=1, vel=.32, pan=-.2):
    pat = [0, 1, 2, 3, 2, 1] if len(notes) >= 4 else [0, 1, 2, 1]
    n = 0
    for b in range(bars * len(pat)):
        put(mus, t0 + b * beat, piano(notes[pat[b % len(pat)]], beat * 1.6, vel * (1 if b % len(pat) == 0 else .7)), pan=pan + (b % 3) * .15)

def melody(t0, seq, beat, vel=.45, fn=piano, pan=.15):
    t = t0
    for n, b in seq:
        if n: put(mus, t, fn(n, b * beat * .95, vel), pan=pan)
        t += b * beat

THEME_MIN = [('A4', 1), ('F4', 1), ('E4', 1), ('D4', 2), ('E4', .5), ('F4', .5), ('A3', 3)]
THEME_MAJ = [('A4', 1), ('F#4', 1), ('E4', 1), ('D4', 2), ('E4', .5), ('F#4', .5), ('B4', 1), ('A4', 2)]

# ---------- 1. Ымырт (0–10) ----------
chord(0, ['D3', 'A3', 'F4'], 9.5, .14, spread=.8)
melody(1.0, THEME_MIN, .95, .42)

# ---------- 2. Ас үй (10–116) ----------
put(mus, 50, cello('D2', 34, .32)); put(mus, 50, cello('A2', 34, .22), pan=.3)
put(mus, 60, strings('A4', 24, .07), pan=-.5); put(mus, 63, strings('Bb4', 21, .05), pan=.5)
chord(80.5, ['D3', 'F3', 'Bb3', 'D4'], 11, .22, spread=.9)
put(mus, 81.0, piano('D2', 4, .5))
for k, (n, tt) in enumerate([('D4', 104), ('C4', 106.5), ('Bb3', 109), ('A3', 111.5)]): put(mus, tt, piano(n, 3, .3 - k * .03), pan=.1)

# ---------- 3. Бөлме (116–178) ----------
prog = [['D3', 'A3', 'D4', 'F4'], ['Bb2', 'F3', 'Bb3', 'D4'], ['F2', 'C3', 'F3', 'A3'], ['A2', 'E3', 'A3', 'C#4']]
beat = 1.0; t = 122
for rep in range(2):
    for ch in prog:
        arp(t, ch, beat / 1.5, bars=1, vel=.22); put(mus, t, strings(ch[0], 4.2, .1), pan=-.3); t += 4
for ch in prog[:3]:
    arp(t, ch, beat / 1.5, bars=1, vel=.2); t += 4
melody(130, [('F5', 2), ('E5', 1), ('D5', 3), (None, 2), ('C5', 1), ('D5', 1), ('A4', 4)], 1.0, .2, pan=.3)
melody(150, [('F5', 2), ('G5', 1), ('A5', 3), (None, 2), ('E5', 2), ('D5', 4)], 1.0, .18, pan=.3)
put(mus, 166, strings('D4', 10, .08), pan=0)

# ---------- 4. Мектеп / кеңсе (178–222) ----------
b8 = 60 / 84 / 2; t = 179.5
pp = [['D4', 'A4', 'F4', 'A4'], ['G3', 'D4', 'Bb4', 'D4'], ['Bb3', 'F4', 'D5', 'F4'], ['A3', 'E4', 'C#5', 'E4']]
while t < 219:
    for ch in pp:
        for k in range(8):
            if t > 219: break
            put(mus, t, pluck(ch[k % 4], .48 if k % 4 == 0 else .34), pan=(-.4 if k % 2 else .4)); t += b8
for k, ch in enumerate(pp * 3):
    tt = 179.5 + k * b8 * 8
    if tt < 216: put(mus, tt, strings(ch[0][:-1] + '2', b8 * 8, .1), pan=0)
melody(200, [('A4', 2), ('F4', 2), ('E4', 2), ('D4', 4)], b8 * 2, .25, fn=piano, pan=.2)

# ---------- 5. Гараж (222–322) ----------
put(mus, 222.5, cello('D2', 43, .3), pan=-.1)
put(mus, 226, strings('A5', 38, .035, att=6), pan=.5)
g = [['D3', 'F3', 'A3'], ['Bb2', 'D3', 'F3'], ['G2', 'Bb2', 'D3'], ['A2', 'C#3', 'E3']]
for k, ch in enumerate(g): chord(236 + k * 7.5, ch, 8.5, .16 + k * .03)
melody(250, [('A4', 1.5), ('F4', 1.5), ('E4', 1.5), ('D4', 3)], 1.0, .25)
put(mus, 276, piano('D3', 4, .3))
melody(279, THEME_MIN, 1.1, .3, fn=cello, pan=-.2)
for k, ch in enumerate([['F2', 'C3', 'F3', 'A3', 'C4'], ['Bb1', 'F2', 'Bb2', 'D3', 'F3'], ['D2', 'A2', 'D3', 'F3', 'E4']]):
    chord(294 + k * 4.5, ch, 5.5 if k < 2 else 22, .22 + k * .04, spread=1.0)
melody(294.5, [('C5', 1), ('A4', 1), ('G4', 1), ('F4', 2), ('G4', .5), ('A4', .5), ('D5', 3)], 1.05, .4)
put(mus, 305, strings('A5', 16, .06), pan=.4)

# ---------- 6. Таң (322–378) ----------
dp = [['D3', 'A3', 'D4', 'F#4'], ['C#3', 'A3', 'C#4', 'E4'], ['B2', 'F#3', 'B3', 'D4'], ['G2', 'D3', 'G3', 'B3']]
t = 323
while t < 374:
    for ch in dp:
        if t > 374: break
        arp(t, ch, 2 / 3, bars=1, vel=.24); put(mus, t, strings(ch[0], 4.3, .1), pan=-.3); t += 4
melody(335, THEME_MAJ, 1.0, .32, pan=.25)
melody(354, [('D5', 2), ('C#5', 1), ('B4', 1), ('A4', 2), ('F#4', 2), ('E4', 1), ('F#4', 1), ('D4', 4)], 1.0, .28, pan=.25)

# ---------- 7. Таңғы ас үй (378–446) ----------
put(mus, 378.5, strings('D4', 12, .08)); put(mus, 378.5, strings('A3', 12, .06), pan=.3)
for k, n in enumerate(['F#4', 'E4', 'D4', 'A3']): put(mus, 380 + k * 2.2, piano(n, 2, .22))
put(mus, 392, strings('D3', 20, .06), pan=-.2); put(mus, 392, strings('F#3', 20, .05), pan=.2)
t = 410
fin = [['D3', 'A3', 'D4', 'F#4'], ['G2', 'D3', 'G3', 'B3'], ['B2', 'F#3', 'B3', 'D4'], ['A2', 'E3', 'A3', 'C#4']]
for ch in fin:
    arp(t, ch, 2 / 3, bars=1, vel=.26); chord(t, ch[:3], 4.3, .16); t += 4
melody(411, THEME_MAJ, 1.0, .38, pan=.2)
chord(426, ['D2', 'A2', 'D3', 'F#3', 'A3', 'D4'], 16, .2, spread=1.0)
melody(426.5, [('F#5', 2), ('E5', 1), ('D5', 5)], 1.0, .3, pan=.25)
put(mus, 434, piano('D3', 6, .25)); put(mus, 434, piano('A3', 6, .2)); put(mus, 434, piano('D4', 6, .2))

# ================= ШУЛАР =================
def clink(t0, v=.25):
    tt = np.arange(int(.35 * SR)) / SR; s = np.zeros_like(tt)
    base = 2600 + rng.random() * 900
    for k, (r, d) in enumerate([(1, 9), (1.47, 14), (2.09, 18), (2.76, 24)]): s += np.sin(2 * np.pi * base * r * tt) * np.exp(-tt * d) / (k + 1)
    put(sfx, t0, s * v * .25, pan=rng.uniform(-.4, .4))
for t0 in [11.2, 12.7, 14.9, 16.1, 18.4, 21.0, 24.6, 27.3, 33.9, 36.7, 44.1, 47.5]: clink(t0, rng.uniform(.15, .3))
for t0 in [381.5, 383.2, 387.8, 403.0, 404.1]: clink(t0, .2)

def noise(sec, lo, hi):
    n = int(sec * SR); x = rng.standard_normal(n); X = np.fft.rfft(x); f = np.fft.rfftfreq(n, 1 / SR)
    X *= ((f > lo) & (f < hi)) * 1.0; return np.fft.irfft(X, n) / 3

def fadeio(s, a=1.5, b=1.5):
    n = len(s); t = np.arange(n) / SR; return s * np.minimum(1, t / a) * np.clip((n / SR - t) / b, 0, 1)

# қала (1 және соңы)
for t0, d in [(0, 10.5), (436, 10)]:
    c = noise(d, 60, 900); put(amb, t0, fadeio(c, 2, 2) * .12, pan=-.2); put(amb, t0, fadeio(noise(d, 60, 900), 2, 2) * .12, pan=.2)
# бөлме тоны
for t0, d, v in [(10, 106, .03), (116, 62, .025), (322, 56, .02), (378, 58, .025)]:
    put(amb, t0, fadeio(noise(d, 40, 400), 1, 1) * v, pan=-.3); put(amb, t0, fadeio(noise(d, 40, 400), 1, 1) * v, pan=.3)
# мектеп ауласы (алыстағы балалар шуы)
for t0, d in [(178, 10), (210, 12)]: put(amb, t0, fadeio(noise(d, 200, 2500), 1, 1) * .05)
# гараж шамының ызыңы
tt = np.arange(int(100 * SR)) / SR
hum = (np.sin(2 * np.pi * 100 * tt) + .5 * np.sin(2 * np.pi * 200 * tt) + .25 * np.sin(2 * np.pi * 300 * tt)) * .008
fl = ((tt > 47) & (tt < 47.25)) | ((tt > 47.4) & (tt < 47.55)); hum[fl] *= .15
hum = fadeio(hum, 1.5, 3); put(amb, 222, hum)
put(sfx, 222 + 47.0, noise(.6, 1500, 8000) * np.exp(-np.arange(int(.6 * SR)) / SR * 9) * .1)
# шаң бұрқ (қорап)
put(sfx, 222 + 14.8, noise(1.2, 100, 1500) * np.exp(-np.arange(int(1.2 * SR)) / SR * 3) * .12)
# есік сықыры
tt = np.arange(int(2.6 * SR)) / SR; fm = 330 + 120 * np.sin(2 * np.pi * .9 * tt) + 40 * rng.standard_normal(len(tt)).cumsum() / SR
creak = np.tanh(3 * np.sin(2 * np.pi * np.cumsum(fm) / SR)) * .012 * np.minimum(1, tt / .2) * np.clip((2.6 - tt) / .6, 0, 1)
put(sfx, 116 + 12.2, creak, pan=-.5)
# парақ аудару
def page(t0):
    n = int(.22 * SR); put(sfx, t0, noise(.22, 800, 7000) * np.sin(np.linspace(0, np.pi, n)) ** 2 * .09, pan=.1)
for k in range(4): page(10 + 51 + k * 3)
for k in range(4): page(222 + 61 + k * 2.6)
for t0 in [222 + 22.6, 222 + 27, 222 + 32, 222 + 38]: page(t0)
put(sfx, 322 + 35, noise(.5, 800, 6000) * np.sin(np.linspace(0, np.pi, int(.5 * SR))) ** 2 * .06)
# құстар
def chirp(t0, v=.05):
    for j in range(rng.integers(2, 5)):
        d = rng.uniform(.05, .12); tt = np.arange(int(d * SR)) / SR; f0 = rng.uniform(2800, 4200); f1 = f0 * rng.uniform(1.1, 1.5)
        f = np.linspace(f0, f1, len(tt)); s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.linspace(0, np.pi, len(tt)))
        put(sfx, t0 + j * rng.uniform(.1, .18), s * v, pan=rng.uniform(-.8, .8))
t0 = 322.5
while t0 < 400: chirp(t0, .04 if t0 < 378 else .02); t0 += rng.uniform(1.2, 3.5)
t0 = 437
while t0 < 445: chirp(t0, .03); t0 += rng.uniform(1, 2.5)
# шәйнек буы
put(amb, 378, fadeio(noise(14, 2500, 6000), 2, 4) * .0035, pan=-.3)

# ================= РЕВЕРБ =================
def reverb(x, sec=2.6, wet=.28, bright=5000):
    L = int(sec * SR); t = np.arange(L) / SR
    out = np.zeros_like(x); n2 = 1 << int(np.ceil(np.log2(x.shape[1] + L)))
    for c in range(2):
        ir = rng.standard_normal(L) * np.exp(-t * 6.9 / sec)
        IR = np.fft.rfft(ir, n2); f = np.fft.rfftfreq(n2, 1 / SR); IR *= 1 / (1 + (f / bright) ** 2)
        y = np.fft.irfft(np.fft.rfft(x[c], n2) * IR, n2)[: x.shape[1]]
        y *= np.sqrt((x[c] ** 2).mean() + 1e-12) / (np.sqrt((y ** 2).mean()) + 1e-12)
        out[c] = x[c] * (1 - wet) + y * wet
    return out
mus = reverb(mus, 2.8, .32)
sfx = reverb(sfx, 1.0, .18, 7000)

# ================= ДАУЫС =================
vo = json.load(open('vo.json')); voice = np.zeros((2, N)); act = np.zeros(N)
for l in vo:
    w = wave.open(l['file']); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768
    rms = np.sqrt((x[np.abs(x) > .02] ** 2).mean()); x = x * ((.16 if l['who'] != 'АТА' else .13) / rms); x = np.clip(x, -.97, .97)
    st = l['start'] + .3; put(voice, st, x, pan=0)
    i = int(st * SR); act[i:i + len(x)] = 1
voice = reverb(voice, .7, .12, 6000)
# музыканы дауыс астында бәсеңдету
k = int(.35 * SR); env = np.convolve(act, np.ones(k) / k, 'same'); env = np.convolve(env, np.ones(k) / k, 'same')
duck = 1 - .55 * np.clip(env * 1.5, 0, 1)

mix = mus * .9 * duck + sfx + amb + voice
mix /= max(1e-9, np.abs(mix).max() / .89)
pcm = (np.clip(mix, -1, 1).T * 32767).astype(np.int16)
w = wave.open('soundtrack.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
mw = mus / (np.abs(mus).max() / .89); w = wave.open('music_only.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mw, -1, 1).T * 32767).astype(np.int16).tobytes()); w.close()
print('ok', N / SR)
