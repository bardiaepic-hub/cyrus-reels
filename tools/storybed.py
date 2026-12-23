# Story reel sound bed: the playful pizzicato beat (100 bpm, from the 25 Nov Tony's Pizza reel) plus sound effects.
# usage: python3 storybed.py out.wav duration events.json
# events.json: {"cuts": [[a,b],...], "end": t_resolve_chord, "events": [{"k":..,"t":..,"g":..}, ...]}
# "music": false leaves the beat out (when the song is added in the Instagram app).
# kinds: kick, tick, whoosh, chime, click, pop, ring, buzz, type (with "len" and "n")
import numpy as np, json, sys, wave
SR = 44100
out, DUR, cfg = sys.argv[1], float(sys.argv[2]), json.load(open(sys.argv[3]))
N = int(SR * DUR); L = np.zeros(N); R = np.zeros(N); rng = np.random.default_rng(3)
def add(sig, t, g=1.0, pan=0.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if i >= N or i < 0: return
    L[i:j] += sig[:j - i] * g * (1 - pan); R[i:j] += sig[:j - i] * g * (1 + pan)
def env(n, a=.005, d=.2):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def pluck(f, ln=.5, damp=.996):
    n = int(ln * SR); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        out[i] = buf[i % p]; buf[i % p] = damp * .5 * (buf[i % p] + buf[(i + 1) % p])
    return out * env(n, .001, ln * .5)
def sine(f, ln, d, a=.003):
    n = int(ln * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * f * t) * env(n, a, d)
def kick(ln=.4):
    n = int(ln * SR); t = np.arange(n) / SR; f = 45 + 110 * np.exp(-t * 28)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, .001, .14)
def noise(ln, d, lp=1):
    n = int(ln * SR); x = rng.standard_normal(n)
    if lp > 1: x = np.convolve(x, np.ones(lp) / lp, 'same')
    return x * env(n, .002, d)
def whoosh(ln=.5):
    n = int(ln * SR); x = rng.standard_normal(n); t = np.linspace(0, 1, n); y = np.zeros(n)
    for i in range(0, n, 256):
        k = int(30 - 26 * t[i]) + 1; seg = x[i:i + 256]; y[i:i + len(seg)] = np.convolve(seg, np.ones(k) / k, 'same')
    return y * np.sin(np.pi * t) ** 2 * 2
# ---------- music bed: playful pizzicato, 100 bpm ----------
music = np.zeros(N); B = 0.6
prog = [[261.6, 329.6, 392.0], [220.0, 261.6, 329.6], [174.6, 220.0, 261.6], [196.0, 246.9, 293.7]]
bass = [65.4, 55.0, 43.7, 49.0]
pk = {}
def P(f, ln=.45):
    k = (round(f, 1), ln)
    if k not in pk: pk[k] = pluck(f, ln)
    return pk[k]
patt = [0, 2, 1, 2, 0, 2, 1, 2]
cuts = cfg.get('cuts', []); END = cfg.get('end', DUR)
MUSIC = cfg.get('music', True)
def mus_on(t):
    if not MUSIC or t >= END: return False
    return not any(a <= t < b for a, b in cuts) and not any(a <= t < b for a, b in cfg.get('mutes', []))
def put(s, t, g):
    i0 = int(t * SR); j = min(N, i0 + len(s)); music[i0:j] += s[:j - i0] * g
t = 0.0
while t < DUR:
    bar = int(t / (B * 4)) % 4; ch = prog[bar]
    if mus_on(t):
        i = int(round(t / (B / 2))) % 8
        f = ch[patt[i]] * (2 if i in (2, 6) else 1)
        put(P(f, .4), t, .5)
        if i % 4 == 0: put(sine(bass[bar], .5, .25), t, .55); put(kick(.3), t, .35)
        if i % 2 == 1: put(noise(.05, .012), t, .12)
    t += B / 2
# low tense drone in each cut window
tt = np.arange(N) / SR
for a, b in (cuts if MUSIC else []):
    m = (tt >= a) & (tt < b)
    music[m] += (np.sin(2 * np.pi * 55 * tt[m]) + .5 * np.sin(2 * np.pi * 82.4 * tt[m])) * np.minimum(1, (tt[m] - a) / .3) * np.minimum(1, (b - tt[m]) / .3) * .25
# rap beat windows: kick, clap, hats and a round bass from t0 to t1 with the given beat length (19 Dec). The pizzicato is off inside "mutes".
def clap():
    n = int(.2 * SR); return (rng.standard_normal(n) - np.convolve(rng.standard_normal(n), np.ones(6) / 6, 'same')) * env(n, .001, .05)
