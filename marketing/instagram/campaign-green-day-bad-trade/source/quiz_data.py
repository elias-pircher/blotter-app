"""Candle data for R8 "Long or short?": three illustrative charts, written to reels/r8-data.js.

Not real market data. Every chart is drawn from a few hand-set waypoints plus seeded noise, so the
picture is the same on every run, and the asserts below make sure each round resolves the way the
reel says it does (the reveal reaches its target before a sensible stop, so the answer is beyond doubt).

    python3 quiz_data.py           # writes reels/r8-data.js
    python3 quiz_data.py --plot    # also writes /tmp/r8-rounds.png to eyeball the charts
"""
import json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent


def build(waypoints, n, seed, vol, wick, overrides=None, big=None):
    """closes follow the waypoints plus noise; opens are the previous close; wicks are random.
    overrides: {i: (o, h, l, c)} for candles that must look a certain way.
    big: {i: factor} to make single candles larger (a breakdown candle, a spike)."""
    rng = np.random.default_rng(seed)
    xs, ys = zip(*waypoints)
    target = np.interp(np.arange(n), xs, ys)
    out, prev = [], target[0] - 0.3 * vol
    overrides = overrides or {}
    for i in range(n):
        if i in overrides:
            o, h, l, c = overrides[i]
            o = prev if o is None else o          # None: open where the last candle closed
            h, l = max(h, o, c), min(l, o, c)
        else:
            o = prev
            c = target[i] + rng.normal(0, vol * 0.55)
            hi, lo = max(o, c), min(o, c)
            k = (big or {}).get(i, 1.0)
            h = hi + abs(rng.normal(0, wick)) * k
            l = lo - abs(rng.normal(0, wick)) * k
        body = abs(c - o)
        v = (0.6 + body / vol * 0.55) * rng.uniform(0.7, 1.35)
        out.append([o, h, l, c, v])
        prev = c
    return out


def rnd(cs, tick):
    q = lambda x: round(round(x / tick) * tick, 6)
    res = []
    for o, h, l, c, v in cs:
        o, c = q(o), q(c)
        h, l = max(q(h), o, c), min(q(l), o, c)
        res.append([o, h, l, c, round(v, 3)])
    return res


def first_hit(cs, start, level, side):
    for i in range(start, len(cs)):
        if side == 'above' and cs[i][1] >= level:
            return i
        if side == 'below' and cs[i][2] <= level:
            return i
    return None


def resolve(cs, F, side, stop, target):
    """the reveal must reach the target before it touches a sensible stop, so the answer is beyond doubt"""
    if side == 'long':
        hit, bad = first_hit(cs, F, target, 'above'), first_hit(cs, F, stop, 'below')
    else:
        hit, bad = first_hit(cs, F, target, 'below'), first_hit(cs, F, stop, 'above')
    assert hit is not None and (bad is None or bad > hit), f'{side} round does not resolve cleanly'
    return hit


# ---------------------------------------------------------------- round 1: uptrend, pullback holds: long
def round1():
    base = 18400
    wp = [(0, 2), (5, -4), (9, 5), (13, -3), (17, 1), (19, 0), (23, 16), (27, 30), (30, 38), (33, 52),
          (35, 47), (38, 41), (40, 37), (42, 42), (45, 55), (48, 67), (50, 76), (52, 70), (54, 63), (55, 62),
          # reveal
          (56, 67), (58, 75), (59, 72), (61, 80), (63, 88), (65, 96), (67, 99)]
    wp = [(i, base + p) for i, p in wp]
    ov = {55: (None, base + 64.75, base + 52.25, base + 64.0)}   # buyers reject the low
    cs = rnd(build(wp, 68, seed=11, vol=7.0, wick=3.6, overrides=ov), 0.25)
    F = 56
    end = resolve(cs, F, 'long', 18450.0, cs[F - 1][3] + 28)
    return dict(name='Index · 5m', tf=5, t0='08:00', dec=2, tick=0.25, candles=cs[:end + 1], F=F, start=26, side='long', end=end)


