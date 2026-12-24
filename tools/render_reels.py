"""Render interactive vertical Reels (1080x1920, ~12 s, no voiceover) from a real photo.

Each reel = a photo band that pans slowly across the picture + 3 text phases that slide in:
  1 hook (question), 2 options / answer, 3 call to comment + phone.
Music is added in Buffer (Instagram audio), so the MP4 carries a silent track.

Usage: python3 tools/render_reels.py <out_dir_YYYY-MM> <tmpdir>
Edit REELS below each week. Photo: any file in photos/ (wide photos pan; tall photos zoom).
"""
import asyncio, pathlib, subprocess, sys
from PIL import Image
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / (sys.argv[1] if len(sys.argv) > 1 else '2026-12')
TMP = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else '/tmp/reels_build')
OUT.mkdir(exist_ok=True); TMP.mkdir(parents=True, exist_ok=True)
DUR = 12.0
PHASES = [(0.0, 4.0), (4.0, 8.0), (8.0, DUR)]

LEAF = '<svg width="80" height="80" viewBox="0 0 100 100"><path fill="#C8102E" d="M50 4l-8 16-9-4 3 22-11-12-4 8-12-3 5 15-6 3 26 21-3 10 18-3v21h2V75l18 3-3-10 26-21-6-3 5-15-12 3-4-8-11 12 3-22-9 4z"/></svg>'
CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:Montserrat,'Noto Color Emoji';background:transparent;color:#fff;overflow:hidden;position:relative}
.top{position:absolute;left:70px;right:70px;top:170px;height:420px;display:flex;flex-direction:column;justify-content:flex-end}
.kick{align-self:flex-start;background:#C8102E;font-weight:800;font-size:34px;letter-spacing:5px;padding:12px 24px;margin-bottom:26px}
.h{font-weight:900;font-size:88px;line-height:1.03}.h span{color:#ff3b55}
.opts{display:flex;flex-direction:column;gap:18px}
.opt{display:flex;align-items:center;gap:26px;font-weight:800;font-size:54px}
.num{min-width:84px;height:84px;border-radius:50%;background:#C8102E;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:46px}
.mf{font-size:50px;font-weight:800;line-height:1.2}.mf b{color:#ff3b55;font-weight:900}
.bar{position:absolute;left:0;right:0;top:1440px;text-align:center}
.wm{display:inline-flex;align-items:center;gap:20px;line-height:1;text-align:left}
.c{font-weight:900;font-size:44px;letter-spacing:2px;color:#C8102E}.m{background:#C8102E;font-weight:800;font-size:22px;letter-spacing:4px;padding:6px 14px;margin:6px 0}.v{font-weight:900;font-size:32px;letter-spacing:6px}
.ph{margin-top:44px;font-weight:900;font-size:76px}.sub{font-size:32px;font-weight:600;color:#bbb;margin-top:14px}
"""
BAR = f'''<div class="bar"><div class="wm">{LEAF}<div><div class="c">CANADA'S</div><div class="m">MOST WANTED</div><div class="v">MOVERS</div></div></div>
<div class="ph">(778) 791-7391</div><div class="sub">Open 7 days · 8am–8pm</div></div>'''

def top(kick, inner):
    return f'<div class="top"><div class="kick">{kick}</div>{inner}</div>'
def opts(items):
    return '<div class="opts">' + ''.join(f'<div class="opt"><div class="num">{i+1}</div>{t}</div>' for i, t in enumerate(items)) + '</div>'

# name, photo, [phase1, phase2, phase3] html
REELS = [
    ('2026-12-27_reel_junk_removal', 'photos/fleet-yard-cover.jpg', [
        top('JUNK REMOVAL', '<div class="h">Post-holiday<br><span>clutter?</span></div>'),
        top('WHAT GOES FIRST?', opts(['Old couch', 'Broken treadmill', 'Garage boxes'])),
        top('YOUR PICK', '<div class="h">Comment<br><span>1, 2 or 3</span> 👇</div>'),
    ]),
    ('2026-12-29_reel_myth_winter', 'photos/fleet-yard-cover.jpg', [
        top('MYTH VS FACT', '<div class="h">Would you move<br><span>in winter?</span></div>'),
        top('MYTH VS FACT', '<div class="mf"><b>MYTH:</b> winter is a bad time to move.<br><br><b>FACT:</b> our busiest season is May to September.</div>'),
        top('YOUR TURN', '<div class="h">Yes or no?<br><span>Comment below</span> 👇</div>'),
    ]),
    ('2026-12-31_reel_new_year', 'photos/fleet-yard-cover.jpg', [
        top('HAPPY NEW YEAR', '<div class="h">Moving<br><span>in 2027?</span> 🎉</div>'),
        top('MOVING TIP', '<div class="mf">Keep passports, leases, keys and meds <b>with you</b>, not on the truck.</div>'),
        top('TELL US', '<div class="h">Which month<br><span>are you moving?</span> 👇</div>'),
    ]),
]

async def overlays():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        async def shot(html, path):
            await pg.set_content(f'<html><head><style>{CSS}</style></head><body>{html}</body></html>')
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(path), omit_background=True)
        await shot(BAR, TMP / 'bar.png')
        for name, _, phases in REELS:
            for i, h in enumerate(phases):
                await shot(h, TMP / f'{name}_p{i}.png')
        await b.close()

def build(name, photo):
    band_h, band_y = 700, 640
    w, h = Image.open(ROOT / photo).size
    pw = round(w * band_h / h)
    move = f"x='-(t/{DUR})*(overlay_w-1080)'" if pw > 1080 else "x='(1080-overlay_w)/2'"
    inputs = ['-f', 'lavfi', '-i', f'color=c=0x111111:s=1080x1920:r=30:d={DUR}',
              '-loop', '1', '-i', str(ROOT / photo), '-i', str(TMP / 'bar.png')]
    for i in range(3):
        inputs += ['-loop', '1', '-i', str(TMP / f'{name}_p{i}.png')]
    inputs += ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo']
    fc = (f"[1]scale=-2:{band_h}:flags=lanczos,unsharp=5:5:0.6[ph];"
          f"[0][ph]overlay={move}:y={band_y}:shortest=1,"
          f"drawbox=x=0:y={band_y-8}:w=1080:h=8:color=0xC8102E:t=fill,"
          f"drawbox=x=0:y={band_y+band_h}:w=1080:h=8:color=0xC8102E:t=fill[s0];[s0][2]overlay[s1]")
    last = 's1'
    for i, (st, en) in enumerate(PHASES):
        slide = f"x='if(lt(t-{st},0.35),-1080+(t-{st})/0.35*1080,0)'"
        fc += f";[{last}][{3+i}]overlay={slide}:enable='between(t,{st},{en})'[q{i}]"
        last = f'q{i}'
    fc += f";[{last}]fade=t=in:st=0:d=0.3,format=yuv420p[v]"
    out = OUT / f'{name}.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', fc,
                    '-map', '[v]', '-map', '6', '-t', str(DUR), '-c:v', 'libx264', '-preset', 'veryfast',
                    '-crf', '20', '-c:a', 'aac', '-shortest', '-movflags', '+faststart', str(out)], check=True)
    for t in (1.5, 5.5, 10):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', str(t), '-i', str(out), '-frames:v', '1',
                        '-vf', 'scale=540:-1', str(TMP / f'{name}_f{t}.png')], check=True)
    print('rendered', out.relative_to(ROOT))

asyncio.run(overlays())
for name, photo, _ in REELS:
    build(name, photo)
