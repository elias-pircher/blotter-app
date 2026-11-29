"""Capture the real Blotter journal with sample data, for the Instagram screenshots.

    python3 capture.py OUT_DIR          # raw captures into OUT_DIR, then: python3 crop.py OUT_DIR ../assets/screens

What it does:
  1. builds a small local page from the journal's own markup, CSS, fonts and script (public/journal/journal.en.js),
     with stub.js standing in for Supabase, so nothing touches a real account;
  2. fills it with sample data (sample_data.py, sample_charts.py) and imports synthetic one-minute candles
     (sample_prices.py) through the app's own import dialog;
  3. drives the app with Playwright and saves the screens the posts use.

All numbers in these screens are sample data. The posts label them as such.
"""
import asyncio, functools, http.server, os, random, re, shutil, subprocess, sys, tempfile, threading, json
from pathlib import Path
from playwright.async_api import async_playwright

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
OUT = Path(sys.argv[1]).resolve()
DESK = {'viewport': {'width': 1440, 'height': 900}, 'device_scale_factor': 2}
PHONE = {'viewport': {'width': 390, 'height': 844}, 'device_scale_factor': 3}
COMMON = {'locale': 'en-GB', 'timezone_id': 'Europe/Vienna', 'reduced_motion': 'reduce'}
DLG = '.bt-dlg-wrap.on .bt-dlg'
NOW = '2026-11-29T22:00:00+01:00'     # the sample month is November 2026; the journal opens on the current month


async def page(ctx):
    pg = await ctx.new_page()
    await pg.clock.set_fixed_time(NOW)
    return pg


def build_site(tmp):
    """The local stand-in page: journal markup + CSS + script, sample data and the backend stub."""
    os.symlink(REPO / 'public' / 'fonts', tmp / 'fonts')
    os.symlink(REPO / 'public' / 'journal', tmp / 'journal')
    shutil.copy(REPO / 'app' / '(journal)' / 'journal.css', tmp / 'journal.css')
    shutil.copy(HERE / 'stub.js', tmp / 'stub.js')
    (tmp / 'img').mkdir()
    (tmp / 'data').mkdir()
    py = sys.executable
    subprocess.run([py, HERE / 'sample_charts.py', tmp / 'img'], check=True)
    subprocess.run([py, HERE / 'sample_data.py', tmp], check=True)
    subprocess.run([py, HERE / 'sample_prices.py', tmp / 'data'], check=True)
    src = (REPO / 'app' / '(journal)' / 'app' / 'markup.en.js').read_text(encoding='utf-8')
    markup = json.loads(re.search(r'export const MARKUP_EN = (".*");', src, re.S).group(1))
    (tmp / 'index.html').write_text(
        '<!doctype html><html lang="en" data-skin="deepsea"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
        '<link rel="stylesheet" href="/fonts/fonts.css"><link rel="stylesheet" href="/journal.css">'
        '<script>try{localStorage.setItem("blotter.skin","deepsea")}catch(e){}</script></head><body>'
        f'<div id="journal-root">{markup}</div>'
        '<script src="/data.js"></script><script src="/stub.js"></script><script src="/journal/journal.en.js"></script></body></html>',
        encoding='utf-8')


def serve(tmp):
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(tmp))
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return f'http://127.0.0.1:{srv.server_address[1]}/index.html'


# ---------------------------------------------------------------- helpers in the app
async def text(pg, sel='#view'):
    return await pg.evaluate(f"(document.querySelector('{sel}')||{{innerText:''}}).innerText")


async def ntrades(pg):
    m = re.search(r'Trades\n(\d+)', await text(pg))
    return int(m.group(1)) if m else -1


async def import_prices(pg, market_label, file):
    await pg.locator(f'xpath=//*[contains(text(),"{market_label}")]/ancestor::*[.//button[normalize-space()="Import"]][1]'
                     '//button[normalize-space()="Import"]').first.click()
    await pg.wait_for_timeout(600)
    await pg.set_input_files('#bt-file', str(file))
    await pg.wait_for_timeout(1000)
    await pg.locator(DLG + ' button', has_text='Import').last.click()
    for _ in range(60):
        await pg.wait_for_timeout(500)
        if not await text(pg, DLG):
            break


