"""Candle data for R8 "Long or short?": three illustrative charts, written to reels/r8-data.js.

Not real market data. Every chart is drawn from a few hand-set waypoints plus seeded noise, so the
picture is the same on every run, and the asserts below make sure each round resolves the way the
reel says it does (TP before SL, both stops in the trap round).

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


# ---------------------------------------------------------------- round 1: trend pullback, long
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
    entry, sl = cs[F - 1][3], 18450.0
    tp = entry + 2 * (entry - sl)
    hit = first_hit(cs, F, tp, 'above')
    s = first_hit(cs, F, sl, 'below')
    assert hit is not None and (s is None or s > hit), 'R1 must reach TP first'
    return dict(name='Index · 5m', tf=5, t0='08:00', dec=2, tick=0.25, candles=cs[:hit + 1], F=F, start=26,
                side='long', entry=entry, sl=sl, tp=tp, hit=hit,
                level=dict(price=base + 52.0, from_=33, label='Old high, now support'),
                answer='Long', setup='Trend Pullback', reason='The old high held as support.')


# ---------------------------------------------------------------- round 2: breakdown and retest, short
def round2():
    pip = 0.0001
    base = 1.27
    wp = [(0, 55), (3, 63), (5, 42), (8, 60), (11, 41), (14, 57), (17, 40.5), (20, 54), (23, 41), (27, 50),
          (29, 42), (30, 38), (31, 30), (32, 21), (33, 16), (35, 22), (37, 29), (39, 35), (41, 39), (42, 40.2),
          # reveal
          (44, 33), (46, 29), (47, 26), (49, 20), (51, 14), (53, 12)]
    wp = [(i, p) for i, p in wp]
    ov = {43: (None, 43.6, 35.4, 35.6)}   # sellers reject the old support from below
    raw = build(wp, 54, seed=5, vol=2.2, wick=1.5, overrides=ov, big={31: 1.8, 32: 2.0, 33: 1.6})
    raw = [[base + x * pip for x in c[:4]] + [c[4]] for c in raw]
    cs = rnd(raw, 0.00001)
    F = 44
    entry, sl = cs[F - 1][3], round(base + 45.0 * pip, 5)
    tp = round(entry - 2 * (sl - entry), 5)
    hit = first_hit(cs, F, tp, 'below')
    s = first_hit(cs, F, sl, 'above')
    assert hit is not None and (s is None or s > hit), 'R2 must reach TP first'
    return dict(name='FX pair · 15m', tf=15, t0='02:00', dec=5, tick=0.00001, candles=cs[:hit + 1], F=F, start=22,
                side='short', entry=entry, sl=sl, tp=tp, hit=hit,
                level=dict(price=round(base + 40.0 * pip, 5), from_=5, label='Old support, now resistance'),
                answer='Short', setup='Retest', reason='Old support turned resistance.')


# ---------------------------------------------------------------- round 3: chop, no trade
def round3():
    base = 78.0
    wp = [(0, 40), (3, 52), (5, 35), (8, 48), (10, 30), (12, 45), (15, 55), (17, 38), (19, 50), (22, 30),
          (24, 44), (27, 56), (29, 42), (32, 50), (34, 36), (37, 47), (40, 39), (42, 45), (44, 41),
          # reveal: a spike through the top, then a flush through the bottom
          (45, 46), (46, 55), (47, 64), (48, 52), (49, 40), (50, 27), (51, 20), (52, 31), (53, 40)]
    wp = [(i, base + p / 100) for i, p in wp]
    ov = {22: (None, 78.38, 78.22, 78.31), 27: (None, 78.61, 78.49, 78.55),
          44: (None, 78.46, 78.37, 78.41),       # a doji right in the middle
          47: (None, 78.67, 78.54, 78.60),       # short stop taken
          51: (None, 78.27, 78.16, 78.21)}       # long stop taken
    cs = rnd(build(wp, 54, seed=21, vol=0.05, wick=0.035, overrides=ov), 0.01)
    F = 45
    entry = cs[F - 1][3]
    sl_short, sl_long = 78.63, 78.19
    a = first_hit(cs, F, sl_short, 'above')
    b = first_hit(cs, F, sl_long, 'below')
    assert a is not None and b is not None and a < b, 'R3 must stop the short, then the long'
    # the range before the freeze must stay inside both stops, or the "trap" would be visible
    assert max(c[1] for c in cs[:F]) < sl_short and min(c[2] for c in cs[:F]) > sl_long
    hi = max(c[1] for c in cs[:F]); lo = min(c[2] for c in cs[:F])
    return dict(name='Commodity · 5m', tf=5, t0='13:00', dec=2, tick=0.01, candles=cs[:b + 3], F=F, start=24,
                side='none', entry=entry, slShort=sl_short, slLong=sl_long, hitShort=a, hitLong=b,
                rangeHi=hi, rangeLo=lo, answer='No trade', setup='No setup', reason='No structure. No edge.')


def main():
    rounds = [round1(), round2(), round3()]
    for r in rounds:
        r['candles'] = [[float(x) for x in c] for c in r['candles']]
        if 'level' in r:
            r['level']['from'] = r['level'].pop('from_')
    js = '// Generated by ../quiz_data.py. Illustrative candles, not real market data.\nwindow.ROUNDS = ' + json.dumps(rounds, separators=(',', ':')) + ';\n'
    (HERE / 'reels' / 'r8-data.js').write_text(js)
    for r in rounds:
        print(r['name'], 'candles', len(r['candles']), 'freeze', r['F'], {k: r[k] for k in r if k in ('entry', 'sl', 'tp', 'hit', 'slShort', 'slLong', 'hitShort', 'hitLong', 'rangeHi', 'rangeLo')})
    if '--plot' in sys.argv:
        import matplotlib; matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        fig, axs = plt.subplots(3, 1, figsize=(12, 14), facecolor='#061222')
        for ax, r in zip(axs, rounds):
            ax.set_facecolor('#061222')
            for i, (o, h, l, c, v) in enumerate(r['candles']):
                col = '#CFE1EE' if c >= o else '#447794'
                if i >= r['F']:
                    col = '#9ab' if c >= o else '#345'
                ax.plot([i, i], [l, h], color=col, lw=1)
                ax.add_patch(plt.Rectangle((i - .32, min(o, c)), .64, max(abs(c - o), r['tick']), color=col))
            ax.axvline(r['F'] - .5, color='#FF7377', lw=.8)
            for k in ('entry', 'sl', 'tp', 'slShort', 'slLong'):
                if k in r:
                    ax.axhline(r[k], color={'entry': 'w', 'tp': '#43D896'}.get(k, '#FF7377'), lw=.6, ls='--')
            ax.set_xlim(r['F'] - 38 - 1, len(r['candles']) + 1)
            ax.tick_params(colors='#8FAEC3')
        plt.tight_layout(); plt.savefig('/tmp/r8-rounds.png', dpi=80, facecolor='#061222')


if __name__ == '__main__':
    main()
