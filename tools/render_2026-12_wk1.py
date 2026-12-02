"""Render week of 2026-12-04..10 posts: real fleet photo crops + short headline + brand bar.
Source photo is a low-res panorama (1276x376), so each crop is pre-upscaled with Lanczos + mild sharpening,
shown sharp in the top ~900px, with a blurred copy of the same crop filling the rest of the canvas."""
import asyncio, pathlib, sys
from PIL import Image, ImageFilter, ImageEnhance
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / '2026-12'
OUT.mkdir(exist_ok=True)
TMP = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else OUT / '_build'
TMP.mkdir(parents=True, exist_ok=True)
SRC = Image.open(ROOT / 'photos/fleet-yard-cover.jpg').convert('RGB')

LEAF = '<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path fill="#C8102E" d="M50 4l-8 16-9-4 3 22-11-12-4 8-12-3 5 15-6 3 26 21-3 10 18-3v21h2V75l18 3-3-10 26-21-6-3 5-15-12 3-4-8-11 12 3-22-9 4z"/></svg>'

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:Montserrat,sans-serif;background:#111;color:#fff;overflow:hidden;position:relative}
.bg{position:absolute;inset:0;background-size:cover;background-position:center;filter:brightness(.45)}
.photo{position:absolute;left:0;top:0;width:1080px;height:900px;background-size:cover;-webkit-mask-image:linear-gradient(180deg,#000 70%,transparent 100%);mask-image:linear-gradient(180deg,#000 70%,transparent 100%)}
.fade{position:absolute;left:0;right:0;top:420px;height:800px;background:linear-gradient(180deg,rgba(17,17,17,0) 0%,rgba(17,17,17,.55) 45%,rgba(17,17,17,.92) 75%,rgba(17,17,17,.96) 100%)}
.txt{position:absolute;left:70px;right:70px;bottom:190px}
.kick{display:inline-block;background:#C8102E;font-weight:800;font-size:26px;letter-spacing:4px;padding:10px 20px;margin-bottom:24px}
.h{font-weight:900;font-size:82px;line-height:1.02;text-shadow:0 2px 12px rgba(0,0,0,.5)}
.h span{color:#ff3b55}
.bar{position:absolute;left:0;right:0;bottom:0;height:140px;background:#111;border-top:8px solid #C8102E;display:flex;align-items:center;justify-content:space-between;padding:0 60px}
.wm{display:flex;align-items:center;gap:16px;line-height:1}
.wm .c{font-weight:900;font-size:30px;letter-spacing:2px;color:#C8102E}
.wm .m{background:#C8102E;color:#fff;font-weight:800;font-size:15px;letter-spacing:3px;padding:4px 10px;margin:4px 0}
.wm .v{font-weight:900;font-size:22px;letter-spacing:5px;color:#fff}
.ph{font-weight:800;font-size:40px;letter-spacing:1px}
.ph small{display:block;font-size:20px;font-weight:600;color:#bbb;letter-spacing:2px;text-align:right;margin-bottom:4px}
"""

POSTS = [
    # name, crop x-start, kicker, headline html
    ('2026-12-04_tip_label_boxes', 395, 'MOVING TIP', 'Label every box:<br><span>room + contents.</span>'),
    ('2026-12-05_long_distance', 500, 'LONG-DISTANCE MOVES', 'Leaving the<br>Lower Mainland?<br><span>We go too.</span>'),
    ('2026-12-06_poll_early_or_evening', 0, 'YOUR PICK?', 'Early bird or<br><span>evening move?</span>'),
    ('2026-12-07_trust_clear_quotes', 230, 'FREE ESTIMATES', 'Clear quotes.<br><span>No surprises.</span>'),
    ('2026-12-08_city_burnaby', 130, 'BURNABY', 'Moving in Burnaby?<br><span>We\'re close by.</span>'),
    ('2026-12-09_office_moves', 595, 'OFFICE MOVES', 'Move the office<br><span>after hours.</span>'),
    ('2026-12-10_tip_photo_cables', 300, 'MOVING TIP', 'Snap a photo<br><span>before you unplug.</span>'),
]

def prep(name, x):
    w = 451  # 1080x900 aspect from a 376px-tall source
    crop = SRC.crop((x, 0, min(x + w, SRC.width), SRC.height))
    big = crop.resize((1080, 900), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    big = ImageEnhance.Contrast(big).enhance(1.05)
    p = TMP / f'{name}_photo.jpg'; big.save(p, quality=93)
    bg = crop.resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.GaussianBlur(28))
    b = TMP / f'{name}_bg.jpg'; bg.save(b, quality=85)
    return p.name, b.name

def html(photo, bg, kick, head):
    return f'''<html><head><style>{CSS}</style></head><body>
<div class="bg" style="background-image:url({bg})"></div>
<div class="photo" style="background-image:url({photo})"></div>
<div class="fade"></div>
<div class="txt"><div class="kick">{kick}</div><div class="h">{head}</div></div>
<div class="bar"><div class="wm">{LEAF.format(s=64)}<div><div class="c">CANADA'S</div><div class="m">MOST WANTED</div><div class="v">MOVERS</div></div></div>
<div class="ph"><small>FREE QUOTE</small>(778) 791-7391</div></div>
</body></html>'''

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for name, x, kick, head in POSTS:
            ph, bg = prep(name, x)
            f = TMP / f'{name}.html'; f.write_text(html(ph, bg, kick, head))
            await pg.goto(f.as_uri()); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(OUT / f'{name}.png'))
            print('rendered', name)
        await b.close()

asyncio.run(main())
