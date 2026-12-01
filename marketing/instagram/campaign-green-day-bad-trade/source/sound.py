"""Sound design for the reels, synthesised from scratch so no licence travels with the files.

A quiet pulse in A minor (Am, F, C, G) that drops in after the hook, a breakdown where the reel turns,
and effects on the cuts: pop (word), tick (timer), whoosh (cut), thud (stamp), riser2 (hook build).
"""
import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000
rng = np.random.default_rng(7)


def t_(d):
    return np.arange(int(d * SR)) / SR


def lp(x, f, order=2):
    return sosfilt(butter(order, f, 'low', fs=SR, output='sos'), x)


def hp(x, f, order=2):
    return sosfilt(butter(order, f, 'high', fs=SR, output='sos'), x)


def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], 'band', fs=SR, output='sos'), x)


def sweep_noise(d, f0, f1, q=0.7):
    """noise through a state-variable band-pass whose centre glides from f0 to f1"""
    n = int(d * SR)
    x = rng.standard_normal(n)
    fc = f0 * (f1 / f0) ** (np.arange(n) / n)
    out = np.zeros(n)
    low = band = 0.0
    for i in range(n):
        f = 2 * np.sin(np.pi * fc[i] / SR)
        high = x[i] - low - q * band
        band += f * high
        low += f * band
        out[i] = band
    return out / (np.max(np.abs(out)) + 1e-9)


# ------------------------------------------------------------------ instruments
def kick(d=0.32):
    t = t_(d)
    ph = 2 * np.pi * np.cumsum(48 + 120 * np.exp(-t * 30)) / SR
    k = np.sin(ph) * np.exp(-t * 9)
    click = hp(rng.standard_normal(len(t)), 3000) * np.exp(-t * 400) * 0.25
    return (k + click) * 0.9


def hat(d=0.05):
    t = t_(d)
    return hp(rng.standard_normal(len(t)), 7500) * np.exp(-t * 90) * 0.22


def clap(d=0.16):
    t = t_(d)
    return bp(rng.standard_normal(len(t)), 900, 2600) * np.exp(-t * 26) * 0.32


NOTES = {'A1': 55.0, 'F1': 43.65, 'C2': 65.41, 'G1': 49.0}
CHORDS = [('A1', [220.0, 261.63, 329.63]), ('F1', [174.61, 220.0, 261.63]), ('C2', [196.0, 261.63, 329.63]), ('G1', [196.0, 246.94, 293.66])]


def pop():
    t = t_(0.06)
    return np.sin(2 * np.pi * (1500 - 500 * t / 0.06) * t) * np.exp(-t * 70) * 0.13


def tick():
    t = t_(0.012)
    return np.sin(2 * np.pi * 2600 * t) * np.exp(-t * 500) * 0.14


def whoosh():
    d = 0.34
    s = sweep_noise(d, 500, 5000, 0.9)
    e = np.sin(np.pi * np.linspace(0, 1, len(s))) ** 2
    return s * e * 0.22


def thud():
    t = t_(0.55)
    ph = 2 * np.pi * np.cumsum(36 + 70 * np.exp(-t * 18)) / SR
    body = np.sin(ph) * np.exp(-t * 6)
    slap = bp(rng.standard_normal(len(t)), 180, 900) * np.exp(-t * 35) * 0.6
    return (body + slap) * 0.85


def riser(d):
    s = sweep_noise(d, 300, 6000, 0.8)
    e = np.linspace(0, 1, len(s)) ** 2
    return s * e * 0.2


# ------------------------------------------------------------------ the bed
def bed(total, bpm, drop, stop, half_from=None, half_to=None):
    n = int(total * SR) + SR
    L, R = np.zeros(n), np.zeros(n)
    beat = 60 / bpm
    bar = 4 * beat

    def add(buf, sig, at, gain=1.0):
        i = int(at * SR)
        if i >= n:
            return
        j = min(n, i + len(sig))
        buf[i:j] += sig[:j - i] * gain

    kicks = []
    b = 0
    t = drop
    while t < stop - 1e-6:
        in_half = half_from is not None and half_from <= t < half_to
        if not in_half:
            add(L, kick(), t); add(R, kick(), t); kicks.append(t)
            if b % 2 == 1:
                c = clap(); add(L, c, t, 0.9); add(R, c, t, 1.0)
            h = hat(); add(L, h, t + beat / 2, 0.8); add(R, h, t + beat / 2, 1.0)
        b += 1
        t = drop + b * beat

    # pad and bass, one chord per bar, from the very start (the hook has pad only)
    tt = np.arange(n) / SR
    pad_l, pad_r, bass = np.zeros(n), np.zeros(n), np.zeros(n)
    bars = int(np.ceil(total / bar)) + 1
    for k in range(bars):
        a = k * bar
        root, chord = CHORDS[k % 4]
        i0, i1 = int(a * SR), min(n, int((a + bar) * SR))
        seg = tt[i0:i1] - a
        fade = np.minimum(1, seg / 0.08) * np.minimum(1, (bar - seg) / 0.08)
        for f in chord:
            pad_l[i0:i1] += np.sin(2 * np.pi * f * 0.998 * seg) * fade
            pad_r[i0:i1] += np.sin(2 * np.pi * f * 1.002 * seg) * fade
        if drop <= a < stop:
            fb = NOTES[root]
            bass[i0:i1] += (np.sin(2 * np.pi * fb * seg) + 0.35 * np.sin(4 * np.pi * fb * seg)) * fade
    pad_l, pad_r = lp(pad_l, 1600) * 0.035, lp(pad_r, 1600) * 0.035
    bass = lp(bass, 260) * 0.33

    # pump: duck pad and bass under each kick
    duck = np.ones(n)
    for k in kicks:
        i = int(k * SR)
        j = min(n, i + int(0.3 * SR))
        duck[i:j] = np.minimum(duck[i:j], 1 - 0.6 * np.exp(-np.arange(j - i) / SR * 12))
    # pad swells a little after the drop, and fades out after the end
    lvl = np.where(tt < drop, 1.4, 1.0)
    tail = np.clip(1 - (tt - (total - 0.6)) / 0.6, 0, 1)
    L += (pad_l * lvl + bass) * duck
    R += (pad_r * lvl + bass) * duck
    return L * tail, R * tail


def render(total, bed_cfg, sfx):
    L, R = bed(total, bed_cfg['bpm'], bed_cfg['drop'], bed_cfg['stop'], bed_cfg.get('halfFrom'), bed_cfg.get('halfTo'))
    n = len(L)
    for at, name in sfx:
        if name == 'riser2':
            s = riser(max(0.3, bed_cfg['drop'] - at))
        else:
            s = {'pop': pop, 'tick': tick, 'whoosh': whoosh, 'thud': thud}[name]()
        i = int(at * SR)
        j = min(n, i + len(s))
        L[i:j] += s[:j - i]
        R[i:j] += s[:j - i]
    st = np.stack([L, R], axis=1)[:int(total * SR)]
    return (st / (np.max(np.abs(st)) + 1e-9) * 0.89).astype(np.float32)
