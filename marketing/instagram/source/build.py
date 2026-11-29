"""Build the Blotter Instagram batch.

    python3 build.py            # write HTML sources, render every slide, carousel overviews and the feed preview
    python3 build.py 3 6        # only posts 3 and 6 (plus overviews and feed)

Needs Python 3 with Playwright and Pillow, and a Chromium or Chrome (set CHROME=/path if Playwright's own is missing).
Output, relative to marketing/instagram/:
    posts/post-XX/post-XX-<slug>[-YY].png    the slides, 1080 x 1440
    posts/post-XX/source/slide-YY.html       the editable source of each slide
    carousels/post-XX-<slug>.png             every carousel's slides side by side
    feed-preview/feed-15.png, feed-first-9.png
"""
import asyncio, os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent                      # marketing/instagram
sys.path.insert(0, str(HERE))
from slides import POSTS                 # noqa: E402

W, H = 1080, 1440
PAGE = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Blotter · Post {n:02d} · slide {i}</title>
<link rel="stylesheet" href="../../../source/styles.css"></head>
<body><div class="s">
{body}
</div></body></html>
'''


def slide_png(p, i):
    base = f"post-{p['n']:02d}-{p['slug']}"
    return ROOT / 'posts' / f"post-{p['n']:02d}" / (f"{base}.png" if len(p['slides']) == 1 else f"{base}-{i:02d}.png")


def write_sources(posts):
    jobs = []
    for p in posts:
        d = ROOT / 'posts' / f"post-{p['n']:02d}" / 'source'
        d.mkdir(parents=True, exist_ok=True)
        for i, body in enumerate(p['slides'], 1):
            f = d / f'slide-{i:02d}.html'
            f.write_text(PAGE.format(n=p['n'], i=i, body=body), encoding='utf-8')
            jobs.append((f, slide_png(p, i)))
    return jobs


async def render(jobs):
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        kw = {'args': ['--no-sandbox']}
        if os.environ.get('CHROME'):
            kw['executable_path'] = os.environ['CHROME']
        b = await pw.chromium.launch(**kw)
        pg = await b.new_page(viewport={'width': W, 'height': H}, device_scale_factor=1)
        for src, out in jobs:
            await pg.goto(src.as_uri())
            await pg.evaluate('document.fonts.ready')
            await pg.wait_for_timeout(120)
            await pg.screenshot(path=str(out), clip={'x': 0, 'y': 0, 'width': W, 'height': H})
            print('rendered', out.relative_to(ROOT))
        await b.close()


def font(size):
    for f in ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/System/Library/Fonts/Helvetica.ttc', 'C:/Windows/Fonts/arial.ttf']:
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def overviews():
    out = ROOT / 'carousels'
    out.mkdir(exist_ok=True)
    for p in POSTS:
        if len(p['slides']) < 2:
            continue
        th = 720; tw = th * W // H; gap = 24; pad = 40
        ims = [Image.open(slide_png(p, i)).convert('RGB').resize((tw, th), Image.LANCZOS) for i in range(1, len(p['slides']) + 1)]
        sheet = Image.new('RGB', (pad * 2 + len(ims) * tw + (len(ims) - 1) * gap, th + pad * 2 + 56), '#0A1A2E')
        d = ImageDraw.Draw(sheet)
        d.text((pad, 22), f"Post {p['n']:02d} · {p['title']} · {len(ims)} slides", fill='#B4C7D5', font=font(26))
        for k, im in enumerate(ims):
            sheet.paste(im, (pad + k * (tw + gap), pad + 56))
        sheet.save(out / f"post-{p['n']:02d}-{p['slug']}.png", optimize=True)
        print('overview', p['n'])


def feed():
    out = ROOT / 'feed-preview'
    out.mkdir(exist_ok=True)
    order = sorted(POSTS, key=lambda p: -p['n'])         # newest first, as Instagram shows it
    for name, posts in [('feed-15.png', order), ('feed-first-9.png', [p for p in order if p['n'] <= 9])]:
        tw, th, gap, head = 360, 480, 4, 220
        rows = (len(posts) + 2) // 3
        img = Image.new('RGB', (3 * tw + 2 * gap, head + rows * (th + gap)), '#FFFFFF')
        d = ImageDraw.Draw(img)
        # a simple profile header, so the grid reads like the real thing
        logo = Image.open(slide_png(order[-1], 1)).convert('RGB').crop((88, 70, 140, 122)).resize((96, 96))
        d.ellipse((40, 40, 176, 176), fill='#061222')
        img.paste(logo, (60, 60))
        d.text((210, 64), 'blotterjournal', fill='#0B0C0E', font=font(34))
        d.text((210, 112), 'Blotter · Trading journal', fill='#3A3F47', font=font(24))
        d.text((210, 146), 'Measure your discipline. Not your account balance.', fill='#3A3F47', font=font(24))
        for k, p in enumerate(posts):
            im = Image.open(slide_png(p, 1)).convert('RGB').resize((tw, th), Image.LANCZOS)
            x, y = (k % 3) * (tw + gap), head + (k // 3) * (th + gap)
            img.paste(im, (x, y))
            if len(p['slides']) > 1:          # carousel marker, like Instagram's
                d.rectangle((x + tw - 34, y + 14, x + tw - 16, y + 32), outline='#FFFFFF', width=2)
                d.rectangle((x + tw - 30, y + 10, x + tw - 12, y + 28), outline='#FFFFFF', width=2)
        img.save(out / name, optimize=True)
        print('feed', name)


if __name__ == '__main__':
    want = {int(a) for a in sys.argv[1:]}
    posts = [p for p in POSTS if not want or p['n'] in want]
    asyncio.run(render(write_sources(posts)))
    overviews()
    feed()
