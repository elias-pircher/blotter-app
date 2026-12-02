"""Build the explainer posts: python3 build.py [e1 e3 ...]. Needs Playwright and Pillow, like ../../source/build.py."""
import asyncio, os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from explainers import POSTS  # noqa: E402

PAGE = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Blotter · {title} · {i}</title>
<link rel="stylesheet" href="../../../source/styles.css"></head>
<body><div class="s">
{body}
</div></body></html>
'''


def png(p, i):
    base = f"{p['id']}-{p['slug']}"
    return ROOT / base / f'{base}-{i:02d}.png'


def write(want):
    jobs = []
    for p in POSTS:
        if want and p['id'] not in want:
            continue
        d = ROOT / f"{p['id']}-{p['slug']}" / 'source'
        d.mkdir(parents=True, exist_ok=True)
        for i, body in enumerate(p['slides'], 1):
            f = d / f'slide-{i:02d}.html'
            f.write_text(PAGE.format(title=p['title'], i=i, body=body), encoding='utf-8')
            jobs.append((f, png(p, i)))
    return jobs


async def render(jobs):
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        kw = {'args': ['--no-sandbox']}
        if os.environ.get('CHROME'):
            kw['executable_path'] = os.environ['CHROME']
        b = await pw.chromium.launch(**kw)
        pg = await b.new_page(viewport={'width': 1080, 'height': 1440})
        for src, out in jobs:
            await pg.goto(src.as_uri())
            await pg.evaluate('document.fonts.ready')
            await pg.wait_for_timeout(120)
            await pg.screenshot(path=str(out), clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1440})
            print('rendered', out.relative_to(ROOT))
        await b.close()


def font(size):
    for f in ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/System/Library/Fonts/Helvetica.ttc', 'C:/Windows/Fonts/arial.ttf']:
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def overview(p):
    th, tw, gap, pad = 720, 540, 24, 40
    ims = [Image.open(png(p, i)).convert('RGB').resize((tw, th), Image.LANCZOS) for i in range(1, len(p['slides']) + 1)]
    sheet = Image.new('RGB', (pad * 2 + len(ims) * tw + (len(ims) - 1) * gap, th + pad * 2 + 56), '#0A1A2E')
    ImageDraw.Draw(sheet).text((pad, 22), f"{p['id'].upper()} · {p['title']} · {len(ims)} slides", fill='#B4C7D5', font=font(26))
    for k, im in enumerate(ims):
        sheet.paste(im, (pad + k * (tw + gap), pad + 56))
    (ROOT / 'overviews').mkdir(exist_ok=True)
    sheet.save(ROOT / 'overviews' / f"{p['id']}-{p['slug']}.png", optimize=True)


if __name__ == '__main__':
    want = set(sys.argv[1:])
    asyncio.run(render(write(want)))
    for p in POSTS:
        if png(p, 1).exists():
            overview(p)
    print('done')
