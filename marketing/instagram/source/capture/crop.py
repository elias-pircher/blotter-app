"""Crop the raw journal captures (see capture/README.md) into the screenshots the posts use.

Usage: python3 crop.py RAW_DIR ../assets/screens
Coordinates are in device pixels of the raw captures (desktop 1440x900 at 2x, phone 390x844 at 3x).
"""
import sys
from PIL import Image

raw, out = sys.argv[1], sys.argv[2]
CROPS = {
    # name: (raw file, (left, top, right, bottom))
    'cal-month':      ('desk-cal-tall.png',   (190, 820, 2700, 2660)),
    'cal-summary':    ('desk-cal-tall.png',   (1680, 195, 2700, 790)),
    'cal-grid':       ('desk-cal-tall.png',   (190, 1200, 2700, 2660)),
    'phone-cal':      ('phone-cal.png',       (0, 0, 1170, 2532)),
    'phone-day':      ('phone-day12.png',     (0, 0, 1170, 2532)),
    'phone-outlooks': ('phone-outlooks.png',  (0, 0, 1170, 2532)),
    'phone-learnings':('phone-learnings.png', (0, 0, 1170, 2532)),
    'phone-logtrade': ('phone-logtrade.png',  (0, 0, 1170, 2532)),
    'logtrade-result':('phone-logtrade.png',  (0, 1400, 1170, 2090)),
    'learnings':      ('desk-learnings.png',  (150, 560, 2080, 1800)),
    'themes':         ('desk-settings.png',   (750, 420, 2130, 1600)),
    'bt-chart':       ('bt-chart-start.png',  (60, 290, 2160, 1640)),
    'bt-ticket':      ('bt-ticket.png',       (1000, 150, 2840, 1100)),
    'bt-stats-panel': ('bt-stats.png',        (2180, 200, 2870, 1760)),
    'bt-stats-wide':  ('bt-stats.png',        (40, 140, 2870, 1640)),
    'bt-data':        ('bt-sessions.png',     (1900, 470, 2700, 1560)),
    'bt-session-card':('bt-sessions.png',     (180, 540, 760, 960)),
    'prop-accounts':  ('prop-accounts.png',   (180, 200, 1880, 1610)),
    'prop-cfd-ticket':('prop-ticket.png',     (2180, 300, 2860, 1660)),
    'prop-fut-ticket':('prop-fut-ticket.png', (2180, 300, 2860, 1700)),
    'prop-rules-col': ('prop-rules.png',      (2180, 300, 2860, 1760)),
    'prop-acct-bar':  ('prop-rules.png',      (40, 300, 2170, 420)),
    'prop-session':   ('prop-rules.png',      (40, 140, 2870, 1640)),
    # tighter crops, so the interface stays legible on a phone
    'cal-weeks':      ('desk-cal-tall.png',   (862, 1220, 2700, 2440)),
    'learnings-3':    ('desk-learnings.png',  (240, 560, 2040, 1460)),
    'bt-chart-cover': ('bt-chart-start.png',  (130, 330, 2150, 1640)),
    'bt-ticket-zoom': ('bt-ticket.png',       (1400, 330, 2860, 1560)),
    'bt-stats-card':  ('bt-stats.png',        (2190, 570, 2860, 1060)),
    'prop-cards':     ('prop-accounts.png',   (180, 470, 1880, 1610)),
    'prop-cfd-zoom':  ('prop-ticket.png',     (2190, 320, 2850, 1300)),
    'prop-fut-zoom':  ('prop-fut-ticket.png', (2190, 300, 2850, 1490)),
    'prop-rules-zoom':('prop-rules.png',      (2190, 660, 2850, 1720)),
}
for name, (f, box) in CROPS.items():
    im = Image.open(f'{raw}/{f}').convert('RGB').crop(box)
    im.save(f'{out}/{name}.jpg', quality=92, subsampling=0)
    print(name, im.size)