# ---------------------------------------------------------------- round 2: range breaks, retest fails: short
def round2():
    pip = 0.0001
    base = 1.27
    wp = [(0, 55), (3, 63), (5, 42), (8, 60), (11, 41), (14, 57), (17, 40.5), (20, 54), (23, 41), (27, 50),
          (29, 42), (30, 38), (31, 30), (32, 21), (33, 16), (35, 22), (37, 29), (39, 35), (41, 39), (42, 40.2),
          # reveal
          (44, 33), (46, 29), (47, 26), (49, 20), (51, 14), (53, 12)]
    ov = {43: (None, 43.6, 35.4, 35.6)}   # sellers reject the old support from below
    raw = build(wp, 54, seed=5, vol=2.2, wick=1.5, overrides=ov, big={31: 1.8, 32: 2.0, 33: 1.6})
    raw = [[base + x * pip for x in c[:4]] + [c[4]] for c in raw]
    cs = rnd(raw, 0.00001)
    F = 44
    end = resolve(cs, F, 'short', round(base + 45.0 * pip, 5), round(cs[F - 1][3] - 18 * pip, 5))
    return dict(name='FX pair · 15m', tf=15, t0='02:00', dec=5, tick=0.00001, candles=cs[:end + 1], F=F, start=22, side='short', end=end)


# ---------------------------------------------------------------- round 3: downtrend, double bottom, higher low: long
def round3():
    base = 78.0
    wp = [(0, 112), (3, 100), (5, 104), (8, 88), (10, 92), (13, 72), (15, 78), (18, 31), (20, 40), (23, 62),
          (26, 55), (29, 41), (31, 32), (33, 36), (36, 50), (39, 62), (41, 58), (43, 50), (44, 54),
          # reveal: through the neckline and away
          (45, 58), (46, 64), (47, 72), (48, 69), (50, 80), (52, 88), (54, 97), (55, 99)]
    wp = [(i, base + p / 100) for i, p in wp]
    ov = {18: (None, 78.37, 78.27, 78.34), 31: (None, 78.38, 78.28, 78.35), 34: (None, 78.42, 78.31, 78.41),   # two lows at the same price
          44: (None, 78.56, 78.46, 78.55)}                                    # buyers step in at a higher low
    cs = rnd(build(wp, 56, seed=33, vol=0.06, wick=0.04, overrides=ov), 0.01)
    F = 45
    end = resolve(cs, F, 'long', 78.40, cs[F - 1][3] + 0.36)
    return dict(name='Commodity · 5m', tf=5, t0='13:00', dec=2, tick=0.01, candles=cs[:end + 1], F=F, start=24, side='long', end=end)


def main():
    rounds = [round1(), round2(), round3()]
    for r in rounds:
        r['candles'] = [[float(x) for x in c] for c in r['candles']]
    js = '// Generated by ../quiz_data.py. Illustrative candles, not real market data.\nwindow.ROUNDS = ' + json.dumps(rounds, separators=(',', ':')) + ';\n'
    (HERE / 'reels' / 'r8-data.js').write_text(js)
    for r in rounds:
        a, z = r['candles'][r['F'] - 1][3], r['candles'][-1][3]
        print(r['name'], r['side'], 'candles', len(r['candles']), 'freeze', r['F'], 'end', r['end'], f'move {z - a:+.5f} ({(z - a) / a * 100:+.2f}%)')
    if '--plot' in sys.argv:
        import matplotlib; matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        fig, axs = plt.subplots(3, 1, figsize=(12, 14), facecolor='#131722')
        for ax, r in zip(axs, rounds):
            ax.set_facecolor('#131722')
            for i, (o, h, l, c, v) in enumerate(r['candles']):
                col = '#26A69A' if c >= o else '#EF5350'
                ax.plot([i, i], [l, h], color=col, lw=1, alpha=1 if i < r['F'] else .45)
                ax.add_patch(plt.Rectangle((i - .32, min(o, c)), .64, max(abs(c - o), r['tick']), color=col, alpha=1 if i < r['F'] else .45))
            ax.axvline(r['F'] - .5, color='#2962FF', lw=.8)
            ax.set_xlim(r['F'] - 38 - 1, len(r['candles']) + 1)
            ax.autoscale_view()
            ax.tick_params(colors='#B2B5BE')
        plt.tight_layout(); plt.savefig('/tmp/r8-rounds.png', dpi=80, facecolor='#131722')


if __name__ == '__main__':
    main()