async def new_session(pg, market, start, name, account=None):
    await pg.locator('#view button', has_text='New session').first.click()
    await pg.wait_for_timeout(900)
    if account:
        sel = await pg.evaluate(f"""(() => {{ const s = Array.from(document.querySelectorAll('{DLG} select'))
            .find(s => Array.from(s.options).some(o => o.text.includes('{account}'))); if (!s) return null;
            return [s.id, Array.from(s.options).find(o => o.text.includes('{account}')).value]; }})()""")
        if sel:
            await pg.select_option('#' + sel[0], sel[1])
    await pg.select_option('#bt-n-mk', market)
    await pg.fill('#bt-n-start', start)
    await pg.fill('#bt-n-name', name)
    await pg.click('#bt-n-go')
    await pg.wait_for_timeout(2500)


async def step_until_closed(pg, n0, max_steps=500):
    for i in range(max_steps):
        await pg.keyboard.press('ArrowRight')
        await pg.wait_for_timeout(25)
        if i % 5 == 4 and await ntrades(pg) > n0:
            return


async def price_inputs(pg):
    return await pg.evaluate("""Array.from(document.querySelectorAll('#view input')).map((e, i) => [i, e])
        .filter(([i, e]) => e.offsetParent !== null && !e.getAttribute('aria-label') && /^\\d+\\.\\d+$/.test(e.value)).map(([i]) => i)""")


async def set_stop(pg, distance, side):
    idx = await price_inputs(pg)
    entry = float(await pg.locator('#view input').nth(idx[0]).input_value())
    stop = entry - distance if side == 'long' else entry + distance
    sl = pg.locator('#view input').nth(idx[1])
    await sl.fill(f'{stop:.5f}' if distance < 1 else f'{stop:.2f}')
    await sl.press('Tab')
    await pg.wait_for_timeout(300)


# ---------------------------------------------------------------- the captures
async def journal(b, url):
    for name, dev in [('desk', DESK), ('phone', PHONE)]:
        ctx = await b.new_context(**dev, **COMMON)
        pg = await page(ctx)
        await pg.goto(url)
        await pg.wait_for_timeout(3000)
        await pg.screenshot(path=OUT / f'{name}-cal.png')
        await pg.locator('[data-day="2026-11-12"]').first.click()
        await pg.wait_for_timeout(1200)
        await pg.screenshot(path=OUT / f'{name}-day12.png')
        await pg.keyboard.press('Escape')
        await pg.wait_for_timeout(600)
        await pg.locator('button', has_text='Log trade').first.click()
        await pg.wait_for_timeout(1000)
        await pg.screenshot(path=OUT / f'{name}-logtrade.png')
        await pg.keyboard.press('Escape')
        await pg.wait_for_timeout(600)
        await pg.locator('[data-action="open-settings"]').first.click()
        await pg.wait_for_timeout(1000)
        await pg.screenshot(path=OUT / f'{name}-settings.png')
        await pg.keyboard.press('Escape')
        for h in ['learnings', 'outlooks']:
            await pg.evaluate(f"location.hash = '#{h}'")
            await pg.wait_for_timeout(2500)
            await pg.screenshot(path=OUT / f'{name}-{h}.png')
        await ctx.close()
    ctx = await b.new_context(viewport={'width': 1440, 'height': 1600}, device_scale_factor=2, **COMMON)
    pg = await page(ctx)
    await pg.goto(url)
    await pg.wait_for_timeout(3500)
    await pg.screenshot(path=OUT / 'desk-cal-tall.png')
    await ctx.close()


