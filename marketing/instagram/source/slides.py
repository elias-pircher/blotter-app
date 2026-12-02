"""Blotter · Instagram · the 15 posts of the first batch.

Every slide is plain HTML on a 1080 x 1440 canvas, styled by styles.css.
build.py writes each slide to posts/post-XX/source/ and renders it to PNG.
Screenshots come from the real journal running locally with sample data (see capture/).
"""

SHOT = '../../../source/assets/screens/'   # from posts/post-XX/source/

# ---------------------------------------------------------------- pieces

LOGO = ('<svg viewBox="0 0 26 26" aria-hidden="true">'
        '<rect x="3" y="13" width="5" height="8" rx="1.2" fill="#447794"/><rect x="5" y="10" width="1" height="14" rx=".5" fill="#447794"/>'
        '<rect x="10.5" y="9" width="5" height="9" rx="1.2" fill="#7FA9C4"/><rect x="12.5" y="6" width="1" height="15" rx=".5" fill="#7FA9C4"/>'
        '<rect x="18" y="5" width="5" height="9" rx="1.2" fill="#CFE1EE"/><rect x="20" y="2" width="1" height="15" rx=".5" fill="#CFE1EE"/></svg>')

ARROW = ('<svg width="34" height="20" viewBox="0 0 34 20" aria-hidden="true"><path d="M2 10h28M22 2l8 8-8 8" fill="none" '
         'stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def top(label, n=None, total=None):
    count = f'<span class="count">{n}/{total}</span>' if n else ''
    return f'<div class="top"><div class="brand">{LOGO}<span>Blotter</span></div><div class="meta"><span>{label}</span>{count}</div></div>'


def rules(start=0, step=96, end=1440):
    return '<div class="rules">' + ''.join(f'<i style="top:{y}px"></i>' for y in range(start, end, step)) + '</div>'


def sheet(inner, rule_from=120, rule_step=72, margin=True):
    lines = ''.join(f'<i style="top:{y}px"></i>' for y in range(rule_from, 1300, rule_step))
    m = '<div class="margin"></div>' if margin else ''
    return f'<div class="sheet-plate"></div><div class="sheet"><div class="ruled">{lines}{m}</div><div class="in">{inner}</div></div>'


def shot(name, left, top_, width, cls=''):
    return f'<figure class="shot {cls}" style="left:{left}px;top:{top_}px;width:{width}px"><img src="{SHOT}{name}.jpg" alt=""></figure>'


def phone(name, left, top_, width=440):
    return f'<figure class="phone" style="left:{left}px;top:{top_}px;width:{width}px"><img src="{SHOT}{name}.jpg" alt=""></figure>'


def swipe(text='Swipe'):
    return f'<span class="swipe">{text} {ARROW}</span>'


def foot(left='', right=''):
    return f'<div class="foot"><div>{left}</div><div>{right}</div></div>'


def note(text):
    return f'<span class="note">{text}</span>'


def sq(kind, size=28, radius=6):
    return f'<span class="sq {kind}" style="width:{size}px;height:{size}px;border-radius:{radius}px"></span>'


SAMPLE = note('Sample data in the journal.')
DEMO = '<span class="tag"><span class="sq be" style="width:14px;height:14px;border-radius:3px;background:var(--c2)"></span>Demo accounts for backtesting · No real money</span>'
SITE = '<span class="lbl">blotterjournal.com · link in bio</span>'

# ---------------------------------------------------------------- posts

POSTS = []


def post(n, slug, title, category, slides):
    POSTS.append({'n': n, 'slug': slug, 'title': title, 'category': category, 'slides': slides})


# 01 · Brand · single ------------------------------------------------------
post(1, 'measure-your-discipline', 'Measure your discipline', 'Brand', [
    rules(968, 96, 1000) + top('Trading journal') +
    '<h1 class="abs d" style="left:88px;top:236px;font-size:132px;line-height:.96;width:930px">Measure your<br>discipline.</h1>'
    '<h2 class="abs d c2" style="left:88px;top:528px;font-size:132px;line-height:.96;width:930px">Not your<br>account balance.</h2>'
    '<div class="abs" style="left:88px;right:88px;top:1000px;display:grid;grid-template-columns:repeat(3,1fr);column-gap:40px">'
    + ''.join(f'<div style="display:flex;flex-direction:column;gap:16px">'
              f'<div style="display:flex;align-items:center;gap:14px">{sq(k, 30)}<span class="d h4" style="font-size:44px">{a}</span></div>'
              f'<span class="d" style="font-size:30px;font-weight:500;color:var(--ink)">{b}</span>'
              f'<span class="small" style="font-size:27px">{c}</span></div>'
              for k, a, b, c in [('tp', 'TP', 'Take profit', 'Into the target, as planned.'),
                                 ('be', 'BE', 'Break even', 'Stop at entry. No loss.'),
                                 ('sl', 'SL', 'Stop loss', 'The stop did its job.')]) +
    '</div>' +
    foot('<span class="small" style="color:var(--c3)">Every trade ends one of three ways.<br>Blotter records which.</span>', SITE),
])

# 02 · Product · journal · carousel ---------------------------------------
post(2, 'the-journal', 'The journal, day by day', 'Product', [
    top('The journal', 1, 5) +
    '<h1 class="abs d h1" style="left:88px;top:220px;width:900px">Your trading,<br>day by day.</h1>'
    '<p class="abs lead" style="left:88px;top:520px;width:420px">Calendar, trades, learnings and outlooks. In one journal.</p>' +
    phone('phone-cal', 548, 470, 444) +
    foot(swipe(), '') + '<div class="abs" style="left:88px;bottom:140px">' + SAMPLE + '</div>',

    top('The journal', 2, 5) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:900px">The month at a glance.</h2>'
    '<p class="abs lead" style="left:88px;top:420px;width:860px">Every day shows how your trades ended. Next to each week, its summary. A filter shows one account at a time.</p>' +
    '<div class="abs" style="left:88px;top:610px">' + SAMPLE + '</div>' +
    shot('cal-weeks', 88, 670, 1120, 'bleed-r'),

    top('The journal', 3, 5) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:900px">The chart belongs to the trade.</h2>'
    '<p class="abs lead" style="left:88px;top:520px;width:400px">Screenshot, setup, notes and outcome on every entry.</p>'
    '<p class="abs body" style="left:88px;top:790px;width:400px">Paste a chart straight from the clipboard. No detour through files.</p>' +
    phone('phone-day', 548, 470, 444) +
    foot(SAMPLE, ''),

    top('The journal', 4, 5) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:900px">Mistakes only cost you once.</h2>'
    '<p class="abs lead" style="left:88px;top:420px;width:860px">Write down what a trade taught you. Categories and search bring it back when it matters.</p>' +
    '<div class="abs" style="left:88px;top:610px">' + SAMPLE + '</div>' +
    shot('learnings-3', 88, 690, 1120, 'bleed-r'),

    top('The journal', 5, 5) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:440px">Plan before the open.</h2>'
    '<p class="abs lead" style="left:88px;top:520px;width:410px">HTF and LTF bias before you trade. Afterwards, the check: did it play out?</p>'
    '<div class="abs" style="left:88px;top:930px;width:420px;display:flex;flex-direction:column;gap:18px">'
    '<span class="d h4">Journal</span><span class="d" style="font-size:72px;font-weight:500">€7.99<span class="small" style="font-size:30px;margin-left:12px">a month</span></span>'
    '<span class="small">3 days free. Cancel monthly.</span></div>' +
    phone('phone-outlooks', 548, 470, 444) +
    foot(SITE, ''),
])

# 03 · Educational · three outcomes · carousel (paper) ---------------------
post(3, 'three-ways-a-trade-ends', 'Every trade ends one of three ways', 'Educational', [
    top('Basics', 1, 4) + sheet(
        '<h1 class="abs d" style="left:160px;top:96px;width:760px;font-size:104px;line-height:1">Every trade ends one of three ways.</h1>'
        '<div class="abs" style="left:160px;right:72px;top:560px;display:grid;grid-template-columns:repeat(3,1fr);gap:22px">'
        + ''.join(f'<div style="height:420px;border-radius:16px;background:var(--{k});padding:28px;display:flex;flex-direction:column;justify-content:space-between">'
                  f'<span class="d" style="font-size:96px;font-weight:500">{a}</span><span class="d" style="font-size:30px;font-weight:600">{b}</span></div>'
                  for k, a, b in [('tp', 'TP', 'Take profit'), ('be', 'BE', 'Break even'), ('sl', 'SL', 'Stop loss')]) +
        '</div><div class="abs swipe" style="left:160px;bottom:56px;color:var(--paper-2)">Swipe ' + ARROW + '</div>'),

    top('Basics', 2, 4) + sheet(
        '<div class="abs" style="left:160px;right:72px;top:80px;display:flex;flex-direction:column;gap:0">'
        + ''.join(f'<div style="display:grid;grid-template-columns:150px 1fr;column-gap:28px;padding:46px 0;{"border-top:2px solid var(--paper-rule);" if i else ""}">'
                  f'<span class="chip {k}" style="height:72px;font-size:38px;width:120px">{a}</span>'
                  f'<div style="display:flex;flex-direction:column;gap:12px"><span class="d h4" style="font-size:46px">{b}</span><span class="body" style="font-size:31px">{c}</span></div></div>'
                  for i, (k, a, b, c) in enumerate([
                      ('tp', 'TP', 'Take profit', 'Into the target, as planned. What counts is that the plan worked, not how much it made.'),
                      ('be', 'BE', 'Break even', 'Stop moved to entry, no loss. The discipline people tend to forget.'),
                      ('sl', 'SL', 'Stop loss', 'The stop did its job, as planned. That is a clean trade too.')])) +
        '</div>'
        '<p class="abs d" style="left:160px;right:72px;bottom:64px;font-size:44px;line-height:1.15">Blotter doesn’t count how much you made. It counts whether you followed your system.</p>'),

    top('Basics', 3, 4) + sheet(
        '<span class="abs lbl" style="left:160px;top:96px">Your win rate</span>'
        '<div class="abs d" style="left:160px;top:160px;font-size:100px;line-height:1">TP ÷ (TP + SL)</div>'
        '<p class="abs lead" style="left:160px;top:330px;width:740px">Break evens never count against you. They are not a loss, so they stay out of the maths.</p>'
        '<div class="abs" style="left:160px;right:72px;top:760px;border-top:2px solid var(--paper-ink);padding-top:36px;display:flex;flex-direction:column;gap:26px">'
        '<span class="lbl">Example month</span>'
        '<div style="display:flex;gap:40px;align-items:center" class="d h4">'
        f'<span>{sq("tp", 30)} 12 TP</span><span>{sq("be", 30)} 5 BE</span><span>{sq("sl", 30)} 8 SL</span></div>'
        '<div class="d num" style="font-size:88px;line-height:1.05">12 ÷ 20 = 60%</div>'
        '<span class="note">Hypothetical example.</span></div>'),

    top('Basics', 4, 4) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:900px">One tap after every trade.</h2>'
    '<p class="abs lead" style="left:88px;top:430px;width:860px">Blotter records how a trade ended. Not how much it made. That is how you measure whether you followed your system.</p>' +
    shot('logtrade-result', 88, 760, 904) +
    foot(SITE, ''),
])

# 04 · Psychology · single -------------------------------------------------
LEDGER_ROW = ('<div style="display:grid;grid-template-columns:120px 110px 150px 120px 1fr;align-items:center;column-gap:20px;padding:30px 0;{style}">'
              '<span class="small num" style="color:var(--ink-3)">{t}</span><span class="d" style="font-size:36px;font-weight:600">NQ</span>'
              '<span class="small" style="color:var(--c3)">▲ Long</span>{chip}<span class="small" style="color:var(--ink-2)">{txt}</span></div>')
post(4, 'the-trade-after-a-stop', 'The trade after a stop', 'Trading psychology', [
    top('Trading psychology') +
    '<h1 class="abs d" style="left:88px;top:220px;width:904px;font-size:104px;line-height:1">The trade after a stop is the expensive one.</h1>'
    '<div class="abs" style="left:88px;right:88px;top:700px">'
    '<span class="lbl">Tuesday, 15:47</span>'
    '<div style="margin-top:18px;border-top:2px solid var(--steel)">'
    + LEDGER_ROW.format(style='border-bottom:2px solid var(--surface)', t='15:47', chip='<span class="chip sl">SL</span>', txt='Planned. Stop hit.')
    + LEDGER_ROW.format(style='border-bottom:2px solid var(--surface);opacity:1', t='15:52', chip='<span class="chip ghost">?</span>', txt='Not in the plan. Taken to win it back.')
    + '</div></div>'
    '<p class="abs lead" style="left:88px;top:1060px;width:880px">One stop loss is part of the plan. A second trade out of anger is not. Close the chart, write the learning.</p>' +
    foot(note('Hypothetical example.'), ''),
])

# 05 · Educational · expectancy · carousel ---------------------------------
TAPE10 = ['tp', 'sl', 'sl', 'tp', 'sl', 'sl', 'tp', 'sl', 'tp', 'sl']
post(5, 'expectancy', '40% win rate, still positive', 'Educational', [
    '<div class="s surface" style="position:absolute;inset:0;z-index:-2"></div>' + top('Expectancy', 1, 5) +
    '<div class="abs d num" style="left:80px;top:210px;font-size:368px;line-height:.9;letter-spacing:-0.04em">40%</div>'
    '<h1 class="abs d" style="left:88px;top:600px;width:904px;font-size:96px;line-height:1">win rate.<br><span class="c3">Still positive.</span></h1>'
    '<div class="abs" style="left:88px;top:900px;display:flex;gap:14px">' + ''.join(sq(k, 74, 12) for k in TAPE10) + '</div>'
    '<div class="abs" style="left:88px;top:1010px;display:flex;gap:40px;align-items:baseline">'
    '<span class="d num" style="font-size:64px">+2.0R</span><span class="small">after 10 trades with 1R risk and a 2R target</span></div>' +
    foot(swipe(), note('Hypothetical example.')),

    top('Expectancy', 2, 5) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:904px">Win rate alone says little.</h2>'
    '<p class="abs lead" style="left:88px;top:430px;width:880px">It tells you how often you were right. Not what being right was worth, or what being wrong cost.</p>'
    '<div class="abs" style="left:88px;right:88px;top:780px;display:grid;grid-template-columns:1fr 1fr;gap:24px">'
    f'<div style="background:var(--surface);border-radius:18px;padding:40px;display:flex;flex-direction:column;gap:18px">{sq("tp", 40, 8)}<span class="lbl">4 of 10 trades</span><span class="d num" style="font-size:88px">+2R</span><span class="small">each, at the target</span></div>'
    f'<div style="background:var(--surface);border-radius:18px;padding:40px;display:flex;flex-direction:column;gap:18px">{sq("sl", 40, 8)}<span class="lbl">6 of 10 trades</span><span class="d num" style="font-size:88px">−1R</span><span class="small">each, at the stop</span></div>'
    '</div>' + foot(note('Hypothetical example.'), ''),

    top('Expectancy', 3, 5) +
    '<span class="abs lbl" style="left:88px;top:220px">Expectancy per trade</span>'
    '<div class="abs d" style="left:88px;top:280px;width:904px;font-size:58px;line-height:1.2">(win rate × average win)<br>− (loss rate × average loss)</div>'
    '<hr class="r abs" style="left:88px;right:88px;top:500px">'
    '<div class="abs d num" style="left:88px;top:560px;width:904px;font-size:76px;line-height:1.25">0.4 × 2R − 0.6 × 1R<br><span class="c3">= +0.2R per trade</span></div>'
    '<p class="abs lead" style="left:88px;top:860px;width:880px">Over 10 trades that is +2.0R. A lower win rate can still be positive when the wins are bigger than the losses.</p>' +
    foot(note('Hypothetical example. Not a promise of future results.'), ''),

    top('Expectancy', 4, 5) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:904px">The same numbers in a backtest.</h2>' +
    shot('bt-stats-card', 88, 470, 904) +
    '<p class="abs lead" style="left:88px;top:1200px;width:880px">A sample session in Blotter: 10 trades, 40% win rate, +2.0R. Average per trade: +0.2R.</p>' +
    foot(note('Illustrative sample data, not a real result.'), ''),

    '<div class="s surface" style="position:absolute;inset:0;z-index:-2"></div>' + top('Expectancy', 5, 5) +
    '<h2 class="abs d h1" style="left:88px;top:220px;width:904px">Know your numbers before they cost money.</h2>'
    '<p class="abs lead" style="left:88px;top:760px;width:860px;color:var(--c3)">Backtest your setup candle by candle. Blotter counts every trade in R and keeps the stats per session.</p>'
    '<div class="abs" style="left:88px;top:1040px;display:flex;flex-direction:column;gap:14px"><span class="d h4">Journal + Backtesting</span>'
    '<span class="small" style="color:var(--c3)">€14.99 a month · 3 days free · cancel monthly</span></div>' +
    foot(SITE.replace('lbl', 'lbl c3'), ''),
])

# 06 · Product · backtesting · carousel ------------------------------------
post(6, 'backtesting', 'Replay the market candle by candle', 'Product', [
    top('Backtesting', 1, 5) +
    '<h1 class="abs d h1" style="left:88px;top:220px;width:904px">Replay the market candle by candle.</h1>' +
    '<figure class="abs" style="left:0;top:740px;width:1080px;border-top:2px solid var(--steel)"><img src="' + SHOT + 'bt-chart-cover.jpg" style="display:block;width:100%" alt=""></figure>'
    '<div class="abs" style="left:88px;top:640px">' + swipe() + '</div>'
    '<div class="abs" style="right:88px;top:646px">' + note('Sample session, illustrative data.') + '</div>',

    top('Backtesting', 2, 5) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:904px">Entry, stop, target. Every trade in R.</h2>'
    '<p class="abs lead" style="left:88px;top:440px;width:880px">Drag the lines on the chart or type the prices. Risk, reward and R:R update as you go.</p>' +
    '<div class="abs" style="left:88px;top:600px">' + note('Sample session, illustrative data.') + '</div>' +
    shot('bt-ticket-zoom', 88, 656, 860),

    top('Backtesting', 3, 5) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:904px">Stats for every session.</h2>'
    '<p class="abs lead" style="left:88px;top:420px;width:880px">Win rate, profit factor, average per trade, max drawdown and the equity curve. Every trade listed in R.</p>' +
    shot('bt-stats-card', 88, 620, 904) +
    foot(note('Sample session, illustrative data.'), ''),

    top('Backtesting', 4, 5) +
    '<h2 class="abs d" style="left:88px;top:220px;width:460px;font-size:76px;line-height:1.04">Your own price data.</h2>'
    '<div class="abs" style="left:88px;top:500px;width:420px;display:flex;flex-direction:column;gap:34px">'
    + ''.join(f'<div style="display:grid;grid-template-columns:56px 1fr;gap:10px"><span class="d c2" style="font-size:44px">{i}</span>'
              f'<div style="display:flex;flex-direction:column;gap:6px"><span class="d" style="font-size:36px">{a}</span><span class="small">{b}</span></div></div>'
              for i, a, b in [(1, 'Download', '1-minute data, once. The built-in guide shows where.'),
                              (2, 'Import', 'Drop the file into Blotter.'),
                              (3, 'Replay', 'From 1 minute to monthly, switched with one click.')]) +
    '</div>' + shot('bt-data', 576, 220, 416) +
    foot('<span class="small">Six markets. The data stays private in your account.</span>', ''),

    top('Backtesting', 5, 5) +
    '<h2 class="abs d h1" style="left:88px;top:220px;width:904px">Test your setup before it costs money.</h2>'
    '<div class="abs" style="left:88px;top:820px;display:flex;flex-direction:column;gap:16px"><span class="d h4">Journal + Backtesting</span>'
    '<span class="d" style="font-size:88px">€14.99<span class="small" style="font-size:32px;margin-left:14px">a month</span></span>'
    '<span class="small">3 days free. Cancel monthly.</span></div>' +
    foot(SITE, ''),
])

# 07 · Analytics · profit factor · single ----------------------------------
def blocks(kind, n, size=74, gap=12):
    return '<div style="display:flex;gap:%dpx">' % gap + ''.join(sq(kind, size, 10) for _ in range(n)) + '</div>'


post(7, 'profit-factor', 'Profit factor in one picture', 'Analytics', [
    top('Analytics') +
    '<h1 class="abs d" style="left:88px;top:220px;width:904px;font-size:104px;line-height:1">Profit factor, in one picture.</h1>'
    '<div class="abs" style="left:88px;right:88px;top:560px;display:flex;flex-direction:column;gap:34px">'
    '<div style="display:flex;flex-direction:column;gap:14px"><span class="lbl">Won · 4 TP × 2R</span>' + blocks('tp', 8) + '<span class="d num" style="font-size:44px">8R</span></div>'
    '<div style="display:flex;flex-direction:column;gap:14px"><span class="lbl">Lost · 6 SL × 1R</span>' + blocks('sl', 6) + '<span class="d num" style="font-size:44px">6R</span></div>'
    '</div>'
    '<div class="abs" style="left:88px;right:88px;top:1080px;border-top:2px solid var(--steel);padding-top:30px;display:flex;justify-content:space-between;align-items:flex-end">'
    '<p class="lead" style="width:520px">Everything won, divided by everything lost. Above 1, the system earns more than it costs.</p>'
    '<div class="d num" style="font-size:132px;line-height:.9">1.33</div></div>' +
    foot(note('Hypothetical example.'), '<span class="lbl">8R ÷ 6R</span>'),
])

# 08 · Build in public · design · carousel ---------------------------------
PAL = [('#061222', 'Night', 'ink'), ('#123249', 'Surface', 'ink'), ('#2D5B75', 'Steel', 'ink'), ('#447794', 'Steel light', 'ink'),
       ('#7FA9C4', 'Candle 2', 'night'), ('#CFE1EE', 'Candle 3', 'night'), ('#EEF3F7', 'Paper', 'night')]
post(8, 'why-night-blue', 'Why Blotter is night blue', 'Build in public', [
    top('Build in public', 1, 4) +
    '<h1 class="abs d h1" style="left:88px;top:220px;width:904px">Why Blotter is night blue.</h1>'
    '<div class="abs" style="left:0;right:0;top:640px;bottom:0;display:grid;grid-template-columns:repeat(7,1fr)">'
    + ''.join(f'<div style="background:{c};display:flex;flex-direction:column;justify-content:flex-end;padding:0 0 40px 18px;gap:6px;color:var(--{t});{"border-left:2px solid var(--surface)" if i == 0 else ""}">'
              f'<span style="font-size:24px;font-weight:600;writing-mode:vertical-rl;transform:rotate(180deg)">{n} · {c}</span></div>'
              for i, (c, n, t) in enumerate(PAL)) + '</div>',

    top('Build in public', 2, 4) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:904px">Colour only where it means something.</h2>'
    '<div class="abs" style="left:88px;right:88px;top:500px;display:grid;grid-template-columns:repeat(3,1fr);gap:24px">'
    + ''.join(f'<div style="display:flex;flex-direction:column;gap:14px">{sq(k, 120, 14)}<span class="d h4">{a}</span><span class="small">{b}</span></div>'
              for k, a, b in [('tp', 'Green', 'A take profit.'), ('sl', 'Red', 'A stop loss.'), ('be', 'Grey', 'A break even.')]) +
    '</div><p class="abs lead" style="left:88px;top:860px;width:880px">Everything else stays blue. When colour shows up, it carries information.</p>' +
    shot('cal-summary', 88, 1050, 640) +
    foot('', ''),

    top('Build in public', 3, 4) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:904px">Two typefaces.</h2>'
    '<div class="abs" style="left:88px;right:88px;top:420px;display:grid;grid-template-columns:1fr 1fr;gap:24px">'
    '<div style="border-top:2px solid var(--steel);padding-top:28px;display:flex;flex-direction:column;gap:20px"><span class="lbl">Headlines</span>'
    '<span class="d" style="font-size:240px;line-height:.9">Aa</span><span class="d h4">Archivo</span><span class="small">Slightly wide, medium weight. Calm, not loud.</span></div>'
    '<div style="border-top:2px solid var(--steel);padding-top:28px;display:flex;flex-direction:column;gap:20px"><span class="lbl">Everything you read</span>'
    '<span style="font-size:240px;line-height:.9;font-weight:400">Aa</span><span style="font-size:40px;font-weight:500">IBM Plex Sans</span><span class="small">Made for interfaces and numbers.</span></div>'
    '</div><p class="abs lead" style="left:88px;top:1000px;width:880px">Both are served from Blotter itself. No request to a third-party font server.</p>' + foot('', ''),

    top('Build in public', 4, 4) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:904px">15 themes. Deep sea is the default.</h2>'
    '<p class="abs lead" style="left:88px;top:430px;width:860px">Dark or light. The journal looks the way you work.</p>' +
    shot('themes', 88, 640, 904) +
    foot('', ''),
])

# 09 · Psychology · break even · single (paper) ----------------------------
post(9, 'break-even-is-a-result', 'Break even is a result', 'Trading psychology', [
    top('Trading psychology') + sheet(
        '<div class="abs" style="left:160px;top:110px;display:flex;align-items:center;gap:24px"><span class="chip be" style="height:96px;width:160px;font-size:56px">BE</span>'
        '<span class="lbl" style="font-size:30px">Break even</span></div>'
        '<h1 class="abs d" style="left:160px;top:300px;width:760px;font-size:120px;line-height:.98">Break even is a result.</h1>'
        '<p class="abs lead" style="left:160px;top:720px;width:740px;color:var(--paper-ink)">Stop moved to entry. No loss.<br>The discipline people tend to forget.</p>'
        '<p class="abs body" style="left:160px;top:960px;width:740px">In Blotter, break evens never count against your win rate: TP ÷ (TP + SL).</p>'),
])

# 10 · Product · demo prop accounts · carousel -----------------------------
post(10, 'demo-prop-accounts', 'Demo prop accounts for backtesting', 'Product', [
    top('Demo prop accounts', 1, 5) +
    '<h1 class="abs d" style="left:88px;top:220px;width:904px;font-size:104px;line-height:1">Backtest as if on your prop account.</h1>'
    '<div class="abs" style="left:88px;top:560px">' + DEMO + '</div>' +
    shot('prop-cards', 88, 680, 1120, 'bleed-r') +
    '<div class="abs" style="right:88px;top:568px">' + swipe() + '</div>',

    top('Demo prop accounts', 2, 5) +
    '<h2 class="abs d" style="left:88px;top:220px;width:400px;font-size:68px;line-height:1.04">CFDs in lots from 0.01.</h2>'
    '<p class="abs lead" style="left:88px;top:520px;width:420px">Bid and ask, spread, commission and margin.</p>'
    '<p class="abs body" style="left:88px;top:760px;width:420px">Set your risk, and Blotter works out the lots from your stop.</p>' +
    shot('prop-cfd-zoom', 520, 220, 472) +
    foot(DEMO, ''),

    top('Demo prop accounts', 3, 5) +
    '<h2 class="abs d" style="left:88px;top:220px;width:400px;font-size:68px;line-height:1.04">Futures in whole contracts.</h2>'
    '<p class="abs lead" style="left:88px;top:520px;width:420px">Mini or micro. Stop and target in ticks.</p>'
    '<p class="abs body" style="left:88px;top:760px;width:420px">Commission per round turn on every trade.</p>' +
    shot('prop-fut-zoom', 520, 220, 472) +
    foot(DEMO, ''),

    top('Demo prop accounts', 4, 5) +
    '<h2 class="abs d" style="left:88px;top:220px;width:400px;font-size:68px;line-height:1.04">The rules, checked as you test.</h2>'
    '<p class="abs lead" style="left:88px;top:600px;width:420px">Profit target, daily loss and max loss, static or trailing.</p>'
    '<p class="abs body" style="left:88px;top:860px;width:420px">Hit a limit and Blotter closes the position, as the rules say.</p>' +
    shot('prop-rules-zoom', 520, 220, 472) +
    foot(DEMO, ''),

    top('Demo prop accounts', 5, 5) +
    '<h2 class="abs d h1" style="left:88px;top:220px;width:904px">Practise the rules before they count.</h2>'
    '<div class="abs" style="left:88px;top:820px;display:flex;flex-direction:column;gap:16px"><span class="d h4">Pro</span>'
    '<span class="d" style="font-size:88px">€22.99<span class="small" style="font-size:32px;margin-left:14px">a month</span></span>'
    '<span class="small">Journal, backtesting and demo prop accounts.<br>3 days free. Cancel monthly.</span></div>' +
    '<p class="abs note" style="left:88px;bottom:130px;width:800px">Prop accounts in Blotter are demo accounts for backtesting. No real money, no real orders.</p>' +
    foot(SITE, ''),
])

# 11 · Engagement · A or B · single (paper) --------------------------------
def card(letter, chip, r, text):
    return (f'<div style="border:2px solid var(--paper-ink);border-radius:18px;padding:36px;display:flex;flex-direction:column;gap:24px;background:var(--paper)">'
            f'<div style="display:flex;justify-content:space-between;align-items:center"><span class="d" style="font-size:96px">{letter}</span>{chip}</div>'
            f'<span class="d num" style="font-size:64px">{r}</span><span class="body" style="font-size:30px;color:var(--paper-ink)">{text}</span></div>')


post(11, 'which-trade-was-better', 'Which trade was better?', 'Engagement', [
    top('Your take') + sheet(
        '<h1 class="abs d" style="left:160px;top:96px;width:760px;font-size:104px;line-height:1">Which trade was better?</h1>'
        '<div class="abs" style="left:160px;right:72px;top:420px;display:grid;grid-template-columns:1fr 1fr;gap:24px">'
        + card('A', '<span class="chip sl">SL</span>', '−1R', 'Setup from the outlook. Stop where the plan said. Stopped out.')
        + card('B', '<span class="chip tp">TP</span>', '+2R', 'No setup. Entered because price was moving. Target hit.') +
        '</div><p class="abs lead" style="left:160px;top:1010px;width:760px;color:var(--paper-ink)">A or B? Tell us in the comments.</p>'),
])

# 12 · Educational · position size · carousel ------------------------------
ROW = ('<div style="display:flex;justify-content:space-between;align-items:baseline;padding:26px 0;border-bottom:2px solid var(--surface)">'
       '<span class="small">{a}</span><span class="d num" style="font-size:44px">{b}</span></div>')
post(12, 'size-by-the-stop', 'Size by the stop, not by the feeling', 'Educational', [
    top('Risk', 1, 4) +
    '<h1 class="abs d" style="left:88px;top:220px;width:904px;font-size:104px;line-height:1">Size by the stop.<br><span class="c2">Not by the feeling.</span></h1>'
    '<div class="abs" style="left:88px;right:88px;top:720px;border-top:2px solid var(--steel);border-bottom:2px solid var(--steel);padding:56px 0;text-align:left">'
    '<div class="d" style="font-size:132px;line-height:1"><span class="c3">Risk</span> ÷ <span class="c2">Stop</span></div>'
    '<div class="d" style="font-size:56px;line-height:1.1;margin-top:18px">= position size</div>'
    '<p class="small" style="margin-top:28px;width:800px">Risk is what you are willing to lose. Stop is what one unit loses if price reaches your stop.</p></div>' +
    foot(swipe(), ''),

    top('Risk', 2, 4) +
    '<h2 class="abs d" style="left:88px;top:220px;width:904px;font-size:76px;line-height:1.04">A worked example, futures.</h2>'
    '<div class="abs" style="left:88px;right:88px;top:440px">'
    + ROW.format(a='Account', b='$50,000')
    + ROW.format(a='Risk per trade, 0.5%', b='$250')
    + ROW.format(a='Stop, 25 points', b='100 ticks')
    + ROW.format(a='Micro contract, $0.50 per tick', b='$50 per contract')
    + ROW.format(a='$250 ÷ $50', b='5 contracts')
    + '<div style="display:flex;justify-content:space-between;align-items:baseline;padding:30px 0"><span class="small" style="color:var(--ink)">With commission, to stay under $250</span>'
      '<span class="d num c3" style="font-size:56px">4 contracts</span></div>'
    + '</div>' + foot(note('Hypothetical example. Tick values and costs depend on the contract.'), ''),

    top('Risk', 3, 4) +
    '<h2 class="abs d" style="left:88px;top:220px;width:440px;font-size:76px;line-height:1.04">Blotter does the maths.</h2>'
    '<p class="abs lead" style="left:88px;top:520px;width:420px">Enter your risk in percent or dollars and set the stop.</p>'
    '<p class="abs body" style="left:88px;top:780px;width:420px">“Size by risk” works out the contracts, commission included: 4 micro contracts, $204 at risk.</p>' +
    shot('prop-fut-zoom', 520, 220, 472) +
    foot(DEMO, ''),

    top('Risk', 4, 4) +
    '<h2 class="abs d h1" style="left:88px;top:220px;width:904px">Same risk on every trade.</h2>'
    '<p class="abs lead" style="left:88px;top:500px;width:860px">A wide stop means a smaller size. A tight stop, a bigger one. The loss stays what you planned.</p>'
    '<div class="abs" style="left:88px;right:88px;top:760px;display:flex;flex-direction:column;gap:0">'
    + ''.join(f'<div style="display:grid;grid-template-columns:230px 1fr 150px;align-items:center;gap:24px;padding:30px 0;border-top:2px solid var(--{line})">'
              f'<div style="display:flex;flex-direction:column;gap:6px"><span class="lbl">Stop</span><span class="d num" style="font-size:48px">{stop}</span></div>'
              f'<div style="display:flex;flex-direction:column;gap:12px"><span class="lbl">{n} micro contracts</span><div style="display:flex;gap:8px">'
              + ''.join('<span style="width:36px;height:36px;border-radius:7px;background:var(--steel-hi)"></span>' for _ in range(n)) +
              f'</div></div><div style="display:flex;flex-direction:column;gap:6px;text-align:right"><span class="lbl">Risk</span><span class="d num" style="font-size:48px">$200</span></div></div>'
              for line, stop, n in [('steel', '50 pt', 2), ('surface', '10 pt', 10)]) +
    '</div>'
    '<p class="abs note" style="left:88px;top:1150px;width:860px">Hypothetical example, micro contract at $2 per point, costs left out.</p>' +
    '<p class="abs small" style="left:88px;bottom:130px;width:800px">Size by risk is part of the demo prop accounts in Blotter Pro.</p>' +
    foot(SITE, ''),
])

# 13 · Educational · trade review checklist · single (paper) ---------------
QS = ['Was the setup in my outlook before the session?', 'Did I enter where the plan said, not earlier?',
      'Was the size set by the stop?', 'Did I move the stop for a reason, or out of fear?', 'What would I do the same way next time?']
post(13, 'five-questions-after-every-trade', 'Five questions after every trade', 'Educational', [
    top('Trade review') + sheet(
        '<span class="abs lbl" style="left:160px;top:96px">Save this for your next session</span>'
        '<h1 class="abs d" style="left:160px;top:150px;width:760px;font-size:84px;line-height:1">Five questions after every trade.</h1>'
        '<div class="abs" style="left:160px;right:72px;top:420px;display:flex;flex-direction:column">'
        + ''.join(f'<div style="display:grid;grid-template-columns:56px 1fr;gap:22px;align-items:start;padding:24px 0;{"border-top:2px solid var(--paper-rule)" if i else ""}">'
                  f'<span style="width:44px;height:44px;border:3px solid var(--paper-ink);border-radius:8px;margin-top:2px"></span>'
                  f'<span class="d" style="font-size:35px;line-height:1.2;font-weight:500">{q}</span></div>' for i, q in enumerate(QS)) +
        '</div><p class="abs body" style="left:160px;bottom:56px;width:760px">Write the answer to the last one down as a learning.</p>'),
])

# 14 · Analytics · a month of trades · single ------------------------------
MONTH = ['tp', 'sl', 'be', 'tp', 'sl', 'tp', 'sl', 'tp', 'sl', 'tp', 'tp', 'tp', 'be', 'sl', 'tp', 'sl', 'tp', 'be', 'tp', 'sl', 'tp', 'be', 'tp', 'sl', 'be']
post(14, 'a-month-in-25-trades', 'A month in 25 trades', 'Analytics', [
    top('Analytics') +
    '<h1 class="abs d" style="left:88px;top:220px;width:904px;font-size:104px;line-height:1">25 trades.<br>One month.</h1>'
    '<div class="abs" style="left:88px;top:500px;display:grid;grid-template-columns:repeat(5,120px);gap:18px">'
    + ''.join(sq(k, 120, 14) for k in MONTH) + '</div>'
    '<div class="abs" style="left:820px;right:88px;top:500px;display:flex;flex-direction:column;gap:30px">'
    + ''.join(f'<div style="display:flex;flex-direction:column;gap:8px;border-top:2px solid var(--steel);padding-top:14px">{sq(k, 22, 5)}<span class="d num" style="font-size:52px">{v}</span><span class="note">{t}</span></div>'
              for k, v, t in [('tp', '12', 'TP'), ('be', '5', 'BE'), ('sl', '8', 'SL')]) +
    '<div style="display:flex;flex-direction:column;gap:8px;border-top:2px solid var(--steel);padding-top:14px"><span class="d num" style="font-size:52px">60%</span><span class="note">win rate</span></div>'
    '</div>'
    '<p class="abs lead" style="left:88px;top:1206px;width:880px">Read it like a tape: streaks, break evens, the week it went wrong.</p>' +
    foot(note('Sample month in the journal, oldest first. Win rate TP ÷ (TP + SL).'), ''),
])

# 15 · Brand · plans · single ---------------------------------------------
BIG_CANDLES = ('<svg class="abs" style="left:540px;top:150px" width="460" height="560" viewBox="0 0 460 560" aria-hidden="true">'
               '<rect x="40" y="320" width="100" height="170" rx="14" fill="#447794"/><rect x="84" y="250" width="12" height="300" rx="6" fill="#447794"/>'
               '<rect x="180" y="200" width="100" height="190" rx="14" fill="#7FA9C4"/><rect x="224" y="120" width="12" height="340" rx="6" fill="#7FA9C4"/>'
               '<rect x="320" y="70" width="100" height="200" rx="14" fill="#CFE1EE"/><rect x="364" y="10" width="12" height="320" rx="6" fill="#CFE1EE"/></svg>')
PLAN = ('<div style="display:grid;grid-template-columns:1fr auto;align-items:center;padding:28px 0;border-top:2px solid var(--{line})">'
        '<div style="display:flex;flex-direction:column;gap:6px"><span class="d" style="font-size:40px">{a}</span><span class="small">{b}</span></div>'
        '<span class="d num" style="font-size:52px">{c}</span></div>')
post(15, 'stick-to-the-system', 'Stick to the system', 'Brand', [
    top('Plans') + BIG_CANDLES +
    '<h1 class="abs d" style="left:88px;top:220px;width:520px;font-size:120px;line-height:.98">Stick to the system.</h1>'
    '<div class="abs" style="left:88px;right:88px;top:780px">'
    + PLAN.format(line='steel', a='Journal', b='Calendar, learnings, outlooks, screenshots', c='€7.99')
    + PLAN.format(line='surface', a='Journal + Backtesting', b='Plus the market to replay', c='€14.99')
    + PLAN.format(line='surface', a='Pro', b='Plus demo prop accounts for futures and CFDs', c='€22.99')
    + '</div>' +
    foot('<span class="small" style="color:var(--c3)">3 days free. A month at a time.</span>', SITE),
])
