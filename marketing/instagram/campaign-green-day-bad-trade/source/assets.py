"""Green day, bad trade. Feed posts (1080 x 1440) and Story frames (1080 x 1920).

Uses the brand pieces from ../../source/slides.py and the campaign layer campaign.css.
build.py writes every frame to <set>/<id>/source/ and renders it to PNG.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'source'))
from slides import top, sq, note, foot, swipe, LOGO, ARROW, BIG_CANDLES  # noqa: E402

SHOT = '../../../../source/assets/screens/'       # from <set>/<id>/source/
HASH = '<span class="hash">#GreenDayBadTrade</span>'
SITE = '<span class="lbl">blotterjournal.com · link in bio</span>'
HYPO = note('Hypothetical trade. Judged by the decision, not the result.')
COL = {'tp': 'var(--tp)', 'sl': 'var(--sl)', 'be': 'var(--be)'}
LABEL = {'tp': 'Take profit', 'sl': 'Stop loss', 'be': 'Break even'}


def shot(name, left, top_, width, cls=''):
    return f'<figure class="shot {cls}" style="left:{left}px;top:{top_}px;width:{width}px"><img src="{SHOT}{name}.jpg" alt=""></figure>'


def phone(name, left, top_, width=440):
    return f'<figure class="phone" style="left:{left}px;top:{top_}px;width:{width}px"><img src="{SHOT}{name}.jpg" alt=""></figure>'


def stamp(text, size=116, extra=''):
    return f'<span class="stamp" style="font-size:{size}px;{extra}">{text}</span>'


def big_lines(lines, size, top_, left=80, lh=.9):
    """lines: [(text, colour or None)]"""
    return (f'<div class="abs big" style="left:{left}px;top:{top_}px;font-size:{size}px;line-height:{lh}">'
            + '<br>'.join(f'<span style="color:{c}">{t}</span>' if c else t for t, c in lines) + '</div>')


FEED, STORIES = [], []


def feed(fid, slug, title, phase, date, frames):
    FEED.append({'id': fid, 'slug': slug, 'title': title, 'phase': phase, 'date': date, 'frames': frames})


def story(sid, slug, title, phase, date, frames):
    STORIES.append({'id': sid, 'slug': slug, 'title': title, 'phase': phase, 'date': date, 'frames': frames})


# ================================================================ FEED

# F01 · teaser ----------------------------------------------------------------
feed('f01', 'teaser', 'Green day, bad trade. (teaser)', 'Tease', 'Thu 3 Dec', [
    top('#GreenDayBadTrade') +
    big_lines([('Green', 'var(--tp)'), ('day,', 'var(--tp)'), ('bad', None), ('trade.', None)], 236, 200) +
    foot('<span class="d" style="font-size:44px">Monday.</span>', ''),
])

# F02 · manifesto ---------------------------------------------------------------
GREEN_FEED = ('<div class="abs" style="left:88px;top:560px;display:grid;grid-template-columns:repeat(8,92px);gap:16px">'
              + ''.join(sq('tp', 92, 12) for _ in range(32)) + '</div>')
feed('f02', 'manifesto', 'The manifesto', 'Launch', 'Mon 7 Dec', [
    top('Manifesto', 1, 7) +
    big_lines([('Green day,', 'var(--tp)')], 150, 220) +
    '<div class="abs" style="left:96px;top:400px">' + stamp('Bad trade.', 112) + '</div>' +
    big_lines([('Red day,', 'var(--sl)')], 150, 700) +
    '<div class="abs" style="left:96px;top:880px">' + stamp('Good trade.', 112) + '</div>' +
    foot(swipe(), HASH),

    top('Manifesto', 2, 7) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:904px">The trading feed runs on green.</h2>' + GREEN_FEED +
    '<p class="abs lead" style="left:88px;top:1040px;width:880px;color:var(--ink)">Green days. Green screenshots.<br>Green certificates.</p>' +
    foot('', HASH),

    top('Manifesto', 3, 7) +
    '<h1 class="abs d" style="left:88px;top:220px;width:904px;font-size:120px;line-height:.98">Green says nothing about the trade.</h1>'
    '<p class="abs lead" style="left:88px;top:760px;width:860px">It tells you what the market did after you clicked.</p>' +
    foot('', HASH),

    top('Manifesto', 4, 7) +
    '<div class="abs big" style="left:80px;top:200px;font-size:300px;color:var(--tp)">+2R</div>'
    '<div class="abs facts" style="left:88px;top:520px"><span>Without a setup.</span></div>'
    '<div class="abs" style="left:96px;top:700px">' + stamp('Bad trade.') + '</div>'
    '<p class="abs lead" style="left:88px;top:1000px;width:860px;color:var(--ink)">You just got paid for it.</p>' +
    foot(HYPO, ''),

    top('Manifesto', 5, 7) +
    '<div class="abs big" style="left:80px;top:200px;font-size:300px;color:var(--sl)">−1R</div>'
    '<div class="abs facts" style="left:88px;top:520px"><span>With a plan.</span></div>'
    '<div class="abs" style="left:96px;top:700px">' + stamp('Good trade.') + '</div>'
    '<p class="abs lead" style="left:88px;top:1000px;width:860px;color:var(--ink)">It just cost you 1R.</p>' +
    foot(HYPO, ''),

    top('Manifesto', 6, 7) +
    '<h1 class="abs d" style="left:88px;top:220px;width:904px;font-size:112px;line-height:1">Get paid for bad trades often enough and you’ll make more of them.</h1>' +
    foot('', HASH),

    top('Manifesto', 7, 7) +
    '<h2 class="abs d" style="left:88px;top:220px;width:904px;font-size:76px;line-height:1.04">So we built a journal that doesn’t care about your balance.</h2>'
    '<p class="abs lead" style="left:88px;top:520px;width:860px;color:var(--c3)">It cares whether you did what you said you would.</p>'
    '<div class="abs" style="left:88px;top:780px;display:flex;align-items:center;gap:22px"><svg width="96" height="96" viewBox="0 0 26 26" aria-hidden="true">'
    + LOGO[LOGO.index('>') + 1:]
    + '<span class="d" style="font-size:88px;font-weight:600">Blotter</span></div>'
    '<p class="abs d" style="left:88px;top:940px;width:880px;font-size:56px;line-height:1.1">Measure your discipline.<br><span class="c2">Not your account balance.</span></p>' +
    foot(SITE, HASH),
])


# Verdicts ----------------------------------------------------------------------
def verdict(n, r, kind, facts, verdict_text):
    return (top(f'Verdict {n:02d}') +
            f'<div class="abs big" style="left:76px;top:190px;font-size:340px;color:{COL[kind]}">{r}</div>'
            f'<div class="abs" style="left:88px;top:540px;display:flex;align-items:center;gap:18px"><span class="chip {kind}">{kind.upper()}</span>'
            f'<span class="lbl" style="font-size:30px">{LABEL[kind]}</span></div>'
            '<div class="abs facts" style="left:88px;top:660px;width:904px">' + ''.join(f'<span>{f}</span>' for f in facts) + '</div>'
            f'<div class="abs" style="left:96px;top:900px">{stamp(verdict_text)}</div>'
            '<p class="abs d c3" style="left:88px;top:1160px;font-size:48px">Agree?</p>' +
            foot(HYPO, HASH))


V = [(1, '+2R', 'tp', ['No setup.', 'Entered because it was moving.'], 'Bad trade.', 'Tue 8 Dec'),
     (2, '−1R', 'sl', ['Entry, stop and target', 'exactly as planned.'], 'Good trade.', 'Wed 9 Dec'),
     (3, '+3R', 'tp', ['Moved the stop twice', 'to stay in.'], 'Bad trade.', 'Fri 11 Dec'),
     (4, '0R', 'be', ['Stop to entry at 1R,', 'as the plan says.'], 'Good trade.', 'Mon 14 Dec'),
     (5, '+1R', 'tp', ['Doubled the size to win', 'back the last loss.'], 'Bad trade.', 'Tue 15 Dec'),
     (6, '−1R', 'sl', ['Stopped out. Then closed', 'the chart for the day.'], 'Good trade.', 'Wed 16 Dec')]
FIDS = {1: 'f03', 2: 'f04', 3: 'f06', 4: 'f07', 5: 'f08', 6: 'f09'}

for n, r, kind, facts, vt, date in V[:2]:
    feed(FIDS[n], f'verdict-{n:02d}', f'Verdict {n:02d} · {r}, {vt[:-1].lower()}', 'Debate', date, [verdict(n, r, kind, facts, vt)])

# F05 · unpopular opinion --------------------------------------------------------
feed('f05', 'unpopular-opinion', 'Unpopular opinion', 'Debate', 'Thu 10 Dec', [
    top('Unpopular opinion') +
    '<h1 class="abs d" style="left:88px;top:220px;width:904px;font-size:120px;line-height:.98">Your best trade this month lost money.</h1>'
    '<p class="abs lead" style="left:88px;top:640px;width:860px">If it was the one where you followed every rule.</p>'
    '<div class="abs" style="left:88px;top:900px;display:flex;align-items:center;gap:30px"><span class="chip sl" style="height:96px;min-width:170px;font-size:52px">−1R</span>'
    + stamp('Best trade.', 92) + '</div>' +
    foot('<span class="d c3" style="font-size:44px">Agree or disagree?</span>', HASH),
])

for n, r, kind, facts, vt, date in V[2:]:
    feed(FIDS[n], f'verdict-{n:02d}', f'Verdict {n:02d} · {r}, {vt[:-1].lower()}', 'Debate', date, [verdict(n, r, kind, facts, vt)])

# F10 · how Blotter judges a trade -----------------------------------------------
feed('f10', 'how-blotter-judges-a-trade', 'How Blotter judges a trade', 'Proof', 'Thu 17 Dec', [
    top('Inside the journal', 1, 5) +
    '<h1 class="abs d" style="left:88px;top:220px;width:904px;font-size:104px;line-height:1">The journal doesn’t show your P&amp;L.</h1>'
    '<p class="abs d c2" style="left:88px;top:560px;font-size:64px">On purpose.</p>'
    '<p class="abs lead" style="left:88px;top:700px;width:420px">It shows what you decided, and how it ended.</p>' +
    phone('phone-day', 548, 660, 420) +
    '<div class="abs" style="left:88px;bottom:64px">' + swipe() + '</div>',

    top('Inside the journal', 2, 5) +
    '<h2 class="abs d" style="left:88px;top:220px;width:440px;font-size:84px;line-height:1.02">Before: the plan.</h2>'
    '<p class="abs lead" style="left:88px;top:520px;width:410px">Write the outlook before the session: bias, levels, what you won’t do.</p>'
    '<p class="abs body" style="left:88px;top:900px;width:410px">Afterwards, rate it: played out, or didn’t.</p>' +
    phone('phone-outlooks', 548, 220, 444) +
    foot(note('Sample data in the journal.'), ''),

    top('Inside the journal', 3, 5) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:904px">During: the trade.</h2>'
    '<p class="abs lead" style="left:88px;top:420px;width:880px">Setup, chart, notes, and how it ended: TP, BE or SL. There is no field for the money.</p>' +
    shot('logtrade-result', 88, 720, 904) +
    foot(note('Sample data in the journal.'), ''),

    top('Inside the journal', 4, 5) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:904px">After: the lesson.</h2>'
    '<p class="abs lead" style="left:88px;top:420px;width:880px">Bad trades become learnings, so they only cost you once.</p>' +
    '<div class="abs" style="left:88px;top:610px">' + note('Sample data in the journal.') + '</div>' +
    shot('learnings-3', 88, 670, 1120, 'bleed-r'),

    top('Inside the journal', 5, 5) +
    '<h2 class="abs d h2" style="left:88px;top:220px;width:904px">Your month, measured by discipline.</h2>' +
    shot('cal-summary', 88, 560, 904) +
    '<div class="abs" style="left:88px;top:1140px;display:flex;flex-direction:column;gap:12px"><span class="d h4">Journal from €7.99 a month</span>'
    '<span class="small">3 days free. Cancel monthly.</span></div>' +
    foot(SITE, HASH),
])

# F11 · the verdicts -------------------------------------------------------------
SHORT = {1: 'No setup', 2: 'Exactly as planned', 3: 'Moved the stop twice', 4: 'Stop to entry, as planned', 5: 'Doubled the size', 6: 'Then closed the chart'}
feed('f11', 'six-verdicts', 'Six trades. Six verdicts.', 'Proof', 'Fri 18 Dec', [
    top('The verdicts') +
    '<h1 class="abs d" style="left:88px;top:220px;width:904px;font-size:104px;line-height:1">Six trades.<br>Six verdicts.</h1>'
    '<div class="abs" style="left:88px;right:88px;top:520px">'
    + ''.join(f'<div class="vrow"><span class="chip {k}" style="height:64px;font-size:34px;width:150px">{r}</span>'
              f'<span class="d" style="font-size:36px;color:var(--ink-2)">{SHORT[n]}</span>'
              f'<span class="d" style="font-size:40px;text-align:right">{vt}</span></div>' for n, r, k, _, vt, _ in V) +
    '</div>' +
    foot('<span class="d c3" style="font-size:44px">Where do you disagree?</span>', HASH),
])

# F12 · closing line -------------------------------------------------------------
feed('f12', 'red-day-good-trade', 'Red day, good trade.', 'Proof', 'Sun 20 Dec', [
    top('#GreenDayBadTrade') +
    big_lines([('Red', 'var(--sl)'), ('day,', 'var(--sl)'), ('good', None), ('trade.', None)], 236, 200) +
    '<p class="abs d" style="left:88px;top:1090px;width:880px;font-size:48px;line-height:1.1">Blotter. Measure your discipline.<br><span class="c2">Not your account balance.</span></p>' +
    foot(SITE, '<span class="small" style="color:var(--c3)">3 days free</span>'),
])


# ================================================================ STORIES  (safe area 250 to 1670 px)
def stop_(label):
    return (f'<div class="top" style="top:250px"><div class="brand">{LOGO}<span>Blotter</span></div>'
            f'<div class="meta"><span>{label}</span></div></div>')


def sfoot(left='', right=''):
    return f'<div class="foot" style="bottom:260px"><div>{left}</div><div>{right}</div></div>'


story('st1', 'teaser', 'Teaser', 'Tease', 'Thu 3 – Sat 5 Dec', [
    stop_('#GreenDayBadTrade') +
    '<h1 class="abs d" style="left:88px;top:640px;width:904px;font-size:132px;line-height:.98">The trading feed has a green problem.</h1>',

    stop_('#GreenDayBadTrade') +
    '<div class="abs" style="left:88px;top:420px;display:grid;grid-template-columns:repeat(8,92px);gap:16px">' + ''.join(sq('tp', 92, 12) for _ in range(48)) + '</div>'
    '<h2 class="abs d h2" style="left:88px;top:1100px;width:904px">Everyone posts the green day.</h2>',

    stop_('#GreenDayBadTrade') +
    '<h1 class="abs d" style="left:88px;top:700px;width:904px;font-size:132px;line-height:.98">Nobody asks how it was traded.</h1>',

    stop_('#GreenDayBadTrade') +
    '<h1 class="abs d" style="left:88px;top:420px;width:904px;font-size:132px;line-height:.98">Monday, we say it out loud.</h1>',
])

story('st2', 'launch', 'Launch', 'Launch', 'Mon 7 Dec', [
    stop_('#GreenDayBadTrade') + big_lines([('Green', 'var(--tp)'), ('day,', 'var(--tp)'), ('bad', None), ('trade.', None)], 236, 540),
    stop_('#GreenDayBadTrade') + big_lines([('Red', 'var(--sl)'), ('day,', 'var(--sl)'), ('good', None), ('trade.', None)], 236, 540),
    stop_('#GreenDayBadTrade') +
    '<h1 class="abs d" style="left:88px;top:640px;width:904px;font-size:120px;line-height:1">A trade is good or bad before you know the result.</h1>',
    stop_('New post') +
    '<h2 class="abs d h2" style="left:88px;top:420px;width:904px">The whole manifesto is on our feed.</h2>'
    '<figure class="shot" style="left:250px;top:700px;width:560px"><img src="../../../feed/f02-manifesto/f02-manifesto-01.png" alt=""></figure>',
    stop_('#GreenDayBadTrade') +
    '<h1 class="abs d" style="left:88px;top:420px;width:904px;font-size:132px;line-height:.98">Blotter is live.</h1>'
    '<p class="abs lead" style="left:88px;top:720px;width:880px;color:var(--ink)">The journal that measures your discipline, not your account balance. 3 days free.</p>',
])

Q = [('+2R', 'tp', ['Second trade of the day,', 'taken to win back the first.'], 'Bad trade.', 'Revenge with a happy ending is still revenge.'),
     ('−1R', 'sl', ['Setup from your outlook.', 'Stop where the plan said.'], 'Good trade.', 'The plan worked. The market didn’t.'),
     ('+2R', 'tp', ['Broke your own rule:', 'no trades in the first 5 minutes.'], 'Bad trade.', 'A rule you skip when it pays is not a rule.')]


def quiz(i, reveal):
    r, kind, facts, vt, why = Q[i]
    body = (stop_(f'Good trade or bad trade? · {i + 1}/3') +
            f'<div class="abs big" style="left:76px;top:400px;font-size:300px;color:{COL[kind]}">{r}</div>'
            f'<div class="abs" style="left:88px;top:710px;display:flex;align-items:center;gap:18px"><span class="chip {kind}">{kind.upper()}</span>'
            f'<span class="lbl" style="font-size:30px">{LABEL[kind]}</span></div>'
            '<div class="abs facts" style="left:88px;top:820px;width:904px">' + ''.join(f'<span>{f}</span>' for f in facts) + '</div>')
    if reveal:
        body += (f'<div class="abs" style="left:96px;top:1080px">{stamp(vt)}</div>'
                 f'<p class="abs lead" style="left:88px;top:1330px;width:880px;color:var(--ink)">{why}</p>')
    return body + sfoot(note('Hypothetical trade.'), '')


story('st3', 'quiz', 'Good trade or bad trade?', 'Debate', 'Tue 8, Thu 10, Tue 15 Dec', [quiz(i, rv) for i in range(3) for rv in (False, True)])

story('st4', 'your-turn', 'Your green day, bad trade (template)', 'Debate', 'Sat 12 Dec', [
    stop_('#GreenDayBadTrade') +
    '<h2 class="abs d h2" style="left:88px;top:400px;width:904px">My green day, bad trade:</h2>'
    '<div class="abs blank" style="left:88px;right:88px;top:620px;height:380px"></div>'
    '<h2 class="abs d" style="left:88px;top:1060px;width:904px;font-size:64px">What I’d do instead:</h2>'
    '<div class="abs blank" style="left:88px;right:88px;top:1170px;height:300px"></div>' +
    sfoot('<span class="hash" style="font-size:32px">#GreenDayBadTrade</span>', ''),

    stop_('Your turn') +
    '<h1 class="abs d" style="left:88px;top:420px;width:904px;font-size:132px;line-height:.98">Your turn.</h1>'
    '<div class="abs" style="left:88px;right:88px;top:700px;display:flex;flex-direction:column;gap:40px">'
    + ''.join(f'<div style="display:grid;grid-template-columns:80px 1fr;gap:16px;align-items:baseline"><span class="d c2" style="font-size:64px">{i}</span>'
              f'<span class="d" style="font-size:52px;line-height:1.15">{t}</span></div>'
              for i, t in [(1, 'Screenshot the last story.'), (2, 'Fill it in.'), (3, 'Share it with #GreenDayBadTrade.'), (4, 'Tag us, so we see it.')]) +
    '</div><p class="abs lead" style="left:88px;top:1460px;width:880px">We’ll share the honest ones.</p>',
])

story('st5', 'convert', 'Conversion', 'Proof', 'Thu 17, Sun 20 Dec', [
    stop_('#GreenDayBadTrade') +
    '<h1 class="abs d" style="left:88px;top:420px;width:904px;font-size:120px;line-height:1">Your journal should judge the decision.</h1>'
    '<p class="abs d c2" style="left:88px;top:1020px;font-size:84px">Not the money.</p>',

    stop_('Inside the journal') +
    '<h2 class="abs d" style="left:88px;top:400px;width:904px;font-size:76px;line-height:1.04">Setup, chart, outcome.<br>No P&amp;L.</h2>'
    '<div class="abs" style="left:88px;top:590px">' + note('Sample data in the journal.') + '</div>' +
    phone('phone-day', 300, 650, 480),

    stop_('#GreenDayBadTrade') +
    '<h1 class="abs d" style="left:88px;top:420px;width:904px;font-size:132px;line-height:.98">Try it for 3 days.</h1>'
    '<p class="abs lead" style="left:88px;top:720px;width:880px;color:var(--ink)">Journal from €7.99 a month. Cancel monthly.</p>',
])