async def backtest(b, url, data):
    ctx = await b.new_context(**DESK, **COMMON)
    pg = await page(ctx)
    await pg.goto(url + '#backtest')
    await pg.wait_for_timeout(3000)
    await import_prices(pg, 'Nasdaq 100', data / 'DAT_ASCII_NSXUSD_M1_202610.csv')
    await new_session(pg, 'NAS100', '2026-10-06T14:30', 'Trend pullback study')
    await pg.screenshot(path=OUT / 'bt-chart-start.png')
    r = random.Random(1)                       # direction of each sample trade; the results are whatever the data gives
    for k in range(10):
        side = r.choice(['long', 'short'])
        await pg.click('.btn.bt-long' if side == 'long' else '.btn.bt-short')
        await pg.wait_for_timeout(400)
        await pg.locator('button.chip', has_text='2R').first.click()
        await pg.wait_for_timeout(400)
        if k == 0:
            await pg.screenshot(path=OUT / 'bt-ticket.png')
        n0 = await ntrades(pg)
        await pg.locator('button', has_text='Place ' + side).first.click()
        await pg.wait_for_timeout(300)
        if k == 0:
            for _ in range(12):
                await pg.keyboard.press('ArrowRight')
                await pg.wait_for_timeout(40)
        await step_until_closed(pg, n0)
        for _ in range(6):
            await pg.keyboard.press('ArrowRight')
            await pg.wait_for_timeout(20)
    await pg.wait_for_timeout(600)
    await pg.screenshot(path=OUT / 'bt-stats.png')
    await pg.get_by_label('Back to sessions').click()
    await pg.wait_for_timeout(1500)
    await pg.screenshot(path=OUT / 'bt-sessions.png')

    # demo prop accounts: a CFD account on EUR/USD, then a futures account on the Nasdaq 100
    await import_prices(pg, 'EUR/USD', data / 'DAT_ASCII_EURUSD_M1_202610.csv')
    await pg.evaluate("location.hash = '#prop'")
    await pg.wait_for_timeout(1500)
    await pg.locator('text=CFD account').first.click()
    await pg.wait_for_timeout(700)
    await pg.click('#pa-save')
    await pg.wait_for_timeout(1500)
    await new_session(pg, 'EURUSD', '2026-10-08T07:00', 'London open', account='CFD')
    r = random.Random(7)
    for k in range(6):
        side = r.choice(['long', 'short'])
        await pg.keyboard.press('l' if side == 'long' else 's')
        await pg.wait_for_timeout(700)
        await set_stop(pg, 0.0012, side)                         # 12 pips
        await pg.locator('#view button.chip', has_text='2R').first.click()
        await pg.locator('#view button', has_text='Calculate lots').click()
        await pg.wait_for_timeout(500)
        if k == 0:
            await pg.screenshot(path=OUT / 'prop-ticket.png')
        n0 = await ntrades(pg)
        await pg.locator('#view button', has_text=' by Market').click()
        await pg.wait_for_timeout(400)
        await step_until_closed(pg, n0)
        for _ in range(10):
            await pg.keyboard.press('ArrowRight')
            await pg.wait_for_timeout(20)
    await pg.wait_for_timeout(500)
    await pg.screenshot(path=OUT / 'prop-rules.png')
    await pg.get_by_label('Back to sessions').click()
    await pg.wait_for_timeout(1000)
    await pg.evaluate("location.hash = '#prop'")
    await pg.wait_for_timeout(1500)
    await pg.locator('button', has_text='New account').first.click()
    await pg.wait_for_timeout(600)
    await pg.locator(DLG + ' button', has_text='Futures').first.click()
    await pg.wait_for_timeout(700)
    await pg.click('#pa-save')
    await pg.wait_for_timeout(2300)
    await pg.screenshot(path=OUT / 'prop-accounts.png')
    await new_session(pg, 'NAS100', '2026-10-15T14:30', 'NY open', account='Futures')
    await pg.keyboard.press('l')
    await pg.wait_for_timeout(900)
    await pg.locator('#view button', has_text='MNQ').first.click()
    await set_stop(pg, 25, 'long')                               # 25 points = 100 ticks
    await pg.locator('#view button.chip', has_text='2R').first.click()
    await pg.locator('#view button', has_text='Calculate contracts').click()
    await pg.wait_for_timeout(600)
    await pg.screenshot(path=OUT / 'prop-fut-ticket.png')
    await ctx.close()


async def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = Path(tempfile.mkdtemp(prefix='blotter-capture-'))
    build_site(tmp)
    url = serve(tmp)
    async with async_playwright() as pw:
        kw = {'args': ['--no-sandbox', '--lang=en-GB']}
        if os.environ.get('CHROME'):
            kw['executable_path'] = os.environ['CHROME']
        b = await pw.chromium.launch(**kw)
        await journal(b, url)
        await backtest(b, url, tmp / 'data')
        await b.close()
    print('captured into', OUT)


asyncio.run(main())
