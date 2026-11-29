# Synthetic 1-minute candles in HistData ASCII format (EST, fixed UTC-5). Illustrative sample data only.
import random, datetime as dt, sys
def gen(path, start_price, sd, drift_scale, digits, seed, year=2026, month=10):
    r = random.Random(seed); p = start_price; drift = 0; left = 0; out = []
    t = dt.datetime(year, month, 1, 0, 0)
    end = dt.datetime(year, month + 1, 1) if month < 12 else dt.datetime(year + 1, 1, 1)
    while t < end:
        wd = t.weekday(); h = t.hour
        closed = (wd == 5) or (wd == 6 and h < 18) or (wd == 4 and h >= 17) or (h == 17)
        if not closed:
            if left <= 0:
                drift = r.uniform(-1, 1) * drift_scale; left = r.randint(90, 300)
            left -= 1
            vol = sd * (1.9 if (9 <= h < 12) else 1.0 if (3 <= h < 16) else 0.55)
            o = p; c = o + drift + r.gauss(0, vol)
            hi = max(o, c) + abs(r.gauss(0, vol * 0.6)); lo = min(o, c) - abs(r.gauss(0, vol * 0.6))
            f = f'{{:.{digits}f}}'
            out.append(f"{t:%Y%m%d %H%M%S};{f.format(o)};{f.format(hi)};{f.format(lo)};{f.format(c)};0")
            p = c
        t += dt.timedelta(minutes=1)
    open(path, 'w').write('\n'.join(out) + '\n'); print(path, len(out), 'rows, last', round(p, digits))
d = sys.argv[1]
gen(f'{d}/DAT_ASCII_NSXUSD_M1_202610.csv', 21240.0, 3.2, 0.9, 2, 5)
gen(f'{d}/DAT_ASCII_EURUSD_M1_202610.csv', 1.0815, 0.000045, 0.000012, 5, 9)
