"""Voiced, interactive Reels (1080x1920) mixing free stock video of people with the real fleet photo.

Each reel = segments; each segment = (media, overlay html, voiceover text).
  media 'stock:<file.mp4>' -> full-screen stock clip (cover crop), top gradient + text, slim brand strip
  media 'photo:<path>'     -> real company photo band panning, text on top, big brand bar (use for the CTA,
                              so "we"/"our" claims sit on real company imagery, never on stock people)
Segment length = voice length + 0.6 s (min 2.5 s). Voice: Kokoro (tools/make_voice.py), am_michael.
Music is added in Buffer (Instagram audio); voice stays at full volume.

Usage: python3 tools/render_reels_v2.py <out_dir> <tmpdir> <stock_dir>
Stock clips: Pexels (free licence, no attribution needed). Log source URLs in CONTENT_LOG.md.
"""
import asyncio, pathlib, subprocess, sys
import soundfile as sf
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / sys.argv[1]; TMP = pathlib.Path(sys.argv[2]); STOCK = pathlib.Path(sys.argv[3])
OUT.mkdir(exist_ok=True); TMP.mkdir(parents=True, exist_ok=True)
VOICE = 'am_michael'
PHONE_SPOKEN = 'seven seven eight, seven nine one, seven three nine one'

LEAF = '<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path fill="#C8102E" d="M50 4l-8 16-9-4 3 22-11-12-4 8-12-3 5 15-6 3 26 21-3 10 18-3v21h2V75l18 3-3-10 26-21-6-3 5-15-12 3-4-8-11 12 3-22-9 4z"/></svg>'
CSS = """*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;font-family:Montserrat,'Noto Color Emoji';background:transparent;color:#fff;overflow:hidden;position:relative}
.grad{position:absolute;left:0;right:0;top:0;height:900px;background:linear-gradient(180deg,rgba(0,0,0,.82) 0%,rgba(0,0,0,.6) 45%,rgba(0,0,0,0) 100%)}
.top{position:absolute;left:70px;right:70px;top:190px}
.kick{display:inline-block;background:#C8102E;font-weight:800;font-size:34px;letter-spacing:5px;padding:12px 24px;margin-bottom:26px}
.h{font-weight:900;font-size:88px;line-height:1.03;text-shadow:0 3px 18px rgba(0,0,0,.6)}.h span{color:#ff3b55}
.opts{display:flex;flex-direction:column;gap:18px}
.opt{display:flex;align-items:center;gap:26px;font-weight:800;font-size:56px;text-shadow:0 3px 14px rgba(0,0,0,.7)}
.num{min-width:86px;height:86px;border-radius:50%;background:#C8102E;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:46px;text-shadow:none}
.mf{font-size:54px;font-weight:800;line-height:1.22;text-shadow:0 3px 14px rgba(0,0,0,.7)}.mf b{color:#ff3b55;font-weight:900}
.strip{position:absolute;left:0;right:0;top:1400px;height:150px;background:rgba(17,17,17,.82);border-top:6px solid #C8102E;display:flex;align-items:center;justify-content:space-between;padding:0 60px}
.wm{display:flex;align-items:center;gap:16px;line-height:1}
.c{font-weight:900;font-size:30px;letter-spacing:2px;color:#C8102E}.m{background:#C8102E;font-weight:800;font-size:15px;letter-spacing:3px;padding:4px 10px;margin:4px 0}.v{font-weight:900;font-size:22px;letter-spacing:5px}
.ph{font-weight:900;font-size:46px}
.bar{position:absolute;left:0;right:0;top:1360px;text-align:center}
.bar .wm{display:inline-flex;gap:20px;text-align:left}.bar .c{font-size:44px}.bar .m{font-size:22px;padding:6px 14px;margin:6px 0}.bar .v{font-size:32px;letter-spacing:6px}
.bar .ph{margin-top:40px;font-size:76px}.sub{font-size:32px;font-weight:600;color:#bbb;margin-top:12px}
"""
WM = lambda s: f'<div class="wm">{LEAF.format(s=s)}<div><div class="c">CANADA\'S</div><div class="m">MOST WANTED</div><div class="v">MOVERS</div></div></div>'
STRIP = f'<div class="strip">{WM(58)}<div class="ph">(778) 791-7391</div></div>'
BAR = f'<div class="bar">{WM(80)}<div class="ph">(778) 791-7391</div><div class="sub">Open 7 days · 8am–8pm</div></div>'

def top(kick, inner): return f'<div class="top"><div class="kick">{kick}</div>{inner}</div>'
def opts(items): return '<div class="opts">' + ''.join(f'<div class="opt"><div class="num">{i+1}</div>{t}</div>' for i, t in enumerate(items)) + '</div>'