for w in cfg.get('beats', []):
    t0, t1, bl = w['t0'], w['t1'], w.get('beat', .6); i = 0
    while t0 + i * bl / 2 < t1 - .02:
        t = t0 + i * bl / 2; h = i % 8; put(noise(.04, .01), t, .16)
        if h in (0, 3, 4): put(kick(.35), t, 1.0)
        if h in (2, 6): put(clap(), t, .42)
        if h in (0, 3, 5): put(sine({0: 55.0, 3: 55.0, 5: 65.4}[h], .32, .22), t, .8)
        i += 1
# resolve chord at the end card
if MUSIC and END < DUR:
    put(sum(sine(f, 2.4, .8) for f in (523.3, 659.3, 784, 1046.5)) / 4, END, .9)
L += music * .55; R += music * .55
# ---------- sfx ----------
for e in cfg['events']:
    k, t, g = e['k'], e['t'], e.get('g', 1)
    if k == 'kick': add(kick(.7) * 1.1, t, .9 * g)
    elif k == 'whoosh': add(whoosh(e.get('len', .35)), t - .15, .25 * g)
    elif k == 'pop': add(sine(e.get('f', 700), .2, .05) + .4 * sine(e.get('f', 700) * 2, .2, .03), t, .4 * g)
    elif k == 'click': add(noise(.03, .008), t, .6 * g)
    elif k == 'tick': add(sine(e.get('f', 1500), .2, .04), t, .25 * g)
    elif k == 'chime': add(sum(sine(f, 1.0, .3) for f in (880, 1318.5, 1760)) / 3, t, .45 * g)
    elif k == 'type':
        n = e.get('n', 12)
        for j in range(n): add(noise(.03, .006), t + e.get('len', 1.0) * j / n, .35 * g)
    elif k == 'ring':  # phone ring burst
        for j in range(8): add(sine(1500, .12, .05) + sine(1900, .12, .05), t + j * .09, .12 * g)
    elif k == 'buzz':  # phone vibrate
        add(sine(170, .45, .5) * np.sign(np.sin(np.arange(int(.45 * SR)) / SR * 2 * np.pi * 30)), t, .2 * g)
    elif k == 'door':
        add(sum(sine(f, 1.0, .35) for f in (1318.5, 1760)) / 2, t, .3 * g)
    elif k == 'bowl':  # singing bowl strike (inharmonic partials, long ring), the 12 Dec signature cue
        f0 = e.get('f', 392.0)
        add(sum(a * sine(f0 * r, 3.0, d) for r, a, d in ((1, 1, 1.4), (2.71, .45, .8), (5.13, .2, .4))) / 1.6, t, .45 * g)
    elif k == 'rip':  # tape ripping off: noisy crackle burst
        n = int(.45 * SR); x = rng.standard_normal(n) * (rng.random(n) > .55)
        add(np.convolve(x, np.ones(3) / 3, 'same') * env(n, .003, .18), t, .35 * g)
    elif k == 'jingle':  # sleigh bells shake (bright inharmonic bell taps), the 13 Dec signature cue
        n = e.get('n', 7)
        for j in range(n):
            f0 = 2600 + 380 * ((j * 5) % 7)
            add(sum(a * sine(f0 * r, .35, d) for r, a, d in ((1, 1, .09), (1.47, .6, .06), (2.09, .35, .04))) / 2, t + j * .045 + .01 * ((j * 3) % 4), .09 * g, pan=.3 * np.sin(j))
    elif k == 'chimes':  # wind chimes, a soft pentatonic shimmer, the 14 Dec signature cue
        fs = (1046.5, 1174.7, 1396.9, 1568.0, 1760.0, 2093.0)
        for j in range(e.get('n', 6)):
            f0 = fs[(j * 4) % 6]
            add(sum(a * sine(f0 * r, 1.6, d) for r, a, d in ((1, 1, .7), (2.76, .3, .3))) / 1.3, t + j * .11 + .03 * ((j * 7) % 3), .11 * g, pan=.4 * np.sin(j * 1.7))
    elif k == 'beep':  # little robot voice: quick sliding square-ish blips, the 15 Dec signature cue
        fs = e.get('fs', [880, 1174.7, 1568]); ln = .11
        for j, f0 in enumerate(fs):
            n = int(ln * SR); tt2 = np.arange(n) / SR; ph = 2 * np.pi * np.cumsum(f0 * (1 + .06 * np.sin(2 * np.pi * 22 * tt2))) / SR
            add((np.sin(ph) + .33 * np.sin(3 * ph) + .12 * np.sin(5 * ph)) * np.minimum(1, tt2 / .006) * np.minimum(1, (ln - tt2) / .03), t + j * .12, .16 * g, pan=.15)
    elif k == 'ratchet':  # wind-up key
        for j in range(e.get('n', 9)): add(noise(.03, .005) + .5 * sine(2100 + 90 * (j % 3), .03, .008), t + j * .055, .3 * g)
    elif k == 'toot':  # toy train whistle
        for j in (0, .2):
            n = int(.16 * SR); tt2 = np.arange(n) / SR
            add(sum(np.sin(2 * np.pi * f * tt2) for f in (740, 932, 1109)) / 3 * np.minimum(1, tt2 / .02) * np.minimum(1, (.16 - tt2) / .04), t + j, .22 * g)
    elif k == 'slosh':  # washing machine drum: low rumble plus water swishing once per turn ("len" seconds, "rate" turns per second), the 16 Dec signature cue
        ln = e.get('len', 1.2); n = int(ln * SR); tt2 = np.arange(n) / SR; rate = e.get('rate', 1.6)
        x = np.convolve(rng.standard_normal(n), np.ones(28) / 28, 'same') * 3
        sw = .25 + .75 * np.maximum(0, np.sin(2 * np.pi * rate * tt2)) ** 2
        hum = np.sin(2 * np.pi * 62 * tt2) * .5 + np.sin(2 * np.pi * 124 * tt2) * .2
        add((x * sw + hum) * np.minimum(1, tt2 / .08) * np.minimum(1, (ln - tt2) / .12), t, .22 * g)
    elif k == 'washdone':  # the cheerful finished tune
        for j, f0 in enumerate((1046.5, 1318.5, 1568.0, 1318.5, 2093.0)): add(sine(f0, .3, .12) + .25 * sine(f0 * 2, .3, .08), t + j * .12, .22 * g)
    elif k == 'splat':  # something wet landing
        add(noise(.22, .05, 14) * 2.2 + sine(140, .22, .05), t, .6 * g)
    elif k == 'dig':  # claws scrabbling through soil: quick gritty scrapes ("n" strokes), the 17 Dec signature cue with squeak
        for j in range(e.get('n', 5)):
            n = int(.09 * SR); x = np.convolve(rng.standard_normal(n), np.ones(5) / 5, 'same') * (rng.random(n) > .35)
            add(x * np.sin(np.pi * np.linspace(0, 1, n)) ** .7, t + j * .075, (.34 if j % 2 else .26) * g, pan=.25 * (-1) ** j)
    elif k == 'squeak':  # the mole says hello: two tiny upward chirps
        for j, (f0, f1) in enumerate(((1250, 1900), (1500, 2350))):
            n = int(.085 * SR); tt2 = np.arange(n) / SR; f = np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(f) / SR
            add((np.sin(ph) + .25 * np.sin(2 * ph)) * np.sin(np.pi * tt2 / .085) ** .8, t + j * .11, .17 * g)
    elif k == 'crunch':  # a big bite through pastry: cracks, then a soft chew ("n" chews), the 18 Dec signature cue
        n = int(.2 * SR); y = rng.standard_normal(n) * (rng.random(n) > .8) * 2.2
        add(np.convolve(y, np.ones(3) / 3, 'same') * env(n, .002, .07) + sine(170, .2, .04) * .7, t, .62 * g)
        for j in range(e.get('n', 2)): add(noise(.11, .03, 9) * 2.0, t + .2 + j * .17, .3 * g)
    elif k == 'shing':  # a knife through the crust
        add((sine(3150, .5, .12) + .6 * sine(4720, .5, .09) + .35 * sine(6240, .5, .06)) + .5 * noise(.5, .03), t, .12 * g)
    elif k == 'flap':  # little pie wings
        for j in range(e.get('n', 4)): add(noise(.07, .025, 18) * 2.4, t + j * .12, .28 * g, pan=.3 * (-1) ** j)
    elif k == 'coin':  # a coin dropping
        add(sine(1975, .4, .05) + .8 * sine(2637, .4, .12), t, .13 * g)
    elif k == 'mic':  # the mic is live: a soft thump, then a short whistle of feedback, the 19 Dec signature cue
        add(sine(95, .18, .05), t, .7 * g); n = int(.38 * SR); tt2 = np.arange(n) / SR
        add(np.sin(2 * np.pi * np.cumsum(1480 + 260 * tt2 / .38) / SR) * np.sin(np.pi * tt2 / .38) ** 1.4, t + .12, .13 * g)
    elif k == 'crowd':  # a short cheer
        n = int(e.get('len', 1.0) * SR); x = np.convolve(rng.standard_normal(n), np.ones(9) / 9, 'same') - np.convolve(rng.standard_normal(n), np.ones(40) / 40, 'same') * .6
        add(x * np.sin(np.pi * np.linspace(0, 1, n)) ** .6 * (.8 + .2 * np.sin(np.arange(n) / SR * 40)), t, .2 * g)
    elif k == 'steel':  # a little steel pan lick, the beach is back, the 20 Dec signature cue ("fs" notes, "gap" seconds apart)
        for j, f0 in enumerate(e.get('fs', [784.0, 1046.5, 1318.5, 1046.5, 1568.0])):
            n = int(.6 * SR); tt2 = np.arange(n) / SR; wob = 1 + .004 * np.sin(2 * np.pi * 6 * tt2)
            add(sum(a * np.sin(2 * np.pi * f0 * r * wob * tt2) * np.exp(-tt2 / d) for r, a, d in ((1, 1, .22), (2.0, .55, .16), (3.01, .22, .09), (4.1, .1, .05))) * np.minimum(1, tt2 / .004), t + j * e.get('gap', .12), .2 * g, pan=.25 * (-1) ** j)
    elif k == 'brush':  # chimney brush scraping up the flue ("n" strokes), goes with the steel pan
        for j in range(e.get('n', 2)):
            n = int(.2 * SR); x = np.convolve(rng.standard_normal(n), np.ones(4) / 4, 'same') * (.6 + .4 * np.sign(np.sin(np.arange(n) / SR * 2 * np.pi * 70)))
            add(x * np.sin(np.pi * np.linspace(0, 1, n)) ** .8, t + j * e.get('gap', .28), .3 * g, pan=.2 * (-1) ** j)
    elif k == 'wind':  # cold rooftop wind, "len" seconds
        n = int(e.get('len', 1.5) * SR); x = rng.standard_normal(n); kk = 60; x = np.convolve(x, np.ones(kk) / kk, 'same') * 5
        tt2 = np.arange(n) / SR; add(x * (.6 + .4 * np.sin(2 * np.pi * .9 * tt2)) * np.sin(np.pi * np.linspace(0, 1, n)) ** .6, t, .16 * g)
    elif k == 'wave':  # a wave rolling up the beach
        n = int(e.get('len', 1.6) * SR); x = np.convolve(rng.standard_normal(n), np.ones(7) / 7, 'same'); u = np.linspace(0, 1, n)
        add(x * u ** 1.2 * (1 - u) ** .7 * 2.2, t, .16 * g)
    elif k == 'boing':  # beach ball off somebody's head
        n = int(.3 * SR); tt2 = np.arange(n) / SR; add(np.sin(2 * np.pi * np.cumsum(210 + 190 * np.exp(-tt2 * 16)) / SR) * np.exp(-tt2 / .08), t, .7 * g)
    elif k == 'knock':  # knuckles on phone glass ("n" knocks): a woody thud with a glassy tick on top, the 21 Dec signature cue
        for j in range(e.get('n', 3)):
            add(sine(235, .16, .035) + .5 * np.pad(sine(410, .12, .02), (0, int(.16 * SR) - int(.12 * SR))) + .22 * np.pad(sine(2350, .1, .015), (0, int(.16 * SR) - int(.1 * SR))), t + j * e.get('gap', .13), .6 * g, pan=.2 * (-1) ** j)
            add(noise(.03, .006), t + j * e.get('gap', .13), .18 * g)
    elif k == 'creak':  # an old door that nobody opens: slow stick and slip, "len" seconds
        n = int(e.get('len', .8) * SR); u = np.linspace(0, 1, n); f = 48 + 60 * np.sin(np.pi * u) ** 1.5 + 9 * np.sin(2 * np.pi * 3 * u)
        ph = np.cumsum(f) / SR; x = (np.mod(ph, 1) < .12) * 1.0 - .12; y = np.zeros(n)
        for fr, d, a in ((620, .012, 1), (1130, .008, .6), (1870, .005, .35)): y += a * np.convolve(x, sine(fr, .04, d), 'full')[:n]
        add(y / max(1e-6, np.abs(y).max()) * np.sin(np.pi * u) ** .5, t, .22 * g)
    elif k == 'pipe':  # icing out of the piping bag: soft wet squish, "len" seconds
        n = int(e.get('len', .5) * SR); u = np.linspace(0, 1, n); x = np.convolve(rng.standard_normal(n), np.ones(12) / 12, 'same') * (.55 + .45 * np.sin(2 * np.pi * 17 * u + 5 * u ** 2))
        add(x * np.sin(np.pi * u) ** .7 * 2.2, t, .3 * g); add(np.sin(2 * np.pi * np.cumsum(190 + 170 * u) / SR) * np.sin(np.pi * u) * .5, t, .1 * g)
    elif k == 'wheel':  # squeaky trolley wheel, "n" turns "gap" apart
        for j in range(e.get('n', 4)):
            n = int(.16 * SR); u = np.linspace(0, 1, n); add(np.sin(2 * np.pi * np.cumsum(1500 + 500 * np.sin(np.pi * u) + (j % 2) * 260) / SR) * np.sin(np.pi * u) ** 1.3, t + j * e.get('gap', .3), .1 * g)
            add(sine(90, .12, .04), t + j * e.get('gap', .3) + .1, .3 * g)
    elif k == 'spin':  # loading wobble: a soft repeating blip
        for j in range(e.get('n', 6)): add(sine(620, .12, .04), t + j * e.get('gap', .32), .12 * g)
    elif k == 'alarm':  # burglar alarm bell box: a fast metal bell ring over a two tone wail, "len" seconds, the 22 Dec signature cue
        n = int(e.get('len', 1.0) * SR); u = np.arange(n) / SR; fade = np.minimum(1, u / .03) * np.minimum(1, (u[-1] - u + 1e-3) / .08)
        f = np.where((u * 2.6) % 1 < .5, 960, 760); wail = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .22 + np.sin(2 * np.pi * np.cumsum(f) / SR) * .5
        hits = (np.sin(2 * np.pi * 22 * u) > 0).astype(float); bell = sum(np.sin(2 * np.pi * q * u) * a for q, a in ((2350, .5), (3120, .3), (4410, .2))) * hits
        add((wail * .55 + bell * .5) * fade, t, .3 * g, e.get('pan', 0))
    elif k == 'drill':  # cordless drill: a whining motor that spins up, "len" seconds
        n = int(e.get('len', .6) * SR); u = np.linspace(0, 1, n); f = 180 + 260 * np.minimum(1, u * 5)
        x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * .4 + np.convolve(rng.standard_normal(n), np.ones(4) / 4, 'same') * .3
        add(x * np.minimum(1, u * 30) * np.minimum(1, (1 - u) * 20), t, .18 * g)
    elif k == 'lock':  # a big padlock snapping shut: metal clack plus a ring
        add(noise(.04, .006) * 1.4, t, .7 * g); add(sine(2600, .4, .08) * .6 + sine(1730, .4, .12) * .5, t + .01, .45 * g); add(kick(.2), t, .35 * g)
    elif k == 'scan':  # shop scanner beep: a clean square-ish blip, the 23 Dec signature cue (with "err" for the 404)
        f = e.get('f', 2100); x = sine(f, .16, .5, .002) * .7 + np.sign(sine(f, .16, .5, .002)) * .12
        x[int(.12 * SR):] *= np.linspace(1, 0, len(x) - int(.12 * SR)); add(x, t, .32 * g)
    elif k == 'err':  # the 404: two low flat buzzes
        for j in range(2):
            n = int(.17 * SR); u = np.arange(n) / SR; x = np.sign(np.sin(2 * np.pi * 150 * u)) * .5 + np.sin(2 * np.pi * 300 * u) * .3
            add(x * np.minimum(1, u / .01) * np.minimum(1, (u[-1] - u) / .02), t + j * .22, .22 * g)
    elif k == 'tumble':  # cheese cubes tumbling: lots of little soft wooden knocks, "n" of them over "len" seconds
        for j in range(e.get('n', 14)):
            add(sine(500 + rng.uniform(0, 500), .06, .02) * .8 + noise(.06, .004) * .3, t + rng.uniform(0, e.get('len', .8)), .3 * g * rng.uniform(.5, 1), rng.uniform(-.5, .5))
    elif k == 'slap':  # a sticker slapped onto glass
        add(noise(.05, .012, 3) * 1.2, t, .6 * g); add(sine(240, .12, .03), t, .4 * g); add(sine(3200, .1, .02) * .3, t + .005, .3 * g)
mx = max(np.abs(L).max(), np.abs(R).max()); L, R = L / mx * .8, R / mx * .8
fd = int(.6 * SR); L[-fd:] *= np.linspace(1, 0, fd); R[-fd:] *= np.linspace(1, 0, fd)
d = (np.stack([L, R], 1) * 32767).astype(np.int16)
w = wave.open(out, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
print('ok')
