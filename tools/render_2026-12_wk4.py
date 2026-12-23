"""Render week of 2026-12-25..31 posts from the real fleet photo (only photo available).
Four layouts for variety:
  A 'tall'  - 451px-wide crop upscaled to 1080x900 at top, blurred copy fills the rest, headline at bottom.
  B 'wide'  - 478px-wide crop upscaled to 1080x850 (fills down to the brand bar) placed mid-canvas,
              headline above it, blurred backdrop, brand bar below.
  C 'red'   - same 478px crop at the top (1080x850), solid red headline panel below it.
  D 'split' - two stacked crops (left half / right half of the photo) filling the canvas, headline band between.
Usage: python3 tools/render_2026-12_wk4.py <tmpdir>"""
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
.bg{position:absolute;inset:0;background-size:cover;background-position:center;filter:brightness(.42)}
.photo{position:absolute;left:0;top:0;width:1080px;height:900px;background-size:cover;-webkit-mask-image:linear-gradient(180deg,#000 70%,transparent 100%);mask-image:linear-gradient(180deg,#000 70%,transparent 100%)}
.fade{position:absolute;left:0;right:0;top:420px;height:800px;background:linear-gradient(180deg,rgba(17,17,17,0) 0%,rgba(17,17,17,.55) 45%,rgba(17,17,17,.92) 75%,rgba(17,17,17,.96) 100%)}
.txt{position:absolute;left:70px;right:70px;bottom:190px}
.kick{display:inline-block;background:#C8102E;font-weight:800;font-size:26px;letter-spacing:4px;padding:10px 20px;margin-bottom:24px}
.h{font-weight:900;font-size:82px;line-height:1.02;text-shadow:0 2px 12px rgba(0,0,0,.5)}
.h span{color:#ff3b55}
/* layout B */
.wtop{position:absolute;left:70px;right:70px;top:70px}
.wtop .h{font-size:74px}
.wphoto{position:absolute;left:0;top:360px;width:1080px;height:850px;background-size:cover;border-top:8px solid #C8102E;box-shadow:0 20px 60px rgba(0,0,0,.6)}
/* layout C */
.cphoto{position:absolute;left:0;top:0;width:1080px;height:850px;background-size:cover}
.cpan{position:absolute;left:0;right:0;top:850px;height:360px;background:#C8102E;padding:0 70px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start}
.cpan .kick{background:#111;margin:0 0 22px}
.cpan .h{font-size:76px;text-shadow:none}.cpan .h span{color:#fff}
.bar{position:absolute;left:0;right:0;bottom:0;height:140px;background:#111;border-top:8px solid #C8102E;display:flex;align-items:center;justify-content:space-between;padding:0 60px}
.wm{display:flex;align-items:center;gap:16px;line-height:1}
.wm .c{font-weight:900;font-size:30px;letter-spacing:2px;color:#C8102E}
.wm .m{background:#C8102E;color:#fff;font-weight:800;font-size:15px;letter-spacing:3px;padding:4px 10px;margin:4px 0}
.wm .v{font-weight:900;font-size:22px;letter-spacing:5px;color:#fff}
.ph{font-weight:800;font-size:40px;letter-spacing:1px}
.ph small{display:block;font-size:20px;font-weight:600;color:#bbb;letter-spacing:2px;text-align:right;margin-bottom:4px}
"""

POSTS = [
    ('2026-12-25_trust_licensed_insured', 'A', 480, 'MERRY CHRISTMAS', 'Licensed and insured<br><span>throughout BC.</span>'),
    ('2026-12-26_tip_towels_padding', 'C', 380, 'MOVING TIP', 'Towels and linens<br>make free padding.'),
    ('2026-12-27_junk_removal', 'B', 600, 'JUNK REMOVAL', 'Post-holiday clutter?<br><span>We haul it away.</span>'),
    ('2026-12-28_city_port_moody', 'D', 0, 'PORT MOODY', 'Moving in Port Moody?<br><span>We\'re Tri-Cities local.</span>'),
    ('2026-12-29_myth_winter_moves', 'A', 200, 'MYTH VS FACT', 'Winter is a bad<br>time to move? <span>Myth.</span>'),
    ('2026-12-30_senior_moves', 'C', 120, 'SENIOR MOVES', 'Downsizing in 2027?<br>We\'ll help, gently.'),
    ('2026-12-31_tip_keep_documents', 'B', 330, 'MOVING TIP', 'Keep key documents<br><span>with you.</span>'),
]

def enhance(im):
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    return ImageEnhance.Contrast(im).enhance(1.05)

def prep(name, layout, x):
    if layout == 'D':
        top = enhance(SRC.crop((0, 0, 660, SRC.height)).resize((1080, 615), Image.LANCZOS))
        bot = enhance(SRC.crop((616, 0, 1276, SRC.height)).resize((1080, 615), Image.LANCZOS))
        p = TMP / f'{name}_photo.jpg'; top.save(p, quality=93)
        b = TMP / f'{name}_bg.jpg'; bot.save(b, quality=93)
        return p.name, b.name
    if layout == 'A':
        w, size = 451, (1080, 900)
    else:
        w, size = 478, (1080, 850)
    crop = SRC.crop((x, 0, min(x + w, SRC.width), SRC.height))
    big = enhance(crop.resize(size, Image.LANCZOS))
    p = TMP / f'{name}_photo.jpg'; big.save(p, quality=93)
    bg = crop.resize((1080, 1350), Image.LANCZOS).filter(ImageFilter.GaussianBlur(28))
    b = TMP / f'{name}_bg.jpg'; bg.save(b, quality=85)
    return p.name, b.name

BAR = f'''<div class="bar"><div class="wm">{LEAF.format(s=64)}<div><div class="c">CANADA'S</div><div class="m">MOST WANTED</div><div class="v">MOVERS</div></div></div>
<div class="ph"><small>FREE QUOTE</small>(778) 791-7391</div></div>'''

def html(layout, photo, bg, kick, head):
    if layout == 'A':
        body = f'''<div class="bg" style="background-image:url({bg})"></div>
<div class="photo" style="background-image:url({photo})"></div>
<div class="fade"></div>
<div class="txt"><div class="kick">{kick}</div><div class="h">{head}</div></div>'''
    elif layout == 'D':
        body = f'''<div style="position:absolute;left:0;top:0;width:1080px;height:470px;background:url({photo}) center/cover"></div>
<div style="position:absolute;left:0;top:740px;width:1080px;height:470px;background:url({bg}) center/cover"></div>
<div style="position:absolute;left:0;right:0;top:470px;height:270px;background:#111;border-top:8px solid #C8102E;border-bottom:8px solid #C8102E;padding:0 70px;display:flex;flex-direction:column;justify-content:center">
<div class="kick" style="align-self:flex-start;margin-bottom:16px">{kick}</div><div class="h" style="font-size:66px">{head}</div></div>'''
    elif layout == 'C':
        body = f'''<div class="cphoto" style="background-image:url({photo})"></div>
<div class="cpan"><div class="kick">{kick}</div><div class="h">{head}</div></div>'''
    else:
        body = f'''<div class="bg" style="background-image:url({bg})"></div>
<div class="wtop"><div class="kick">{kick}</div><div class="h">{head}</div></div>
<div class="wphoto" style="background-image:url({photo})"></div>'''
    return f'<html><head><style>{CSS}</style></head><body>{body}{BAR}</body></html>'

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for name, layout, x, kick, head in POSTS:
            ph, bg = prep(name, layout, x)
            f = TMP / f'{name}.html'; f.write_text(html(layout, ph, bg, kick, head))
            await pg.goto(f.as_uri()); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(OUT / f'{name}.png'))
            print('rendered', name)
        await b.close()

asyncio.run(main())
