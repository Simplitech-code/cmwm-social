import asyncio, pathlib
from playwright.async_api import async_playwright
import sys
D=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path('.')
D.mkdir(parents=True,exist_ok=True)
import shutil; shutil.copy(pathlib.Path(__file__).resolve().parent.parent/'assets/trucks.jpg', D/'trucks.jpg')
CSS="""
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;font-family:Montserrat,sans-serif;background:#fff;color:#111;overflow:hidden;position:relative}
.red{color:#C8102E}.bg-red{background:#C8102E}
.brand{display:flex;flex-direction:column;align-items:center;line-height:1}
.brand .c{font-weight:900;font-size:44px;letter-spacing:2px;color:#C8102E}
.brand .m{background:#C8102E;color:#fff;font-weight:800;font-size:20px;letter-spacing:4px;padding:6px 18px;margin:6px 0}
.brand .v{font-weight:900;font-size:30px;letter-spacing:6px}
.leaf{font-size:34px;color:#C8102E;margin-bottom:4px}
.cta{display:inline-block;background:#C8102E;color:#fff;font-weight:800;font-size:38px;padding:26px 54px;border-radius:14px;letter-spacing:1px}
.foot{position:absolute;bottom:0;left:0;right:0;height:150px;background:#111;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 70px}
.foot .t{font-size:30px;font-weight:700}
.foot .brand svg{width:34px;height:34px}.foot .brand .c{font-size:28px}.foot .brand .m{font-size:14px;padding:4px 12px}.foot .brand .v{font-size:22px;color:#fff}
"""
LEAF='<svg width="60" height="60" viewBox="0 0 100 100"><path fill="#C8102E" d="M50 4l-8 16-9-4 3 22-11-12-4 8-12-3 5 15-6 3 26 21-3 10 18-3v21h2V75l18 3-3-10 26-21-6-3 5-15-12 3-4-8-11 12 3-22-9 4z"/></svg>'
def brand(cls=''):
    return f'<div class="brand {cls}">{LEAF}<div class="c">CANADA\'S</div><div class="m">MOST WANTED</div><div class="v">MOVERS</div></div>'
def foot(text): return f'<div class="foot"><div class="t">{text}</div>{brand()}</div>'

posts={}
posts['post1_fleet']=f'''
<div style="height:760px;background:url(trucks.jpg) 45% center/cover;position:relative">
 <div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(0,0,0,.55))"></div>
 <div class="bg-red" style="position:absolute;left:70px;bottom:-34px;color:#fff;font-weight:800;font-size:28px;letter-spacing:3px;padding:16px 30px">OUR FLEET. YOUR MOVE.</div>
</div>
<div style="padding:90px 70px 0">
 <div style="font-weight:900;font-size:86px;line-height:1.02">The right truck<br>for <span class="red">every move.</span></div>
 <div style="font-size:32px;margin:30px 0 0;color:#444;font-weight:500">Apartments, family homes and offices.<br>Big move or small, we've got you covered.</div>
</div>
{foot('Message us for a free quote')}'''

posts['post2_winter_tips']=f'''
<div style="background:#111;color:#fff;height:1200px;padding:80px 70px">
 <div class="red" style="font-weight:800;font-size:30px;letter-spacing:5px">MOVING THIS WINTER?</div>
 <div style="font-weight:900;font-size:84px;line-height:1.02;margin:18px 0 50px">5 tips for a<br>stress-free move ❄</div>
 {''.join(f'<div style="display:flex;gap:30px;align-items:flex-start;margin-bottom:34px"><div class="bg-red" style="min-width:74px;height:74px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:38px">{i+1}</div><div><div style="font-weight:800;font-size:36px">{h}</div><div style="font-size:26px;color:#bbb;margin-top:6px;font-weight:500">{s}</div></div></div>' for i,(h,s) in enumerate([
 ("Book early","Winter dates fill up fast around the holidays."),
 ("Clear the path","Shovel and salt walkways and driveways the day before."),
 ("Protect your floors","Lay down mats and cardboard for wet, snowy boots."),
 ("Pack a warm-up box","Kettle, mugs, blankets and chargers. Open it first!"),
 ("Set up utilities ahead","Heat and power on at the new place before you arrive.")])) }
</div>
<div style="position:absolute;bottom:0;left:0;right:0;height:150px;background:#C8102E;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:36px">Save this post for moving day 📌</div>'''

posts['post3_why_us']=f'''
<div style="padding:80px 70px 0;text-align:center">{brand()}</div>
<div style="padding:50px 70px 0;text-align:center">
 <div style="font-weight:900;font-size:80px;line-height:1.05">Why families pick<br><span class="red">Most Wanted</span></div>
</div>
<div style="margin:60px 90px 0">
 {''.join(f'<div style="display:flex;align-items:center;gap:28px;border-bottom:3px solid #eee;padding:28px 0"><div class="bg-red" style="min-width:60px;height:60px;border-radius:12px;color:#fff;font-size:40px;font-weight:900;display:flex;align-items:center;justify-content:center">✓</div><div style="font-size:40px;font-weight:700">{t}</div></div>' for t in ["Friendly, careful crews","On-time, every time","Trucks for every size of move","Clear, upfront quotes"])}
</div>
{foot('Get your free quote today')}'''

posts['post4_book_december']=f'''
<div style="height:1350px;background:#C8102E;color:#fff;padding:90px 70px;position:relative">
 <div style="font-weight:800;font-size:30px;letter-spacing:5px;opacity:.85">HEADS UP 📅</div>
 <div style="font-weight:900;font-size:120px;line-height:.98;margin-top:24px">December<br>is filling<br>up fast.</div>
 <div style="font-size:38px;font-weight:600;margin-top:44px;line-height:1.35;max-width:880px">Planning to move before the holidays or into the new year? Lock in your date now.</div>
 <div style="margin-top:60px"><span style="display:inline-block;background:#fff;color:#C8102E;font-weight:900;font-size:40px;padding:28px 56px;border-radius:14px">BOOK YOUR MOVE →</span></div>
 <div style="position:absolute;right:70px;bottom:70px;background:#fff;border-radius:50%;width:360px;height:360px;display:flex;align-items:center;justify-content:center;color:#111">{brand()}</div>
</div>'''

async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg=await b.new_page(viewport={'width':1080,'height':1350})
        for n,h in posts.items():
            f=D/f'{n}.html'; f.write_text(f'<html><head><style>{CSS}</style></head><body>{h}</body></html>')
            await pg.goto(f.as_uri()); await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(D/f'{n}.png'))
        await b.close()
asyncio.run(main())
