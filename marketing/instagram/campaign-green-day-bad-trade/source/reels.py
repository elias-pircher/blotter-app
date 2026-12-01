"""Film the reels: each page in reels/ defines SCENES and render(t); this script draws every frame at 30 fps
and encodes one MP4 per scene, then joins them without re-encoding.

    python3 reels.py                     # all three reels into ../reels/
    python3 reels.py r2                  # one reel
    python3 reels.py --stills r1 4.5 10  # full-size stills at these seconds, to check before a full render

Needs Playwright and ffmpeg on PATH. 1080 x 1920, H.264, no sound (add a sound in the app).
"""
import asyncio, os, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / 'reels'
FPS = 30
NAMES = {'r1': 'r1-green-day-bad-trade', 'r2': 'r2-good-trade-or-bad-trade', 'r3': 'r3-inside-the-journal'}


async def open_page(pw, reel):
    kw = {'args': ['--no-sandbox']}
    if os.environ.get('CHROME'):
        kw['executable_path'] = os.environ['CHROME']
    b = await pw.chromium.launch(**kw)
    pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
    await pg.goto((HERE / 'reels' / f'{reel}.html').as_uri())
    await pg.evaluate('window.readyForFrames')
    return b, pg


async def frame(pg, t):
    await pg.evaluate(f'render({t:.4f})')
    return await pg.screenshot(type='jpeg', quality=92, clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1920})


async def film(reel):
    from playwright.async_api import async_playwright
    OUT.mkdir(exist_ok=True)
    async with async_playwright() as pw:
        b, pg = await open_page(pw, reel)
        scenes = await pg.evaluate('window.SCENES')
        tmp = Path(tempfile.mkdtemp(prefix=f'{reel}-'))
        parts = []
        for k, (a, z) in enumerate(scenes):
            part, partial = tmp / f'scene-{k:02d}.mp4', tmp / f'scene-{k:02d}.part.mp4'
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-c:v', 'mjpeg', '-i', '-',
                                   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS), str(partial)],
                                  stdin=subprocess.PIPE)
            for f in range(round((z - a) * FPS)):
                ff.stdin.write(await frame(pg, a + f / FPS))
            ff.stdin.close()
            if ff.wait() != 0:
                raise SystemExit(f'ffmpeg failed on {reel} scene {k}')
            partial.rename(part)
            parts.append(part)
            print(reel, 'scene', k, 'done')
        await b.close()
    lst = tmp / 'list.txt'
    lst.write_text(''.join(f"file '{p}'\n" for p in parts))
    final, partial = OUT / f'{NAMES[reel]}.mp4', OUT / f'{NAMES[reel]}.part.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', '-movflags', '+faststart', str(partial)], check=True)
    partial.rename(final)
    print('wrote', final)


async def stills(reel, times):
    from playwright.async_api import async_playwright
    d = HERE.parent / 'reels' / 'stills'
    d.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as pw:
        b, pg = await open_page(pw, reel)
        for t in times:
            await pg.evaluate(f'render({t})')
            await pg.screenshot(path=str(d / f'{reel}-{t:05.1f}s.png'), clip={'x': 0, 'y': 0, 'width': 1080, 'height': 1920})
        await b.close()


if __name__ == '__main__':
    args = sys.argv[1:]
    if args[:1] == ['--stills']:
        asyncio.run(stills(args[1], [float(x) for x in args[2:]]))
    else:
        for r in (args or list(NAMES)):
            asyncio.run(film(r))
