"""Build the Green day, bad trade campaign: feed posts, Story frames, overviews and the campaign grid.

    python3 build.py              # everything
    python3 build.py f03 st3      # only these assets (plus overviews and grid)

Reels are built separately with reels.py. Needs Playwright and Pillow, like ../../source/build.py.
"""
import asyncio, os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from assets import FEED, STORIES  # noqa: E402

PAGE = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Blotter · {title} · {i}</title>
<link rel="stylesheet" href="../../../../source/styles.css"><link rel="stylesheet" href="../../../source/campaign.css">
<style>html,body{{height:{h}px}}</style></head>
<body><div class="s{cls}">
{body}
</div></body></html>
'''
SETS = [('feed', FEED, 1440, ''), ('stories', STORIES, 1920, ' story')]


def png(kind, a, i):
    base = f"{a['id']}-{a['slug']}"
    return ROOT / kind / base / (f'{base}.png' if len(a['frames']) == 1 else f'{base}-{i:02d}.png')


def write(want):
    jobs = []
    for kind, items, h, cls in SETS:
        for a in items:
            if want and a['id'] not in want:
                continue
            d = ROOT / kind / f"{a['id']}-{a['slug']}" / 'source'
            d.mkdir(parents=True, exist_ok=True)
            for i, body in enumerate(a['frames'], 1):
                f = d / f'frame-{i:02d}.html'
                f.write_text(PAGE.format(title=a['title'], i=i, h=h, cls=cls, body=body), encoding='utf-8')
                jobs.append((f, png(kind, a, i), h))
    return jobs


async def render(jobs):
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        kw = {'args': ['--no-sandbox']}
        if os.environ.get('CHROME'):
            kw['executable_path'] = os.environ['CHROME']
        b = await pw.chromium.launch(**kw)
        pages = {}
        for src, out, h in jobs:              # feed first, so Stories can show feed posts
            if h not in pages:
                pages[h] = await b.new_page(viewport={'width': 1080, 'height': h})
            pg = pages[h]
            await pg.goto(src.as_uri())
            await pg.evaluate('document.fonts.ready')
            await pg.wait_for_timeout(120)
            await pg.screenshot(path=str(out), clip={'x': 0, 'y': 0, 'width': 1080, 'height': h})
            print('rendered', out.relative_to(ROOT))
        await b.close()


def font(size):
    for f in ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/System/Library/Fonts/Helvetica.ttc', 'C:/Windows/Fonts/arial.ttf']:
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def overview(kind, a, h):
    th = 720 if h == 1440 else 800
    tw = th * 1080 // h
    ims = [Image.open(png(kind, a, i)).convert('RGB').resize((tw, th), Image.LANCZOS) for i in range(1, len(a['frames']) + 1)]
    gap, pad = 24, 40
    sheet = Image.new('RGB', (pad * 2 + len(ims) * tw + (len(ims) - 1) * gap, th + pad * 2 + 56), '#0A1A2E')
    ImageDraw.Draw(sheet).text((pad, 22), f"{a['id'].upper()} · {a['title']} · {a['date']} · {len(ims)} frames", fill='#B4C7D5', font=font(26))
    for k, im in enumerate(ims):
        sheet.paste(im, (pad + k * (tw + gap), pad + 56))
    out = ROOT / 'overviews'
    out.mkdir(exist_ok=True)
    sheet.save(out / f"{a['id']}-{a['slug']}.png", optimize=True)


def grid():
    posts = sorted(FEED, key=lambda a: a['id'], reverse=True)          # newest first
    tw, th, gap = 360, 480, 4
    rows = (len(posts) + 2) // 3
    img = Image.new('RGB', (3 * tw + 2 * gap, rows * (th + gap)), '#FFFFFF')
    d = ImageDraw.Draw(img)
    for k, a in enumerate(posts):
        im = Image.open(png('feed', a, 1)).convert('RGB').resize((tw, th), Image.LANCZOS)
        x, y = (k % 3) * (tw + gap), (k // 3) * (th + gap)
        img.paste(im, (x, y))
        if len(a['frames']) > 1:
            d.rectangle((x + tw - 34, y + 14, x + tw - 16, y + 32), outline='#FFFFFF', width=2)
            d.rectangle((x + tw - 30, y + 10, x + tw - 12, y + 28), outline='#FFFFFF', width=2)
    img.save(ROOT / 'feed-preview' / 'campaign-grid.png', optimize=True)


if __name__ == '__main__':
    want = set(sys.argv[1:])
    asyncio.run(render(write(want)))
    for kind, items, h, _ in SETS:
        for a in items:
            if len(a['frames']) > 1 and png(kind, a, 1).exists():
                overview(kind, a, h)
    grid()
    print('done')
