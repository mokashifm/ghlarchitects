"""Render 1200x630 Open Graph share images for every public page into src/assets/og/.
Run: python3 tools/og_images.py   (re-renders only pages whose text changed)"""
import os, sys, json, html, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src'); sys.path.insert(0, SRC)
from services import S, LIVE
from seo import SEO
from guides import GUIDES
from build import CAT_BY_SLUG
OUT = os.path.join(SRC, 'assets', 'og'); os.makedirs(OUT, exist_ok=True)
FONTS = os.path.join(ROOT, 'tools', 'fonts')

def key(path): return 'home' if path == '/' else path.strip('/').replace('/', '-')

def pages():
    p = [('/', 'GoHighLevel experts', 'CRM setup, automation & growth, built right.', 'cat-dashboard'),
         ('/services/', 'GoHighLevel services', 'Setup, automation, funnels, AI agents, SaaS Mode and ongoing support.', 'cat-funnel'),
         ('/guides/', 'Free GoHighLevel guides', 'Step-by-step guides from people who build in HighLevel every day.', 'cat-design'),
         ('/about/', 'About us', 'We build the system your business grows on.', 'cat-va'),
         ('/book/', 'Book a free consultation', 'Talk through your GoHighLevel setup and get a clear plan and quote.', 'cat-wave')]
    for s in S:
        if s['slug'] in LIVE:
            p.append((f"/services/{s['slug']}/", s['name'], SEO[s['slug']][2], CAT_BY_SLUG.get(s['slug'], 'cat-dashboard')))
    for g in GUIDES:
        p.append((f"/guides/{g['slug']}/", 'Free guide', g['title'], CAT_BY_SLUG.get(g['service'], 'cat-design')))
    return p

TPL = """<!DOCTYPE html><html><head><style>
@font-face{{font-family:F;src:url('file://{fonts}/Figtree.ttf')}}@font-face{{font-family:C;src:url('file://{fonts}/Caveat.ttf')}}
*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;overflow:hidden;font-family:F;color:#0A1551;
background:radial-gradient(900px 600px at 0% 0%,#ECEBFF 0,transparent 60%),radial-gradient(800px 600px at 100% 100%,#FFE7D6 0,transparent 60%),#F7F5FF;position:relative}}
.logo{{position:absolute;left:70px;top:56px;height:46px}}
.eb{{position:absolute;left:70px;top:150px;font-family:C;font-weight:700;font-size:44px;color:#FF6100}}
h1{{position:absolute;z-index:2;left:70px;top:210px;width:{tw}px;font-size:{fs}px;line-height:1.08;font-weight:800;letter-spacing:-1.5px}}
.foot{{position:absolute;left:70px;bottom:52px;display:flex;gap:16px;align-items:center;font-size:24px;font-weight:700}}
.pill{{background:#FF6100;color:#fff;padding:12px 22px;border-radius:99px}}.url{{color:#5A61A0}}
.circle{{position:absolute;right:-70px;top:130px;width:460px;height:460px;border-radius:50%;background:{bg}}}
.cat{{position:absolute;right:-10px;bottom:0;height:430px}}
.d{{position:absolute;border-radius:50%}}
</style></head><body>
<img class="logo" src="file://{logo}"><div class="eb">{eb}</div><h1>{title}</h1>
<div class="circle"></div><img class="cat" src="file://{cat}">
<span class="d" style="width:26px;height:26px;background:#FFB629;right:420px;top:120px"></span>
<span class="d" style="width:18px;height:18px;background:#0099FF;right:90px;top:70px"></span>
<div class="foot"><span class="pill">Book a free consultation</span><span class="url">ghlarchitects.com</span></div>
</body></html>"""
BG = {'cat-dashboard':'#DCEBFF','cat-funnel':'#FFE3CC','cat-ai':'#F6DFFF','cat-va':'#DDF5E6','cat-design':'#FFF1C9','cat-mail':'#E3E6FF','cat-wave':'#FFE3CC','cat-theme':'#E8E1FF'}

def main():
    from playwright.sync_api import sync_playwright
    man_p = os.path.join(OUT, 'manifest.json')
    man = json.load(open(man_p)) if os.path.exists(man_p) else {}
    todo = []
    for path, eb, title, cat in pages():
        k = key(path); h = hashlib.md5(f'{eb}|{title}|{cat}|v3'.encode()).hexdigest()
        if man.get(k) != h or not os.path.exists(os.path.join(OUT, k + '.jpg')): todo.append((k, h, eb, title, cat))
    if not todo: print('og: up to date'); return
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 630})
        for k, h, eb, title, cat in todo:
            fs = 60 if len(title) < 45 else 52 if len(title) < 62 else 46
            doc = TPL.format(fonts=FONTS, logo=os.path.join(SRC, 'assets', 'logo.png'), cat=os.path.join(SRC, 'assets', cat + '.webp'),
                             eb=html.escape(eb), title=html.escape(title), fs=fs, tw=640, bg=BG.get(cat, '#E3E6FF'))
            tmp = os.path.join('/tmp', f'og_{k}.html'); open(tmp, 'w').write(doc)
            pg.goto('file://' + tmp); pg.wait_for_timeout(250)
            pg.screenshot(path=os.path.join(OUT, k + '.jpg'), type='jpeg', quality=86)
            man[k] = h; print('og:', k)
        b.close()
    json.dump(man, open(man_p, 'w'), indent=1)

if __name__ == '__main__': main()