FLEET = 'photo:photos/fleet-yard-cover.jpg'
REELS = [
    ('2026-12-27_reel_junk_removal', [
        ('stock:7205515.mp4', top('JUNK REMOVAL', '<div class="h">Post-holiday<br><span>clutter?</span></div>'),
         'Post-holiday clutter piling up?'),
        ('stock:7463923.mp4', top('WHAT GOES FIRST?', opts(['Old couch', 'Broken treadmill', 'Garage boxes'])),
         'What goes first? The old couch, the broken treadmill, or the garage boxes?'),
        (FLEET, top('YOUR PICK', '<div class="h">Comment<br><span>1, 2 or 3</span> 👇</div>'),
         f"Comment one, two, or three. We'll haul it away. Call {PHONE_SPOKEN}."),
    ]),
    ('2026-12-29_reel_myth_winter', [
        ('stock:8293021.mp4', top('MYTH VS FACT', '<div class="h">Would you move<br><span>in winter?</span></div>'),
         'Would you move in winter?'),
        ('stock:7347876.mp4', top('MYTH VS FACT', '<div class="mf"><b>MYTH:</b> winter is a bad time to move.<br><br><b>FACT:</b> our busiest season is May to September.</div>'),
         'Myth: winter is a bad time to move. Fact: our busiest season is actually May to September.'),
        (FLEET, top('YOUR TURN', '<div class="h">Yes or no?<br><span>Comment below</span> 👇</div>'),
         f'Yes or no? Tell us in the comments. For a free quote, call {PHONE_SPOKEN}.'),
    ]),
    ('2026-12-31_reel_new_year', [
        ('stock:7464021.mp4', top('HAPPY NEW YEAR', '<div class="h">Moving<br><span>in 2027?</span> 🎉</div>'),
         'Moving in twenty twenty-seven?'),
        ('stock:7463924.mp4', top('MOVING TIP', '<div class="mf">Keep passports, keys and documents <b>with you</b>, not on the truck.</div>'),
         'Quick tip: keep your passports, keys and documents with you, not on the truck.'),
        (FLEET, top('TELL US', '<div class="h">Which month<br><span>are you moving?</span> 👇</div>'),
         "Which month are you moving? Comment below. Happy New Year from Canada's Most Wanted Movers!"),
    ]),
]

async def overlays():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        for name, segs in REELS:
            for i, (media, html, _) in enumerate(segs):
                body = (f'<div class="grad"></div>{html}{STRIP}' if media.startswith('stock:') else f'{html}{BAR}')
                await pg.set_content(f'<html><head><style>{CSS}</style></head><body>{body}</body></html>')
                await pg.wait_for_timeout(250)
                await pg.screenshot(path=str(TMP / f'{name}_s{i}.png'), omit_background=True)
        await b.close()

def run(args): subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *args], check=True)

def segment(name, i, media, text):
    wav = TMP / f'{name}_v{i}.wav'
    subprocess.run(['python3', str(ROOT / 'tools/make_voice.py'), VOICE, str(wav), text], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    d, sr = sf.read(wav); dur = max(2.5, len(d) / sr + 0.6)
    ov = TMP / f'{name}_s{i}.png'; out = TMP / f'{name}_seg{i}.mp4'
    afilt = f'[2:a]adelay=150|150,apad,atrim=0:{dur:.2f},aformat=sample_rates=44100:channel_layouts=stereo[a]'
    if media.startswith('stock:'):
        src = STOCK / media[6:]
        vf = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1[bg];"
              f"[bg][1:v]overlay=0:0:format=auto,fade=t=in:st=0:d=0.25,format=yuv420p[v];{afilt}")
        run(['-stream_loop', '-1', '-ss', '1', '-i', str(src), '-loop', '1', '-i', str(ov), '-i', str(wav),
             '-filter_complex', vf, '-map', '[v]', '-map', '[a]', '-t', f'{dur:.2f}',
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', str(out)])
    else:
        src = ROOT / media[6:]
        vf = (f"color=c=0x111111:s=1080x1920:r=30:d={dur:.2f}[c];[0:v]scale=-2:720:flags=lanczos,unsharp=5:5:0.6[ph];"
              f"[c][ph]overlay=x='-(t/{dur:.2f})*(overlay_w-1080)':y=600,"
              f"drawbox=x=0:y=592:w=1080:h=8:color=0xC8102E:t=fill,drawbox=x=0:y=1320:w=1080:h=8:color=0xC8102E:t=fill[s];"
              f"[s][1:v]overlay=0:0,fade=t=in:st=0:d=0.25,format=yuv420p[v];{afilt}")
        run(['-loop', '1', '-i', str(src), '-loop', '1', '-i', str(ov), '-i', str(wav),
             '-filter_complex', vf, '-map', '[v]', '-map', '[a]', '-t', f'{dur:.2f}',
             '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', str(out)])
    return out, dur

asyncio.run(overlays())
for name, segs in REELS:
    parts = []; t = 0.0; marks = []
    for i, (media, _, text) in enumerate(segs):
        p, d = segment(name, i, media, text); parts.append(p); marks.append(t + d / 2); t += d
    inputs = sum([['-i', str(p)] for p in parts], [])
    n = len(parts); fc = ''.join(f'[{k}:v][{k}:a]' for k in range(n)) + f'concat=n={n}:v=1:a=1[v][a]'
    out = OUT / f'{name}.mp4'
    run([*inputs, '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast',
         '-crf', '20', '-c:a', 'aac', '-movflags', '+faststart', str(out)])
    for k, m in enumerate(marks):
        run(['-ss', f'{m:.2f}', '-i', str(out), '-frames:v', '1', '-vf', 'scale=432:-1', str(TMP / f'{name}_f{k}.png')])
    print('rendered', out.relative_to(ROOT), f'{t:.1f}s')
