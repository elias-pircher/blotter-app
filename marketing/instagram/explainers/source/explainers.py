"""Explainer posts: what you can do in Blotter, what it gives you, and why it's the better journal.

Four carousels, 1080 x 1440, Night desk. Every claim is taken from the landing page and the journal in this repository.
build.py writes every slide to <id>/source/ and renders it to PNG.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'source'))
from slides import top, sq, note, foot, swipe, LOGO, ARROW, sheet  # noqa: E402

SHOT = '../../../source/assets/screens/'          # from explainers/<id>/source/
SITE = '<span class="lbl">blotterjournal.com · link in bio</span>'
DEMO = '<span class="tag"><span style="width:14px;height:14px;border-radius:3px;background:var(--c2)"></span>Demo accounts for backtesting · No real money</span>'


def shot(name, left, top_, width, cls=''):
    return f'<figure class="shot {cls}" style="left:{left}px;top:{top_}px;width:{width}px"><img src="{SHOT}{name}.jpg" alt=""></figure>'


def phone(name, left, top_, width=440):
    return f'<figure class="phone" style="left:{left}px;top:{top_}px;width:{width}px"><img src="{SHOT}{name}.jpg" alt=""></figure>'


def does(items, left=88, top_=480, width=420, size=30):
    return (f'<div class="abs" style="left:{left}px;top:{top_}px;width:{width}px;display:flex;flex-direction:column;gap:18px">'
            '<span class="lbl">What it does</span>'
            + ''.join(f'<div style="display:grid;grid-template-columns:22px 1fr;gap:16px;align-items:start">'
                      f'<span style="width:12px;height:12px;border-radius:3px;background:var(--steel-hi);margin-top:{size // 2 - 4}px"></span>'
                      f'<span style="font-size:{size}px;line-height:1.3;color:var(--ink)">{i}</span></div>' for i in items) + '</div>')


def gets(text, left=88, top_=1040, width=420):
    return (f'<div class="abs" style="left:{left}px;top:{top_}px;width:{width}px;border-top:2px solid var(--steel);padding-top:22px;display:flex;flex-direction:column;gap:12px">'
            f'<span class="lbl">What you get</span><span class="d" style="font-size:38px;line-height:1.18;color:var(--c3)">{text}</span></div>')


def plan_tag(text):
    return f'<span class="tag">{text}</span>'


POSTS = []


def post(pid, slug, title, slides):
    POSTS.append({'id': pid, 'slug': slug, 'title': title, 'slides': slides})


# ======================================================================= E1 · what you can do, what you get
TILE = ('<div style="display:flex;flex-direction:column;gap:14px"><div style="height:{h}px;border:2px solid var(--steel);border-radius:18px;overflow:hidden;background:var(--surface)">'
        '<img src="' + SHOT + '{img}.jpg" style="width:100%;height:100%;object-fit:cover;object-position:{pos};display:block" alt=""></div>'
        '<span class="d" style="font-size:32px">{label}</span></div>')
post('e1', 'everything-you-can-do', 'Everything you can do in Blotter', [
    top('What Blotter does', 1, 6) +
    '<h1 class="abs d" style="left:88px;top:210px;width:904px;font-size:100px;line-height:1">Everything you can do in Blotter.</h1>'
    '<p class="abs lead" style="left:88px;top:540px;width:880px;color:var(--c3)">And what each part does for you.</p>'
    '<div class="abs" style="left:88px;right:88px;top:650px;display:grid;grid-template-columns:1fr 1fr;gap:26px 24px">'
    + TILE.format(h=250, img='cal-weeks', pos='left top', label='Journal')
    + TILE.format(h=250, img='phone-outlooks', pos='center 22%', label='Outlooks and learnings')
    + TILE.format(h=250, img='bt-chart-cover', pos='center center', label='Backtesting')
    + TILE.format(h=250, img='prop-cards', pos='left top', label='Demo prop accounts') +
    '</div>' + foot(swipe('Save this, then swipe'), ''),

    top('Journal', 2, 6) +
    '<h2 class="abs d h2" style="left:88px;top:210px;width:904px">Log every trade in a few taps.</h2>' +
    does(['TP, BE or SL in one tap', 'The chart with ⌘V, straight from the clipboard', 'Setup and notes on every trade',
          'Calendar with win rate and weekly summary', 'Up to 10 accounts, one filter'], top_=440) +
    gets('Your month at a glance: where you followed the plan, and where you didn’t.', top_=1060) +
    phone('phone-day', 548, 440, 444),

    top('Outlooks and learnings', 3, 6) +
    '<h2 class="abs d h2" style="left:88px;top:210px;width:904px">Plan before. Learn after.</h2>' +
    does(['Outlook before the session: HTF and LTF bias, levels, what you won’t do',
          'Afterwards the check: played out or not', 'Learnings as a timeline, with categories and search'], top_=440) +
    gets('You trade a plan instead of a mood, and a mistake only costs you once.', top_=1060) +
    phone('phone-outlooks', 548, 440, 444),

    top('Backtesting', 4, 6) +
    '<h2 class="abs d h2" style="left:88px;top:210px;width:904px">Test it before it costs money.</h2>' +
    shot('bt-ticket-zoom', 88, 420, 560) +
    does(['Candle by candle, 1 minute to monthly', 'Six markets, with your own data', 'Entry, stop, target: every trade in R',
          'Drawing tools', 'Stats and equity curve per session'], left=700, top_=420, width=292, size=28) +
    gets('You know whether a setup holds up before you trade it with money.', top_=1010, width=904) +
    foot(note('Sample session, illustrative data.'), plan_tag('Journal + Backtesting')),

    top('Demo prop accounts', 5, 6) +
    '<h2 class="abs d h2" style="left:88px;top:210px;width:904px">Practise the rules before they count.</h2>' +
    does(['Futures 25K to 150K, mini or micro', 'CFD 10K to 100K, lots from 0.01', 'Profit target, daily loss, max loss, static or trailing',
          'Size by risk: lots or contracts from your stop'], top_=440) +
    gets('You learn to trade inside the limits without risking a cent.', top_=1040) +
    shot('prop-rules-zoom', 548, 440, 444) +
    foot(DEMO, plan_tag('Pro')),

    top('And more', 6, 6) +
    '<h2 class="abs d h2" style="left:88px;top:210px;width:904px">And everything a journal needs.</h2>'
    '<div class="abs" style="left:88px;right:88px;top:440px;display:grid;grid-template-columns:1fr 1fr;gap:20px">'
    + ''.join(f'<div style="background:var(--surface);border-radius:18px;padding:30px 30px 34px;display:flex;flex-direction:column;gap:10px;min-height:190px">'
              f'<span class="d" style="font-size:38px">{a}</span><span class="small" style="font-size:27px">{b}</span></div>'
              for a, b in [('Up to 10 accounts', 'Live, funded and demo, with a filter.'), ('Every device', 'In the browser on Mac, Windows, iPhone and Android.'),
                           ('15 colour themes', 'Dark or light, from Deep sea to Sand.'), ('English and German', 'The whole journal in both languages.'),
                           ('Private', 'Your own data area. Screenshots stored privately.'), ('Cancel monthly', 'Switch plans any time.')]) +
    '</div>'
    '<div class="abs" style="left:88px;top:1150px;display:flex;flex-direction:column;gap:10px"><span class="d h4">3 days free, then from €7.99 a month</span></div>' +
    foot(SITE, ''),
])

# ======================================================================= E2 · Blotter vs the usual setup
STACK = ('<div class="abs" style="left:{x}px;top:{y}px;width:400px;height:150px;border:2px solid var(--steel-hi);border-radius:16px;background:var(--night);'
         'transform:rotate({r}deg);display:flex;align-items:center;padding:0 30px"><span class="d" style="font-size:34px;color:var(--c3)">{t}</span></div>')
post('e2', 'blotter-vs-the-usual-setup', 'Blotter vs. the usual setup', [
    top('Compared', 1, 3) +
    '<h1 class="abs d" style="left:88px;top:210px;width:904px;font-size:96px;line-height:1">A journal, or three apps that almost are one?</h1>'
    + STACK.format(x=110, y=720, r=-6, t='Spreadsheet')
    + STACK.format(x=130, y=860, r=3, t='Screenshot folder')
    + STACK.format(x=100, y=1000, r=-2, t='Notes app') +
    '<div class="abs d" style="left:560px;top:880px;font-size:64px;color:var(--c2)">vs.</div>'
    '<div class="abs" style="left:660px;top:780px;width:330px;height:330px;border-radius:24px;background:var(--steel-hi);display:flex;flex-direction:column;justify-content:center;align-items:center;gap:16px">'
    '<svg width="110" height="110" viewBox="0 0 26 26" aria-hidden="true">' + LOGO[LOGO.index('>') + 1:] +
    '<span class="d" style="font-size:48px;font-weight:600">Blotter</span></div>' +
    foot(swipe(), ''),

    top('Compared', 2, 3) +
    '<div class="abs" style="left:88px;right:88px;top:210px;display:grid;grid-template-columns:1fr 250px 250px;gap:20px;align-items:end;padding-bottom:20px;border-bottom:2px solid var(--steel)">'
    '<span class="lbl">You want to</span><span class="lbl">Spreadsheet, folder, notes</span><span class="lbl" style="color:var(--ink)">Blotter</span></div>'
    '<div class="abs" style="left:88px;right:88px;top:330px">'
    + ''.join(f'<div style="display:grid;grid-template-columns:1fr 250px 250px;gap:20px;align-items:center;padding:22px 0;border-bottom:2px solid var(--surface)">'
              f'<span class="d" style="font-size:31px;line-height:1.15">{a}</span>'
              f'<span style="display:flex;gap:12px;align-items:center"><span style="flex:none;width:18px;height:18px;border-radius:4px;border:2px solid var(--steel-hi)"></span><span class="small" style="font-size:25px">{b}</span></span>'
              f'<span style="display:flex;gap:12px;align-items:center"><span style="flex:none;width:18px;height:18px;border-radius:4px;background:var(--steel-hi)"></span><span style="font-size:25px;font-weight:500;line-height:1.3">{c}</span></span></div>'
              for a, b, c in [('Log a trade with its chart', 'Save, rename, link the file', 'Paste it with ⌘V'),
                              ('See your month by outcome', 'Build the formulas', 'Calendar, built in'),
                              ('Win rate and weekly summary', 'Keep them up by hand', 'Calculated for you'),
                              ('Find last month’s lesson', 'Search three places', 'Learnings, searchable'),
                              ('Check yesterday’s plan', 'Scroll through notes', 'Outlook: played out or not'),
                              ('Backtest a setup', 'Another tool', 'Built in'),
                              ('Practise prop rules', 'Another tool', 'Demo prop accounts'),
                              ('Use it on your phone', 'Depends on the app', 'Browser, synced')]) +
    '</div>' + foot(note('Backtesting needs Journal + Backtesting, demo prop accounts need Pro.'), ''),

    top('Compared', 3, 3) +
    '<h1 class="abs d" style="left:88px;top:210px;width:904px;font-size:120px;line-height:.98">Same discipline. Less admin.</h1>'
    '<p class="abs lead" style="left:88px;top:620px;width:880px">A journal you keep using beats a perfect spreadsheet you stop opening.</p>'
    '<div class="abs" style="left:88px;top:900px;display:flex;flex-direction:column;gap:16px"><span class="d h4">Try it for 3 days</span>'
    '<span class="d" style="font-size:72px">from €7.99<span class="small" style="font-size:30px;margin-left:12px">a month</span></span>'
    '<span class="small">Cancel monthly.</span></div>' +
    foot(SITE, ''),
])

# ======================================================================= E3 · 5 reasons (paper)
REASONS = [
    ('It measures what you control.', 'Every trade is TP, BE or SL against your plan, not a number in your balance. That is the part you can change.', 'logtrade-result'),
    ('One app instead of four.', 'Journal, backtesting and demo prop accounts in one place, with one login. No spreadsheet, no folder, no extra tool.', None),
    ('Fast enough for every day.', 'One tap for the outcome, ⌘V for the chart. A journal only works if you actually fill it in.', 'phone-logtrade'),
    ('Private by default.', 'Every account has its own separate data area. Screenshots and your price data stay private.', None),
    ('Fair and flexible.', 'From €7.99 a month, 3 days free, cancel monthly, switch plans any time. Mac, Windows, iPhone, Android.', None),
]


def reason(i):
    head, body, img = REASONS[i]
    pic = ''
    if i == 0:
        pic = ('<div style="position:absolute;left:160px;right:72px;top:800px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px">'
               + ''.join(f'<div style="height:240px;border-radius:16px;background:var(--{k});padding:24px;display:flex;flex-direction:column;justify-content:space-between">'
                         f'<span class="d" style="font-size:72px">{k.upper()}</span><span class="d" style="font-size:26px;font-weight:600">{t}</span></div>'
                         for k, t in [('tp', 'Take profit'), ('be', 'Break even'), ('sl', 'Stop loss')]) + '</div>')
    elif img == 'phone-logtrade':
        pic = f'<figure class="shot flat" style="position:absolute;left:160px;top:700px;width:720px"><img src="{SHOT}logtrade-result.jpg" alt=""></figure>'
    elif i == 1:
        pic = ('<div style="position:absolute;left:160px;right:72px;top:780px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px">'
               + ''.join(f'<div style="height:200px;border-radius:16px;background:var(--night);color:var(--ink);padding:24px;display:flex;flex-direction:column;justify-content:space-between">'
                         f'<span class="d" style="font-size:30px">{a}</span><span style="font-size:22px;color:var(--c2);font-weight:500">{b}</span></div>'
                         for a, b in [('Journal', 'from €7.99'), ('Backtesting', 'from €14.99'), ('Demo prop', 'Pro, €22.99')]) + '</div>')
    elif i == 3:
        pic = ('<div style="position:absolute;left:160px;top:800px;display:flex;align-items:center;gap:28px">'
               '<svg width="120" height="140" viewBox="0 0 24 28" aria-hidden="true"><rect x="2" y="12" width="20" height="15" rx="3" fill="#061222"/>'
               '<path d="M6 12V8a6 6 0 0 1 12 0v4" fill="none" stroke="#061222" stroke-width="2.6"/><rect x="11" y="17" width="2" height="5" rx="1" fill="#7FA9C4"/></svg>'
               '<span class="d" style="font-size:40px;line-height:1.15;width:520px">Your trades are yours.</span></div>')
    elif i == 4:
        pic = ('<div style="position:absolute;left:160px;right:72px;top:780px;display:flex;flex-direction:column">'
               + ''.join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:18px 0;border-top:2px solid var(--paper-ink)">'
                         f'<span class="d" style="font-size:34px">{a}</span><span class="d num" style="font-size:40px">{b}</span></div>'
                         for a, b in [('Journal', '€7.99'), ('Journal + Backtesting', '€14.99'), ('Pro', '€22.99')]) + '</div>')
    return (top('5 reasons', i + 2, 6) + sheet(
        f'<div class="abs d num" style="left:160px;top:90px;font-size:150px;line-height:1;color:var(--steel)">{i + 1:02d}</div>'
        f'<h2 class="abs d" style="left:160px;top:270px;width:760px;font-size:80px;line-height:1.02">{head}</h2>'
        f'<p class="abs lead" style="left:160px;top:{460 if len(head) < 26 else 540}px;width:740px;color:var(--paper-2)">{body}</p>' + pic +
        (f'<div class="abs" style="left:160px;bottom:56px">{SITE.replace("lbl", "lbl")}</div>' if i == 4 else '')))


post('e3', 'five-reasons', '5 reasons Blotter is the better journal', [
    top('5 reasons', 1, 6) + sheet(
        '<h1 class="abs d" style="left:160px;top:110px;width:760px;font-size:118px;line-height:.98">5 reasons Blotter is the better journal.</h1>'
        '<div class="abs" style="left:160px;right:72px;top:760px;display:flex;flex-direction:column">'
        + ''.join(f'<div style="display:grid;grid-template-columns:80px 1fr;gap:10px;padding:16px 0;border-top:2px solid var(--paper-rule)">'
                  f'<span class="d num" style="font-size:34px;color:var(--steel)">{k + 1:02d}</span><span class="d" style="font-size:34px">{r[0]}</span></div>'
                  for k, r in enumerate(REASONS)) + '</div>'
        '<div class="abs swipe" style="left:160px;bottom:56px;color:var(--paper-2)">Swipe ' + ARROW + '</div>'),
] + [reason(i) for i in range(5)])

# ======================================================================= E4 · which plan
PLANS = [
    ('Journal', '€7.99', 'You trade live and want to see your discipline, day by day.',
     ['Unlimited trades, learnings and outlooks', 'Calendar with win rate and weekly summary', 'Screenshots on every entry', 'Up to 10 accounts, every device', '15 colour themes']),
    ('Journal + Backtesting', '€14.99', 'You want to know whether a setup works before you trade it with money.',
     ['Everything in Journal', 'Candle-by-candle backtesting, 1 minute to monthly', 'Six markets with your own price data', 'Drawing tools, every trade in R', 'Stats and equity curve per session']),
    ('Pro', '€22.99', 'You trade a prop challenge, or want to, and need to practise its rules.',
     ['Everything in Journal + Backtesting', 'Demo futures accounts, 25K to 150K', 'Demo CFD accounts, 10K to 100K', 'Profit target, daily loss, max loss', 'Size by risk, balance and stats in dollars']),
]


def plan_slide(k):
    name, price, who, inc = PLANS[k]
    return (top('Which plan', k + 2, 4) +
            f'<span class="abs lbl" style="left:88px;top:210px">Plan {k + 1} of 3</span>'
            f'<h2 class="abs d" style="left:88px;top:260px;width:904px;font-size:{96 if len(name) < 10 else 80}px;line-height:1">{name}</h2>'
            f'<div class="abs d num" style="left:88px;top:380px;font-size:120px">{price}<span class="small" style="font-size:34px;margin-left:14px">a month</span></div>'
            f'<div class="abs" style="left:88px;right:88px;top:560px;background:var(--surface);border-radius:18px;padding:32px 34px;display:flex;flex-direction:column;gap:10px">'
            f'<span class="lbl">Right for you if</span><span class="d" style="font-size:42px;line-height:1.15">{who}</span></div>' +
            does(inc, top_=900, width=904, size=32).replace('What it does', 'What’s included') +
            foot(DEMO if k == 2 else '<span class="small" style="color:var(--c3)">3 days free · cancel monthly · switch any time</span>', ''))


post('e4', 'which-plan', 'Which plan is right for you?', [
    top('Which plan', 1, 4) +
    '<h1 class="abs d" style="left:88px;top:210px;width:904px;font-size:110px;line-height:.98">Which plan is right for you?</h1>'
    '<div class="abs" style="left:88px;right:88px;top:640px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px">'
    + ''.join(f'<div style="border:2px solid var(--{"steel-hi" if i == 2 else "steel"});background:var(--{"surface" if i == 2 else "night"});border-radius:18px;padding:30px 26px;min-height:420px;display:flex;flex-direction:column;justify-content:space-between">'
              f'<span class="d" style="font-size:36px;line-height:1.1">{p[0]}</span>'
              f'<div style="display:flex;flex-direction:column;gap:6px"><span class="d num" style="font-size:58px">{p[1]}</span><span class="small" style="font-size:24px">a month</span></div></div>'
              for i, p in enumerate(PLANS)) +
    '</div><p class="abs lead" style="left:88px;top:1130px;width:880px">Every plan starts with 3 days free. Cancel monthly, switch any time.</p>' +
    foot(swipe(), ''),
] + [plan_slide(k) for k in range(3)])
