import json
"""GHL Architects site v2: Jotform-style polish (gradient hero, floating UI cards, bold colour-block demo cards,
handwritten accents, scroll reveals, marquee). Content comes from services.py."""
import os, json, shutil, re
from services import S as ALL_S, CATS as ALL_CATS, LIVE
S = [x for x in ALL_S if x['slug'] in LIVE]
CATS = [c for c in ALL_CATS if any(x['cat'] == c[0] for x in S)]
from build import I, ic, TINT, CAT_BY_SLUG, STEPS, HOME_FAQ, faq_ld, E, BOOK, BRAND, OUT, write
BUILD_DATE = '2026-12-12'

DOMAIN = 'https://ghlarchitects.com'
EMAIL = 'hello@ghlarchitects.com'
PHONE = '+17253271106'
PHONE_D = '+1 (725) 327-1106'
SOCIAL = [('Facebook', 'https://www.facebook.com/ghl.architects/', '<path d="M14 8h3V4h-3c-2.8 0-4 1.8-4 4.3V10H7v4h3v8h4v-8h3l1-4h-4V8.5c0-.3.2-.5.5-.5z"/>'),
          ('Instagram', 'https://www.instagram.com/ghl.architects/', '<rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.5" cy="6.5" r="1.2"/>'),
          ('LinkedIn', 'https://www.linkedin.com/company/ghl-architects', '<path d="M4 9h4v12H4zM6 3a2 2 0 110 4 2 2 0 010-4zM10 9h3.8v1.7h.1c.5-1 1.8-2 3.8-2 4 0 4.8 2.6 4.8 6V21h-4v-5.6c0-1.3 0-3-1.9-3s-2.2 1.5-2.2 2.9V21h-4z"/>')]
I['dollar'] = '<path d="M12 2v20M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>'
I['mic'] = '<rect x="9" y="2" width="6" height="12" rx="3"/><path d="M19 10v1a7 7 0 0 1-14 0v-1M12 18v4"/>'
I['bolt'] = '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>'

LOGO = ('<a class="logo" href="/" aria-label="GHL Architects home"><span class="lg" role="img" aria-label="GHL Architects">'
        '<img class="l1" src="/assets/logo/dot.png" alt="" style="left:0;width:6.497%">'
        '<img class="l2" src="/assets/logo/bar1.png" alt="" style="left:6.497%;width:5.684%">'
        '<img class="l3" src="/assets/logo/bar2.png" alt="" style="left:12.181%;width:7.773%">'
        '<img class="l4" src="/assets/logo/word.png" alt="" style="left:19.954%;width:80.046%"></span></a>')
def mascot(name, alt, cls='mascot', eager=False):
    return f'<img class="{cls}" src="/assets/{name}.webp" alt="{E(alt)}" {"" if eager else "loading=\"lazy\" "}decoding="async">'

SQUIGGLE = '<svg class="squig" viewBox="0 0 60 40" aria-hidden="true"><path d="M4 6c14 2 26 8 30 18 2 6-2 10-6 8s-2-10 6-12c8-2 16 2 20 8" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/><path d="M50 22l4 7-8-1" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

CSS = r"""
:root{--navy:#0A1551;--navy2:#0C174E;--ink:#0A1551;--blue:#0099FF;--blue2:#0075E3;--orange:#FF6100;--orange2:#E85700;--gold:#FFB629;--green:#78BB07;
--cream:#FCF1E1;--lav:#F3F3FE;--text:#454E80;--mut:#6C73A8;--line:#E3E5F5;--pink:#E5329E;--purple:#7B2FF2;--amber:#F59E0B;--grass:#22B455;--sky:#1E7BFF;--rose:#FF3D6E}
*{box-sizing:border-box;min-width:0}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;scroll-padding-top:84px}
body{margin:0;background:#fff;color:var(--text);font:400 17px/1.6 Figtree,system-ui,-apple-system,Segoe UI,sans-serif;overflow-x:clip}
h1,h2,h3,h4{color:var(--ink);margin:0;line-height:1.1;font-weight:700;letter-spacing:-.02em;text-wrap:balance}
a{color:var(--blue2)}img,svg{display:block}
.wrap{max-width:1200px;margin:0 auto;padding:0 20px}
.ic{width:22px;height:22px}
.eyebrow{display:inline-flex;align-items:center;gap:8px;color:var(--purple);font-weight:700;font-size:16px}
.hand{font-family:Caveat,cursive;font-weight:700;letter-spacing:0;display:inline-block;transform:rotate(-6deg);line-height:1}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:9px;min-height:52px;padding:0 26px;border-radius:8px;font-weight:700;font-size:16px;text-decoration:none;border:2px solid transparent;transition:transform .2s,box-shadow .2s,background .2s}
.btn .ic{width:18px;height:18px;transition:transform .2s}.btn:hover .ic{transform:translateX(3px)}
.btn--orange{background:var(--orange);color:#fff;box-shadow:0 10px 24px -12px rgba(255,97,0,.8)}.btn--orange:hover{background:var(--orange2);transform:translateY(-2px)}
.btn--navy{background:var(--navy);color:#fff}.btn--navy:hover{transform:translateY(-2px);box-shadow:0 12px 24px -12px rgba(10,21,81,.6)}
.btn--ghost{border-color:#D5D8EE;color:var(--ink);background:#fff}.btn--ghost:hover{border-color:var(--ink)}
.btn--white{background:#fff;color:var(--ink)}.btn--white:hover{transform:translateY(-2px)}
/* reveal + motion */
.js .rv{opacity:0;transform:translateY(26px);transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform .7s cubic-bezier(.2,.7,.2,1)}
.js .rv.in{opacity:1;transform:none}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
@keyframes pop{0%{opacity:0;transform:scale(.85) translateY(10px)}100%{opacity:1;transform:none}}
@keyframes dots{0%,80%,100%{opacity:.25}40%{opacity:1}}
@keyframes wave{0%,100%{transform:scaleY(.35)}50%{transform:scaleY(1)}}
@keyframes slide{to{transform:translateX(-50%)}}
@keyframes draw{to{stroke-dashoffset:0}}
@keyframes pulse{0%{box-shadow:0 0 0 0 rgba(255,255,255,.55)}100%{box-shadow:0 0 0 14px rgba(255,255,255,0)}}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.js .rv{opacity:1;transform:none}}
/* header */
.top{position:sticky;top:0;z-index:50;background:rgba(255,255,255,.86);backdrop-filter:saturate(1.6) blur(12px);-webkit-backdrop-filter:saturate(1.6) blur(12px);border-bottom:1px solid transparent;transition:border-color .2s,box-shadow .2s}
.top.scrolled{border-color:var(--line);box-shadow:0 6px 20px -16px rgba(10,21,81,.4)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;height:72px;gap:16px}
.logo{display:flex;align-items:center;white-space:nowrap}
.nav{display:flex;align-items:center;gap:6px}
.nav>a,.ddb{color:var(--ink);text-decoration:none;font:inherit;font-size:15.5px;font-weight:600;background:none;border:0;cursor:pointer;padding:10px 12px;border-radius:10px;display:inline-flex;align-items:center;gap:6px;transition:background .15s,color .15s}
.nav>a:hover,.ddb:hover,.dd.open .ddb{background:var(--lav);color:var(--blue2)}
.ddb svg{width:14px;height:14px;transition:transform .2s}.dd.open .ddb svg{transform:rotate(180deg)}
.nsep{width:1px;height:28px;background:var(--line);margin:0 8px}
.hright{display:flex;align-items:center;gap:10px}
.hright .btn{min-height:44px;padding:0 20px;font-size:15px;color:#fff;white-space:nowrap}
.hright .short{display:none}
.burger{display:none;width:44px;height:44px;border-radius:12px;border:1px solid var(--line);background:#fff;cursor:pointer;place-items:center;color:var(--navy)}
.burger svg{width:22px;height:22px}
.mega{position:absolute;left:0;right:0;top:100%;background:#fff;border-top:1px solid var(--line);box-shadow:0 30px 50px -30px rgba(10,21,81,.35);opacity:0;visibility:hidden;transform:translateY(-6px);transition:opacity .18s,transform .18s,visibility .18s}
.dd.open .mega{opacity:1;visibility:visible;transform:none}
.mega .wrap{display:block!important;height:auto!important;padding-top:30px;padding-bottom:36px}
.mh{display:flex;justify-content:space-between;align-items:center;margin-bottom:22px}
.mh b{font-size:13.5px;letter-spacing:.06em;color:var(--navy);text-transform:uppercase}
.mh a{font-size:14.5px;font-weight:700;color:var(--blue2);text-decoration:none;display:inline-flex;gap:6px;align-items:center}.mh a svg{width:16px;height:16px}
.mgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px 28px}
.mi{display:flex;gap:14px;align-items:flex-start;text-decoration:none;padding:8px;margin:-8px;border-radius:14px;transition:background .15s}
.mi:hover{background:var(--lav)}
.mt{flex:none;width:98px;height:72px;border-radius:10px;display:grid;place-items:end center;overflow:hidden;box-shadow:inset 0 0 0 1px rgba(10,21,81,.06)}
.mt img{width:88px;height:auto;display:block}
.mi b{display:block;color:var(--navy);font-size:15.5px;margin:4px 0 4px}
.mi span{display:block;color:var(--mut);font-size:13.5px;line-height:1.45}
.mi:hover b{color:var(--blue2)}
.mgrid.g3{grid-template-columns:repeat(3,minmax(0,1fr))}
.mgrid.mg-s{display:block}
.msub{margin:0 0 12px;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--mut)}
.msub2{margin-top:22px;padding-top:18px;border-top:1px solid var(--line)}
.sgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:6px 18px}
.si{display:flex;gap:12px;align-items:flex-start;text-decoration:none;padding:9px 10px;border-radius:12px;transition:background .15s}
.si:hover{background:var(--lav)}
.sic{flex:none;width:34px;height:34px;border-radius:10px;display:grid;place-items:center;color:#fff}
.sic .ic{width:18px;height:18px}
.si b{display:block;color:var(--navy);font-size:14.5px;line-height:1.3}
.si span span{display:-webkit-box;-webkit-line-clamp:1;-webkit-box-orient:vertical;overflow:hidden;color:var(--mut);font-size:12.5px;line-height:1.45;margin-top:2px}
@media(max-width:1180px){.sgrid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:980px){.sgrid{grid-template-columns:1fr}.si span span{display:none}}

.mega-g{padding:0;background:linear-gradient(90deg,#F6F7FC 50%,#fff 50%)}
.gwrap{display:flex;max-width:1208px;margin:0 auto;padding:0 24px;box-sizing:border-box}
.gside{flex:0 0 280px;box-sizing:border-box;background:#F6F7FC;padding:30px 24px 30px 0;display:flex;flex-direction:column;gap:2px;border-right:1px solid var(--line)}
.gbrowse{font-size:13.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--navy);margin:0 0 14px 4px}
.gcat{display:flex;justify-content:space-between;align-items:center;width:100%;text-align:left;font:inherit;font-size:14.5px;font-weight:600;color:var(--navy);background:none;border:0;border-radius:10px;padding:7px 12px;cursor:pointer;white-space:nowrap}
.gcat .chr{width:16px;height:16px;opacity:.7}
.gcat:hover,.gcat.on{background:#E9ECFB;color:var(--blue2)}
.gall{margin-top:auto;padding:18px 16px 0;border-top:1px solid var(--line);font-weight:700;color:var(--blue2);text-decoration:none;display:flex;justify-content:space-between;align-items:center;font-size:15px}.gall svg{width:16px;height:16px}
.gmain{flex:1;background:#fff;padding:30px 0 26px 40px;min-width:0}
.gpane{display:none}.gpane.on{display:block}
.ggrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px 30px}
.gi{display:flex;gap:14px;align-items:flex-start;text-decoration:none;padding:8px;margin:-8px;border-radius:12px;transition:background .15s}
.gi:hover{background:var(--lav)}
.gic{flex:none;width:42px;height:42px;border-radius:12px;background:#0075E3;color:#fff;display:grid;place-items:center;box-shadow:inset 0 0 0 1px rgba(10,21,81,.06)}
.gic svg{width:20px;height:20px}
.gi b{display:block;color:var(--navy);font-size:15.5px;margin:2px 0 3px}.gi:hover b{color:var(--blue2)}
.gi>span>span{display:block;color:var(--mut);font-size:13.5px;line-height:1.45}
.gstrip{margin-top:28px;background:#F6F7FC;border-radius:16px;padding:14px 18px;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.gstrip b{color:var(--navy);margin-right:8px;font-size:15px}
.gstrip a{font-size:14px;font-weight:600;color:var(--navy);text-decoration:none;background:#fff;border:1px solid var(--line);border-radius:99px;padding:7px 14px}
.gstrip a:hover{border-color:var(--blue2);color:var(--blue2)}
.gstrip .gcta{margin-left:auto;border:0;background:none;color:var(--blue2);font-weight:700;display:inline-flex;gap:6px;align-items:center;padding:7px 0}.gstrip .gcta svg{width:16px;height:16px}
@media(max-width:1180px){.ggrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:980px){.mega-g{background:#fff}.gwrap{display:block;padding:0}.gside{display:none}.gmain{padding:12px 0 8px}.gpane{display:none!important}.gpane[data-pane="feat"]{display:block!important}.ggrid{grid-template-columns:1fr;gap:14px}.gstrip{display:none}}
@media(max-width:1180px){.mgrid{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:980px){
 .burger{display:grid}
 .nav{display:none;position:absolute;left:0;right:0;top:100%;background:#fff;border-top:1px solid var(--line);flex-direction:column;align-items:stretch;gap:0;padding:10px 20px 24px;max-height:calc(100vh - 72px);overflow:auto;box-shadow:0 30px 50px -30px rgba(10,21,81,.35)}
 .top.menu-open .nav{display:flex}
 .nav>a,.ddb{width:100%;justify-content:space-between;padding:14px 6px;font-size:17px;border-radius:0;border-bottom:1px solid var(--line)}
 .nav>a:hover,.ddb:hover,.dd.open .ddb{background:none}
 .nsep{display:none}
 .mega{position:static;box-shadow:none;border:0;opacity:1;visibility:visible;transform:none;display:none}
 .dd.open .mega{display:block}
 .mega .wrap{padding:12px 0 8px}
 .mh{margin-bottom:12px}
 .mgrid,.mgrid.g3{grid-template-columns:1fr;gap:14px}
 .mt{width:64px;height:48px}.mt img{width:58px}
}
@media(max-width:480px){.lg{height:auto;width:min(180px,44vw)}.hright,.hright .btn{flex-shrink:0}.logo{min-width:0;flex-shrink:1}.top .wrap{gap:8px}.hright{gap:8px}.hright .full{display:none}.hright .short{display:inline}.hright .btn{padding:0 13px;font-size:14px;min-height:42px}.burger{width:42px;height:42px}}
/* animated logo */
.lg{position:relative;display:block;height:34px;aspect-ratio:862/120}
.lg img{position:absolute;top:0;height:100%;max-width:none}
.l1{transform-origin:50% 78%}.l2,.l3{transform-origin:50% 100%}
.lg-anim .top .l1{animation:lgPop .55s cubic-bezier(.34,1.56,.64,1) both}
.lg-anim .top .l2{animation:lgRise .55s .12s cubic-bezier(.34,1.56,.64,1) both}
.lg-anim .top .l3{animation:lgRise .6s .24s cubic-bezier(.34,1.56,.64,1) both}
.lg-anim .top .l4{animation:lgWord .6s .36s ease-out both}
.logo:hover .l1{animation:lgHop .5s ease}.logo:hover .l2{animation:lgHop .5s .07s ease}.logo:hover .l3{animation:lgHop .5s .14s ease}
@keyframes lgPop{0%{transform:scale(0)}100%{transform:scale(1)}}
@keyframes lgRise{0%{transform:scaleY(0)}100%{transform:scaleY(1)}}
@keyframes lgWord{0%{opacity:0;transform:translateX(-10px)}100%{opacity:1;transform:none}}
@keyframes lgHop{0%,100%{transform:translateY(0)}40%{transform:translateY(-16%)}}
@media(prefers-reduced-motion:reduce){.lg img{animation:none!important}}
/* hero */
.hero{position:relative;overflow:hidden;background:linear-gradient(135deg,#F1EEFF 0%,#FBF3FF 45%,#FFF2E8 100%);padding:64px 0 84px}
.hero:before{content:"";position:absolute;width:640px;height:640px;right:-120px;top:-160px;border-radius:50%;background:radial-gradient(circle,rgba(123,47,242,.16),transparent 65%)}
.hero:after{content:"";position:absolute;width:520px;height:520px;left:-180px;bottom:-260px;border-radius:50%;background:radial-gradient(circle,rgba(255,97,0,.14),transparent 65%)}
.hero .wrap{position:relative;z-index:1;display:grid;grid-template-columns:1.02fr .98fr;gap:40px;align-items:center}
.hero h1{font-size:clamp(38px,5.6vw,64px);margin-top:14px}
.hero h1 .grad{background:linear-gradient(90deg,var(--orange),var(--pink) 50%,var(--purple));-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p.lead{font-size:clamp(17px,1.9vw,20px);margin:20px 0 0;max-width:560px}
.cta-row{display:flex;flex-wrap:wrap;gap:12px;margin-top:30px;align-items:center}
.note{display:flex;align-items:flex-start;gap:6px;color:var(--orange);font-size:27px;margin:20px 0 0 34px;transform:rotate(-3deg);transform-origin:left}
.note .squig{width:40px;height:28px;color:var(--orange);margin-top:-10px;transform:scaleY(-1) rotate(-10deg)}
.dot{position:absolute;border-radius:50%;z-index:0;animation:bob 6s ease-in-out infinite}
.d1{width:46px;height:46px;background:var(--orange);left:6%;top:52%;animation-delay:.8s}.d2{width:22px;height:22px;background:var(--gold);right:4%;top:44%;animation-delay:1.6s}.d3{width:30px;height:30px;background:var(--purple);opacity:.85;left:42%;top:-2%;animation-delay:.3s}
/* feature rows */
.cdemo{position:relative;z-index:1;width:100%;max-width:460px;margin:0 auto}
.cd-card{background:#fff;border:1px solid var(--line);border-radius:24px;overflow:hidden;box-shadow:0 30px 60px -28px rgba(10,21,81,.35),0 0 0 6px rgba(255,255,255,.6)}
.cd-head{display:flex;align-items:center;gap:11px;padding:14px 16px;background:var(--navy);color:#fff}
.cd-av{flex:none;width:42px;height:42px;border-radius:50%;background:linear-gradient(135deg,#FFB629,#FF6100);display:grid;place-items:center;overflow:hidden}
.cd-av img{width:120%;height:auto;margin-top:8px}
.cd-who{min-width:0}.cd-who b{display:block;font-size:15.5px;line-height:1.2}
.cd-who small{display:flex;align-items:center;gap:6px;font-size:12.5px;color:#B9C0EA;margin-top:3px}
.cd-who small i{width:8px;height:8px;border-radius:50%;background:#3DDC84;box-shadow:0 0 0 3px rgba(61,220,132,.2)}
.cd-tag{margin-left:auto;font-size:12px;font-weight:700;background:rgba(255,255,255,.12);border-radius:99px;padding:5px 10px;white-space:nowrap}
.cd-replay{flex:none;width:32px;height:32px;border-radius:10px;border:0;background:rgba(255,255,255,.12);color:#fff;font-size:16px;cursor:pointer;display:grid;place-items:center}
.cd-replay:hover{background:rgba(255,255,255,.22)}.cd-replay svg{width:16px;height:16px}
.cd-tabs{display:flex;gap:6px;padding:10px 12px;border-bottom:1px solid var(--line);background:var(--lav)}
.cd-tab{flex:1;font:inherit;font-size:13px;font-weight:700;color:var(--mut);background:none;border:0;border-radius:10px;padding:8px 6px;cursor:pointer}
.cd-tab.on{background:#fff;color:var(--navy);box-shadow:0 2px 8px -2px rgba(10,21,81,.15)}
.cd-msgs{height:400px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;padding:18px 16px;background:#fff;scroll-behavior:smooth;scrollbar-width:thin}
.cd-row{display:flex;animation:cdIn .3s ease both}.cd-row.me{justify-content:flex-end}
.cd-b{display:block;max-width:80%;padding:10px 14px;font-size:14.5px;line-height:1.45;border-radius:18px}
.cd-row.me .cd-b{background:var(--blue2);color:#fff;border-bottom-right-radius:6px}
.cd-row.ai .cd-b{background:var(--lav);color:var(--navy);border-bottom-left-radius:6px}
.cd-row.ai .cd-b.cd-ok{background:#EAF9EF;border:1px solid #BFEBCD}
.cd-booked{display:flex;align-items:center;gap:6px;width:max-content;margin-top:8px;font-size:12px;font-weight:800;color:#fff;background:var(--grass);border-radius:99px;padding:5px 10px}
.cd-booked:before{content:"✓"}
.cd-dots{display:flex;gap:4px;padding:3px 0}.cd-dots i{width:7px;height:7px;border-radius:50%;background:var(--mut);animation:cdDot 1s infinite}
.cd-dots i:nth-child(2){animation-delay:.15s}.cd-dots i:nth-child(3){animation-delay:.3s}
.cd-crm{animation:cdIn .3s ease both;border:1px dashed #F5B98E;background:#FFF6EF;border-radius:16px;padding:12px 14px;margin-top:4px}
.cd-crm b{display:block;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--orange2);margin-bottom:8px}
.cd-steps{display:flex;flex-wrap:wrap;gap:6px}.cd-steps span{font-size:12.5px;font-weight:700;color:var(--navy);background:#fff;border:1px solid #FFD9BF;border-radius:99px;padding:4px 10px}
.cd-foot{display:flex;gap:8px;padding:12px 14px;border-top:1px solid var(--line)}
.cd-in{flex:1;display:flex;align-items:center;min-height:42px;padding:0 14px;border:1px solid var(--line);border-radius:12px;color:var(--mut);font-size:14px}
.cd-send{flex:none;width:42px;height:42px;border-radius:12px;background:var(--orange);color:#fff;display:grid;place-items:center}.cd-send svg{width:18px;height:18px}
.cdemo .cd-note,.row .cdemo .cd-note{text-align:center;font-size:13px!important;color:var(--mut);margin:14px 0 0}
.row .art .cdemo{max-width:440px}
@keyframes cdIn{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
@keyframes cdDot{0%,80%,100%{opacity:.35;transform:none}40%{opacity:1;transform:translateY(-3px)}}
@media(max-width:480px){.cd-msgs{height:360px;padding:14px 12px}.cd-b{font-size:14px;max-width:86%}.cd-tag{display:none}}
.vcmp{display:grid;grid-template-columns:1fr 1fr;gap:22px;max-width:980px;margin:0 auto}
.vc{background:#fff;border:1px solid var(--line);border-radius:22px;padding:30px;display:flex;flex-direction:column;align-items:flex-start}
.vc--on{border:2px solid var(--orange);box-shadow:0 24px 50px -30px rgba(255,97,0,.5)}
.vt{color:#fff;font-size:13px;font-weight:800;border-radius:99px;padding:5px 12px}.vc h3{font-size:22px;margin:14px 0 6px;color:var(--navy)}
.vc ul{margin:6px 0 22px;padding-left:20px;display:grid;gap:8px;font-size:16px}.vc .btn{margin-top:auto}
@media(max-width:760px){.vcmp{grid-template-columns:1fr}}
.trp{display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;margin:4px 0 22px;font-size:15px;color:var(--mut)}
.trp-b{display:inline-flex;align-items:center;gap:7px;background:#14A800;color:#fff;font-weight:800;border-radius:99px;padding:7px 14px}.trp-b svg{width:16px;height:16px}
.trp a{color:var(--blue2);font-weight:700}
.trp-c{display:inline-flex;align-items:center;gap:7px;background:var(--navy);color:#fff;font-weight:800;border-radius:99px;padding:6px 14px 6px 8px}.trp-c img{height:22px;width:auto;border-radius:50%;background:#fff}
.csq{margin:10px 0 24px;padding:22px 26px;border-left:4px solid var(--orange);background:var(--lav);border-radius:0 18px 18px 0;font-size:18px;line-height:1.6;color:var(--navy)}
.csq cite{display:block;margin-top:10px;font-style:normal;font-size:14px;font-weight:700;color:var(--mut)}
.nfg{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.nfm{display:flex;align-items:center;gap:14px;max-width:760px;margin:18px auto 0;background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 20px;color:var(--navy);text-decoration:none}
.nfm b{display:block;font-size:17px}.nfm small{display:block;font-size:14.5px;color:var(--mut);margin-top:2px}.nfm .nfi{flex:none}
.nf{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px;color:var(--navy);text-decoration:none;transition:transform .2s,box-shadow .2s}
.nf:hover{transform:translateY(-4px);box-shadow:0 20px 40px -24px rgba(10,21,81,.35)}
.nfi{width:46px;height:46px;border-radius:14px;display:grid;place-items:center;color:#fff}.nfi svg{width:22px;height:22px}
.nf h3{font-size:18px;margin:14px 0 6px}.nf p{font-size:14.5px;line-height:1.5;color:var(--mut);margin:0}
@media(max-width:1100px){.nfg{grid-template-columns:repeat(2,1fr)}}@media(max-width:640px){.nfg{grid-template-columns:1fr 1fr}}@media(max-width:420px){.nfg{grid-template-columns:1fr}}
.badges{padding:34px 0 30px;background:#fff;border-top:1px solid var(--line)}
.badges p{text-align:center;margin:0 0 18px;font-size:15px;color:var(--ink)}
.brow{overflow:hidden;-webkit-mask:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent);mask:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent)}
.btrack{display:flex;align-items:center;gap:44px;width:max-content;padding-right:44px;animation:tmove 40s linear infinite}
.brow:hover .btrack{animation-play-state:paused}
.btrack img{height:110px;width:auto;transition:transform .2s}.btrack img:hover{transform:scale(1.08)}
@media(max-width:600px){.btrack img{height:84px}.btrack{gap:28px;padding-right:28px}}
@media(prefers-reduced-motion:reduce){.btrack{animation:none;flex-wrap:wrap;width:auto;justify-content:center}}
.pfam{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.pain{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px}
.pi{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;background:#FFECEF;color:#E5326B}.pi svg{width:21px;height:21px}
.pain h3{font-size:18px;margin:14px 0 6px;color:var(--navy)}.pain p{font-size:15px;line-height:1.5;color:var(--mut);margin:0}
.stakes{max-width:760px;margin:26px auto 0;text-align:center;font-size:18px;font-weight:700;color:var(--navy)}
.proofq{max-width:760px;margin:24px auto 22px;background:var(--lav);border-radius:20px;padding:22px 26px;text-align:center}
.proofq blockquote{margin:0;font-size:19px;line-height:1.5;color:var(--navy);font-weight:600}
.proofq figcaption{margin-top:10px;font-size:14px;color:var(--mut)}.proofq .pq-stars{display:inline;color:#F59E0B;letter-spacing:2px;margin-right:6px}.proofq a{color:var(--blue2);font-weight:700}
.wins{display:grid;grid-template-columns:1fr 1fr;gap:16px;max-width:980px;margin:0 auto}
.win{display:flex;gap:14px;background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px}
.wi{flex:none;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:#E8F8EE;color:#16A34A}.wi svg{width:20px;height:20px}
.win h3{font-size:18px;margin:0 0 4px;color:var(--navy)}.win p{margin:0;font-size:15px;line-height:1.5;color:var(--mut)}
@media(max-width:980px){.pfam{grid-template-columns:1fr 1fr}}@media(max-width:640px){.pfam,.wins{grid-template-columns:1fr}}
.rows{display:grid;gap:90px}
.row{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
.row.flip .art{order:2}
.row .art{position:relative;display:grid;place-items:center;min-height:380px}
.row .art:before{content:"";position:absolute;width:min(380px,82%);aspect-ratio:1;border-radius:50%;background:var(--bgc)}
.row .art .mascot{position:relative;z-index:1;width:100%;max-width:400px;height:auto;filter:drop-shadow(0 24px 30px rgba(10,21,81,.18))}
.row h2{font-size:clamp(30px,3.8vw,46px)}
.row p{font-size:18px;margin:16px 0 0}
.row ul{list-style:none;padding:0;margin:20px 0 26px;display:grid;gap:10px}
.row li{display:flex;gap:10px;align-items:center;font-weight:600;color:var(--ink)}
.row li .ic{width:22px;height:22px;color:#fff;border-radius:50%;padding:4px;flex:none}
@media(max-width:860px){.row{grid-template-columns:1fr;gap:20px}.row.flip .art{order:0}.row .art{min-height:0}.row .art .mascot{max-width:300px}.rows{gap:64px}}
.ic-w{display:contents}.row li:nth-child(1) .ic{background:var(--orange)}.row li:nth-child(2) .ic{background:var(--purple)}.row li:nth-child(3) .ic{background:var(--grass)}
.free{font-style:italic;font-weight:600;opacity:.92}
.ticks{display:flex;flex-wrap:wrap;gap:10px 22px;margin:26px 0 0;padding:0;list-style:none;font-size:15px;color:var(--ink);font-weight:500}
.ticks li{display:flex;align-items:center;gap:7px}.ticks .ic{width:18px;height:18px;color:#fff;background:var(--grass);border-radius:50%;padding:3px}
.stage{position:relative;min-height:460px;display:grid;place-items:center}
.stage .mascot{position:relative;z-index:1;width:100%;max-width:560px;height:auto;filter:drop-shadow(0 30px 40px rgba(10,21,81,.18))}
.chip{position:absolute;z-index:2;display:flex;align-items:center;gap:11px;background:#fff;border-radius:14px;padding:11px 15px 11px 11px;box-shadow:0 18px 40px -16px rgba(10,21,81,.35);font-size:14px;color:var(--ink);font-weight:700;line-height:1.25;white-space:nowrap;animation:pop .6s both,bob 5s ease-in-out infinite}
.chip small{display:block;font-weight:500;color:var(--mut);font-size:12.5px}
.chip .ci{width:38px;height:38px;border-radius:10px;display:grid;place-items:center;color:#fff;flex:none}
.chip .ci .ic{width:19px;height:19px}
.chip.c1{left:-2%;top:8%;animation-delay:.2s,0s}.chip.c2{right:-2%;top:2%;animation-delay:.4s,1.2s}
.chip.c3{left:2%;bottom:10%;animation-delay:.6s,2.1s}.chip.c4{right:0;bottom:16%;animation-delay:.8s,.6s}
@media(max-width:960px){.hero .wrap{grid-template-columns:1fr;text-align:center}.hero p.lead{margin-inline:auto}.cta-row,.ticks{justify-content:center}.note{display:none}.stage{min-height:0;max-width:520px;margin:0 auto}}
@media(max-width:560px){.chip{font-size:12.5px;padding:8px 11px 8px 8px;white-space:normal;max-width:62%}.chip .ci{width:30px;height:30px}.chip small{display:none}.chip.c2,.chip.c3{display:none}.chip.c1{left:0;top:0}.chip.c4{right:0;bottom:6%}}
/* marquee */
.tools{padding:30px 0 34px;border-bottom:1px solid var(--line);background:#fff}
.tools p{text-align:center;margin:0 0 16px;font-size:15px;font-weight:700;color:var(--ink)}
.trow{overflow:hidden;padding:5px 0;-webkit-mask:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
.track{display:flex;gap:10px;width:max-content;padding-right:10px;animation:tmove 70s linear infinite}.track.tr2{animation-direction:reverse;animation-duration:80s}
.trow:hover .track{animation-play-state:paused}.track>*,.track>div>*{margin-right:0}
@keyframes tmove{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@media(prefers-reduced-motion:reduce){.track{animation:none;flex-wrap:wrap;width:auto;justify-content:center}}
.tool{transition:transform .2s,border-color .2s;display:flex;align-items:center;gap:9px;padding:10px 18px;border:1px solid var(--line);border-radius:999px;font-weight:700;color:var(--ink);font-size:15px;white-space:nowrap;background:#fff}
.tool:hover{transform:translateY(-2px);border-color:#B9BEE0}
.tool i{width:10px;height:10px;border-radius:50%;display:block}
/* sections */
section{padding:96px 0}
.head{text-align:center;max-width:780px;margin:0 auto 52px}
.head h2{font-size:clamp(30px,4vw,48px)}
.head h2 .hand{color:var(--grass);font-size:1.15em;margin-right:6px;vertical-align:-.05em}
.head p{margin:16px 0 0;font-size:18.5px}
.dark{background:var(--navy);color:#C8CEED}.dark h2,.dark h3{color:#fff}
.cream{background:var(--cream)}.lav{background:var(--lav)}
/* demo colour blocks */
.demos{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
@media(max-width:980px){.demos{grid-template-columns:repeat(2,1fr)}}@media(max-width:640px){.demos{grid-template-columns:1fr}}
.demo{border-radius:20px;padding:28px 24px 0;color:#fff;text-decoration:none;display:flex;flex-direction:column;overflow:hidden;transition:transform .3s}
.demo:hover{transform:translateY(-6px)}
.demo h3{color:#fff;font-size:24px;display:flex;align-items:center;justify-content:center;gap:10px}
.demo h3 .ic{width:24px;height:24px}
.demo p{margin:8px 0 22px;text-align:center;color:rgba(255,255,255,.85);font-size:15.5px}
.screen{margin-top:auto;background:#fff;border-radius:18px 18px 0 0;padding:18px;min-height:260px;color:var(--ink);font-size:14px;box-shadow:0 -10px 30px -10px rgba(0,0,0,.25);transition:transform .3s}
.demo:hover .screen{transform:translateY(-4px)}
.who-row{display:flex;align-items:center;gap:10px;font-weight:700;margin-bottom:12px}
.av{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;color:#fff;flex:none}
.av .ic{width:18px;height:18px}
.who-row small{display:block;color:var(--mut);font-weight:500;font-size:12px}
.b{max-width:85%;padding:9px 12px;border-radius:14px;margin:7px 0;line-height:1.4}
.b.in{background:#F1F2FB;border-top-left-radius:4px}.b.out{background:#E5F1FF;margin-left:auto;border-top-right-radius:4px;color:#06357A}
.typing{display:inline-flex;gap:4px;padding:12px 14px;background:#F1F2FB;border-radius:14px}
.typing i{width:7px;height:7px;border-radius:50%;background:#8A90BF;animation:dots 1.2s infinite}.typing i:nth-child(2){animation-delay:.15s}.typing i:nth-child(3){animation-delay:.3s}
.callc{text-align:center;padding-top:6px}
.callc .big{width:76px;height:76px;margin:6px auto 10px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(135deg,#FF8A3D,#E5329E);color:#fff;animation:pulse 1.8s infinite}
.callc .big .ic{width:32px;height:32px}
.bars{display:flex;justify-content:center;align-items:center;gap:4px;height:40px;margin:12px 0}
.bars i{width:4px;height:100%;border-radius:3px;background:var(--purple);transform-origin:center;animation:wave 1s ease-in-out infinite}
.flow{display:grid;gap:10px}
.node{display:flex;align-items:center;gap:10px;padding:10px 12px;border:1.5px solid var(--line);border-radius:12px;font-weight:600;position:relative;background:#fff}
.node .ni{width:30px;height:30px;border-radius:8px;display:grid;place-items:center;color:#fff;flex:none}.node .ni .ic{width:16px;height:16px}
.node+.node:before{content:"";position:absolute;left:26px;top:-12px;height:12px;border-left:2px dashed #B9BEE0}
.slots{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:10px}
.slot{padding:9px 0;border:1.5px solid var(--line);border-radius:10px;text-align:center;font-weight:600;font-size:13px}
.slot.on{background:var(--grass);border-color:var(--grass);color:#fff}
.ok{margin-top:14px;display:flex;gap:8px;align-items:center;font-weight:700;color:#178A3C}.ok .ic{width:18px;height:18px}
.page{border:1.5px solid var(--line);border-radius:12px;overflow:hidden}
.page .bar{display:flex;gap:5px;padding:8px 10px;background:#F4F5FC}.page .bar i{width:8px;height:8px;border-radius:50%;background:#D5D8EE}
.page .bd{padding:14px}.ln{height:9px;border-radius:6px;background:#E8EAF7;margin:7px 0}
.page .cta{margin-top:12px;height:30px;border-radius:8px;background:var(--orange)}
.meter{margin-top:14px;font-weight:700;font-size:13px}.meter .tr{height:8px;border-radius:6px;background:#E8EAF7;margin-top:6px;overflow:hidden}.meter .tr b{display:block;height:100%;width:72%;background:linear-gradient(90deg,var(--sky),var(--purple));border-radius:6px}
.stars{display:flex;gap:3px;color:var(--gold)}.stars .ic{width:20px;height:20px;fill:currentColor}
/* services explorer */
.tabs{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin:0 auto 34px}
.tab{border:1.5px solid #D5D8EE;background:#fff;color:var(--ink);font:600 15px Figtree,sans-serif;padding:10px 18px;border-radius:999px;cursor:pointer;min-height:44px;transition:background .2s,color .2s,border-color .2s}
.tab:hover{border-color:var(--ink)}.tab[aria-pressed=true]{background:var(--navy);border-color:var(--navy);color:#fff}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
@media(max-width:980px){.grid{grid-template-columns:repeat(2,1fr)}}@media(max-width:620px){.grid{grid-template-columns:1fr}}
.card{position:relative;background:#fff;border:1px solid var(--line);border-radius:16px;padding:24px;display:flex;flex-direction:column;gap:10px;text-decoration:none;color:var(--text);overflow:hidden;transition:transform .25s,box-shadow .25s,border-color .25s}
.card:after{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:var(--c,#0099FF);transform:scaleX(0);transform-origin:left;transition:transform .35s}
a.card:hover{transform:translateY(-5px);box-shadow:0 22px 40px -22px rgba(10,21,81,.45);border-color:transparent}
a.card:hover:after{transform:scaleX(1)}
.card h3{font-size:20px}.card p{margin:0;font-size:15.5px}
.card .more{margin-top:auto;padding-top:6px;color:var(--blue2);font-weight:700;font-size:15px;display:flex;align-items:center;gap:6px}
.card .more .ic{width:16px;height:16px;transition:transform .2s}a.card:hover .more .ic{transform:translateX(4px)}
.badge{width:50px;height:50px;border-radius:14px;display:grid;place-items:center}
.card[hidden]{display:none}
/* steps */
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:22px;position:relative}
.steps:before{content:"";position:absolute;left:12%;right:12%;top:31px;border-top:2px dashed #C9CDEA;z-index:0}
@media(max-width:900px){.steps{grid-template-columns:repeat(2,1fr)}.steps:before{display:none}}@media(max-width:520px){.steps{grid-template-columns:1fr}}
.step{position:relative;z-index:1;text-align:center;padding:0 6px}
.step .n{width:62px;height:62px;margin:0 auto 18px;border-radius:50%;display:grid;place-items:center;font-size:22px;font-weight:800;color:#fff;box-shadow:0 0 0 8px #fff}
.step .n{position:relative;animation:stBob 2.8s ease-in-out infinite;animation-delay:var(--d)}
.step .n:before,.step .n:after{content:"";position:absolute;inset:0;border-radius:50%;border:3px solid var(--c);opacity:0;animation:stRing 2.8s ease-out infinite;animation-delay:var(--d)}
.step .n:after{animation-delay:calc(var(--d) + .5s)}
.steps:after{content:"";position:absolute;top:27px;left:12.5%;width:10px;height:10px;margin-left:-5px;border-radius:50%;background:var(--orange);box-shadow:0 0 0 5px rgba(255,97,0,.18);z-index:0;animation:stRun 2.8s linear infinite}
@keyframes stBob{0%,100%{transform:translateY(0)}20%{transform:translateY(-6px) scale(1.06)}40%{transform:translateY(0) scale(1)}}
@keyframes stRing{0%{transform:scale(1);opacity:.55}70%,100%{transform:scale(1.9);opacity:0}}
@keyframes stRun{0%{left:12.5%;background:#FF6100}33%{background:#E5329E}66%{background:#7B2FF2}95%{left:87.5%;opacity:1;background:#1E7BFF}100%{left:87.5%;opacity:0}}
@media(max-width:900px){.steps:after{display:none}}
@media(prefers-reduced-motion:reduce){.step .n,.step .n:before,.step .n:after,.steps:after{animation:none}}
.step h3{font-size:20px}.step p{margin:8px 0 0;font-size:15.5px}
/* who */
.whos{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
@media(max-width:900px){.whos{grid-template-columns:1fr}}
.whoc{border-radius:20px;padding:30px;color:#fff;position:relative;overflow:hidden;min-height:250px}
.whoc h3{color:#fff;font-size:24px}.whoc p{color:rgba(255,255,255,.9);margin:10px 0 0;max-width:340px}
.whoc .ic{width:30px;height:30px;margin-bottom:16px}
.whoc:after{content:"";position:absolute;right:-60px;bottom:-60px;width:200px;height:200px;border-radius:50%;background:rgba(255,255,255,.12)}
/* faq */
.faq{max-width:840px;margin:0 auto}
.faq details{background:#fff;border:1px solid var(--line);border-radius:14px;margin-bottom:12px;transition:box-shadow .2s}
.faq details[open]{box-shadow:0 14px 30px -20px rgba(10,21,81,.35)}
.faq summary{cursor:pointer;list-style:none;padding:20px 24px;font-weight:700;color:var(--ink);display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:17.5px}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";flex:none;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:var(--lav);color:var(--purple);font-size:20px;transition:transform .25s}
.faq details[open] summary:after{transform:rotate(45deg);background:var(--purple);color:#fff}
.faq details p{margin:0;padding:0 24px 22px}
/* band */
.band{position:relative;overflow:hidden;padding:84px 0}
.band .wrap{display:grid;grid-template-columns:280px 1fr;gap:40px;align-items:center}
.band h2{font-size:clamp(30px,4vw,48px);color:#fff}
.band p{max-width:620px;margin:14px 0 0;font-size:18.5px;color:#C8CEED}
.band .mascot{width:100%;max-width:280px;animation:bob 5s ease-in-out infinite}
.band:before{content:"";position:absolute;inset:auto -10% -60% auto;width:620px;height:620px;border-radius:50%;background:radial-gradient(circle,rgba(229,50,158,.35),transparent 60%)}
.band:after{content:"";position:absolute;left:-200px;top:-260px;width:520px;height:520px;border-radius:50%;background:radial-gradient(circle,rgba(0,153,255,.28),transparent 60%)}
.band .wrap>*{position:relative;z-index:1}
@media(max-width:780px){.band .wrap{grid-template-columns:1fr;text-align:center}.band .cta-row{justify-content:center}.band p{margin-inline:auto}.band .mascot{max-width:190px;margin:0 auto}}
/* service page */
.crumbs{font-size:14px;color:var(--mut);margin-bottom:18px}.crumbs a{color:var(--mut);text-decoration:none}.crumbs a:hover{color:var(--blue2)}
.shero{position:relative;overflow:hidden;padding:40px 0 80px}
.shero .wrap{position:relative;z-index:1;display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:center}
.shero h1{font-size:clamp(34px,4.8vw,56px);margin-top:12px}
.shero p.lead{font-size:18.5px;margin:18px 0 0}
.shero .stage{min-height:400px}.shero .stage .mascot{max-width:520px}
@media(max-width:960px){.shero .wrap{grid-template-columns:1fr;text-align:center}.shero .cta-row{justify-content:center}.shero .stage{min-height:0;max-width:440px;margin:0 auto}}
.pains{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
@media(max-width:860px){.pains{grid-template-columns:1fr}}
.pain{background:#fff;border-radius:18px;padding:28px;box-shadow:0 16px 34px -24px rgba(10,21,81,.35)}
.pain .x{width:42px;height:42px;border-radius:12px;display:grid;place-items:center;background:#FFE9E0;color:var(--orange);margin-bottom:14px}
.pain .x .ic{width:20px;height:20px}
.pain h3{font-size:19.5px}.pain p{margin:8px 0 0;font-size:15.5px}
.incl{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
@media(max-width:980px){.incl{grid-template-columns:repeat(2,1fr)}}@media(max-width:520px){.incl{grid-template-columns:1fr}}
.inc{border-radius:16px;padding:22px;background:#fff;border:1px solid var(--line);display:flex;flex-direction:column;gap:12px;font-weight:600;color:var(--ink);transition:transform .25s,box-shadow .25s}
.inc:hover{transform:translateY(-4px);box-shadow:0 18px 34px -22px rgba(10,21,81,.4)}
.inc .ci{width:40px;height:40px;border-radius:12px;display:grid;place-items:center;color:#fff}.inc .ci .ic{width:20px;height:20px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:28px}
@media(max-width:860px){.split{grid-template-columns:1fr}}
.fitbox{border-radius:22px;padding:34px;color:#fff;background:linear-gradient(135deg,var(--purple),var(--pink))}
.fitbox h2{color:#fff;font-size:clamp(26px,3vw,36px)}
.fitbox ul{list-style:none;padding:0;margin:20px 0 26px;display:grid;gap:12px}
.fitbox li{display:flex;gap:10px;align-items:center;font-weight:600;font-size:17px}
.fitbox li .ic{width:22px;height:22px;background:rgba(255,255,255,.22);border-radius:50%;padding:4px;flex:none}
.mini{display:grid;gap:12px;counter-reset:s}
.mini .st{display:flex;gap:14px;align-items:flex-start;background:#fff;border:1px solid var(--line);border-radius:16px;padding:18px 20px}
.mini .st:before{counter-increment:s;content:counter(s);flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--orange);color:#fff;font-weight:800}
.mini h3{font-size:17.5px}.mini p{margin:4px 0 0;font-size:15px}
/* footer */
footer{padding:64px 0 30px;font-size:15px;background:#fff;border-top:1px solid var(--line)}
.fgrid{display:grid;grid-template-columns:1.3fr repeat(4,1fr);gap:28px}
@media(max-width:900px){.fgrid{grid-template-columns:1fr 1fr}}@media(max-width:520px){.fgrid{grid-template-columns:1fr}}
footer h4{font-size:16px;margin-bottom:14px}
footer ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}
footer a{color:var(--text);text-decoration:none}footer a:hover{color:var(--blue2)}
.legal{margin-top:44px;padding-top:20px;border-top:1px solid var(--line);font-size:13.5px;color:var(--mut);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
.bookbox{max-width:780px;margin:0 auto;background:#fff;border:1px solid var(--line);border-radius:20px;padding:32px;min-height:420px;display:grid;place-items:center;text-align:center;box-shadow:0 24px 50px -30px rgba(10,21,81,.4)}
.bookbox.cal{display:block;padding:12px;max-width:980px;min-height:640px}.bookbox.cal iframe{display:block;width:100%;min-height:620px}
/* thank you */
.ty-steps{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;max-width:1000px;margin:0 auto}
.ty-step{border-radius:20px;padding:26px;color:#fff}.ty-step .n{display:inline-grid;place-items:center;width:38px;height:38px;border-radius:50%;background:rgba(255,255,255,.22);font-weight:800;margin-bottom:14px}
.ty-step h3{margin:0 0 6px;font-size:19px;color:#fff}.ty-step p{margin:0;opacity:.92;line-height:1.55}
.ty-check{width:74px;height:74px;border-radius:50%;background:#22B455;color:#fff;display:grid;place-items:center;box-shadow:0 0 0 10px rgba(34,180,85,.15);animation:pop .6s both;margin-bottom:18px}.ty-check svg{width:38px;height:38px;stroke-width:3}
@media (max-width:800px){.ty-steps{grid-template-columns:1fr}.ty-check{margin:0 auto 18px}}
.fcontact{list-style:none;margin:16px 0 0;padding:0;display:grid;gap:8px}.fcontact a{display:inline-flex;align-items:center;gap:8px;font-weight:600;color:var(--navy)}.fcontact svg{width:17px;height:17px;color:var(--blue2)}
.reach{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin-top:18px}.reach .btn{border:1px solid var(--line)}.reach svg{width:18px;height:18px;color:var(--blue2)}
/* reviews */
.revs{padding:80px 0;background:var(--lav);overflow:hidden}
.revs .head{text-align:center}.revs .score{display:inline-flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:4px 10px;margin-top:12px;font-weight:700;color:var(--navy)}
.stars{color:#FFB629;letter-spacing:2px;font-size:18px}
.marquee{margin-top:34px;-webkit-mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);mask:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
.rtrack{display:flex;gap:22px;width:max-content;animation:slide 70s linear infinite;align-items:flex-start}
.marquee:hover .rtrack,.marquee:focus-within .rtrack{animation-play-state:paused}
@keyframes slide{to{transform:translateX(calc(-50% - 11px))}}
.rev{width:380px;background:#fff;border:1px solid var(--line);border-radius:20px;padding:24px;box-shadow:0 18px 40px -30px rgba(10,21,81,.45);margin:0}
.rev blockquote{margin:12px 0 16px;color:var(--text);line-height:1.6;font-size:15.5px}
.rev figcaption{border-top:1px solid var(--line);padding-top:14px;font-size:13.5px;color:var(--mut)}.rev figcaption b{display:block;color:var(--navy);font-size:14.5px;margin-bottom:3px}
.rev .src{display:inline-flex;align-items:center;gap:6px;margin-top:8px;font-weight:700;color:#14A800;font-size:12.5px}
@media (max-width:640px){.rev{width:300px}.rtrack{animation-duration:55s}}
@media (prefers-reduced-motion:reduce){.rtrack{animation:none}.marquee{overflow-x:auto}}
/* inside GHL */
.gfeat{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px}
.gf{background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px;box-shadow:0 16px 36px -30px rgba(10,21,81,.45)}
.gf h3{margin:0 0 8px;font-size:18px;color:var(--navy)}.gf p{margin:10px 0 0;line-height:1.6}
.gf .path{display:inline-block;font-size:12.5px;font-weight:600;color:var(--blue2);background:#E6F2FF;border-radius:8px;padding:4px 9px;line-height:1.4}
.gdocs{margin-top:34px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:24px 26px}
.gdocs h3{margin:0 0 4px;font-size:18px;color:var(--navy)}.gdocs>p{margin:0 0 14px;font-size:14.5px}
.gdocs ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:10px 24px}
.gdocs a{display:flex;gap:8px;align-items:flex-start;color:var(--navy);font-weight:600;font-size:15px;text-decoration:none}.gdocs a:hover{color:var(--blue2)}
.gdocs svg{flex:none;width:16px;height:16px;margin-top:3px;color:var(--blue2)}
.legaltext{max-width:780px}.legaltext h2{font-size:24px;margin:34px 0 10px;color:var(--navy)}.legaltext p{line-height:1.7;margin:0 0 12px}
/* guides */
.gcard{display:flex;gap:22px;align-items:center;margin-top:34px;background:var(--navy);color:#fff;border-radius:22px;padding:28px 30px;text-decoration:none;transition:transform .2s}
.gcard:hover{transform:translateY(-3px)}.gcard .gico{flex:none;width:58px;height:58px;border-radius:16px;background:#FF6100;display:grid;place-items:center}.gcard .gico svg{width:28px;height:28px;color:#fff}
.gcard small{font-weight:700;color:#FFB629;letter-spacing:.04em;text-transform:uppercase;font-size:12px}.gcard h3{margin:4px 0 4px;color:#fff;font-size:20px}.gcard p{margin:0;opacity:.85;color:#fff}
.gcard .go{margin-left:auto;flex:none;font-weight:700;display:flex;gap:8px;align-items:center;white-space:nowrap}.gcard .go svg{width:18px;height:18px}
.glist{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:22px}
.gitem{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:20px;padding:26px;text-decoration:none;color:var(--text);box-shadow:0 18px 40px -32px rgba(10,21,81,.5);transition:transform .2s,box-shadow .2s}
.gitem:hover{transform:translateY(-4px);box-shadow:0 26px 50px -30px rgba(10,21,81,.55)}
.gitem .tag{align-self:flex-start;font-size:12.5px;font-weight:700;color:var(--blue2);background:#E6F2FF;border-radius:99px;padding:4px 11px}
.gitem h2{font-size:20px;line-height:1.3;margin:14px 0 8px;color:var(--navy)}.gitem p{margin:0 0 16px;line-height:1.6}.gitem .meta{margin-top:auto;font-size:13.5px;color:var(--mut);font-weight:600}
.article{max-width:760px}.article h2{font-size:27px;margin:42px 0 12px;color:var(--navy);line-height:1.25}.article h3{font-size:20px;margin:28px 0 8px;color:var(--navy)}
.article>p,.article li{font-size:17.5px;line-height:1.75}.article ul,.article ol{padding-left:22px;margin:0 0 18px}.article li{margin-bottom:8px}.article ul a{color:var(--blue2);font-weight:600}
.article .tip{background:#FFF6E5;border-left:4px solid #FFB629;border-radius:0 14px 14px 0;padding:16px 20px;margin:20px 0;line-height:1.7}.article .tip b{color:var(--navy)}
.article .acta{background:var(--lav);border-radius:20px;padding:26px 28px;margin:34px 0;display:flex;gap:20px;align-items:center;flex-wrap:wrap}.article .acta p{margin:0;flex:1 1 280px;font-weight:600;color:var(--navy);line-height:1.6}
.byline{display:flex;gap:18px;flex-wrap:wrap;color:var(--mut);font-weight:600;font-size:14.5px;margin-top:14px}
@media (max-width:700px){.gcard{flex-direction:column;align-items:flex-start}.gcard .go{margin-left:0}.byline{justify-content:center}}
.fsocial{display:flex;gap:10px;margin-top:16px}.fsocial a{width:40px;height:40px;border-radius:50%;background:#fff;border:1px solid var(--line);display:grid;place-items:center;color:var(--navy);transition:.2s}.fsocial a:hover{background:var(--navy);color:#fff}.fsocial svg{width:18px;height:18px}
/* showcase */
.show-top{display:flex;justify-content:space-between;align-items:end;gap:18px;flex-wrap:wrap;margin-bottom:26px}.show-top .head{margin:0;text-align:left}
.arrows{display:flex;gap:10px}.arrows button{width:46px;height:46px;border-radius:50%;border:1px solid var(--line);background:#fff;color:var(--navy);cursor:pointer;display:grid;place-items:center;transition:.2s}.arrows button:hover{background:var(--navy);color:#fff}.arrows svg{width:20px;height:20px}
.arrows .prev svg{transform:rotate(180deg)}
.reel{display:flex;gap:22px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 4px 26px;scrollbar-width:none}.reel::-webkit-scrollbar{display:none}
.shot{flex:0 0 340px;scroll-snap-align:start;margin:0;cursor:pointer;-webkit-tap-highlight-color:transparent}
.shot .bar{display:flex;align-items:center;gap:6px;padding:10px 14px;background:#fff;border:1px solid var(--line);border-bottom:0;border-radius:16px 16px 0 0}
.shot .bar i{width:9px;height:9px;border-radius:50%;background:#FF5F57}.shot .bar i:nth-child(2){background:#FEBC2E}.shot .bar i:nth-child(3){background:#28C840}
.shot .bar b{margin-left:auto;font-size:11.5px;font-weight:700;color:var(--blue2);background:var(--lav);padding:3px 9px;border-radius:99px}
.shot .view{position:relative;height:440px;overflow:hidden;border:1px solid var(--line);border-radius:0 0 16px 16px;background:#f4f5fb;box-shadow:0 24px 44px -28px rgba(10,21,81,.45)}
.shot .view img{display:block;width:100%;height:auto;transform:translateY(0);transition:transform 1.2s cubic-bezier(.4,0,.2,1)}
.shot:hover .view img,.shot.play .view img{transform:translateY(calc(-100% + 440px));transition-duration:var(--d,8s);transition-timing-function:linear}
.shot .hint{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);background:rgba(10,21,81,.82);color:#fff;font-size:12.5px;font-weight:600;padding:7px 13px;border-radius:99px;transition:opacity .3s;pointer-events:none;white-space:nowrap}
.shot:hover .hint,.shot.play .hint{opacity:0}
.shot figcaption{margin-top:14px;font-weight:700;color:var(--navy);font-size:16.5px}
@media (max-width:640px){.shot{flex-basis:82%}.shot .view{height:400px}.shot:hover .view img,.shot.play .view img{transform:translateY(calc(-100% + 400px))}}
@media (prefers-reduced-motion:reduce){.shot .view img{transition:none!important}}
"""

SOLID = {'build': '#1E7BFF', 'ai': '#E5329E', 'agency': '#7B2FF2', 'deliver': '#F59E0B', 'connect': '#22B455', 'support': '#FF6100', 'grow': '#E5266B'}

from work import WORK
def showcase(title='<span class="hand">Showcase</span> Funnels built to turn clicks into booked calls', sub='Real pages we built. Hover or tap one to scroll through it.', cls='cream'):
    items = ''
    for i, (slug, t, tag, w, h) in enumerate(WORK):
        dist = h * 340 / w - 440
        d = max(5, round(dist / 260, 1))
        items += (f'<figure class="shot" style="--d:{d}s"><div class="bar"><i></i><i></i><i></i><b>{E(tag)}</b></div>'
                  f'<div class="view"><img src="/assets/work/{slug}.webp" alt="{E(t)} built by GHL Architects" width="{w}" height="{h}" loading="lazy" decoding="async">'
                  f'<span class="hint">Hover or tap to scroll</span></div><figcaption>{E(t)}</figcaption></figure>')
    return (f'<section class="{cls}" id="showcase"><div class="wrap reel-wrap"><div class="show-top"><div class="head rv"><h2>{title}</h2><p>{sub}</p></div>'
            f'<div class="arrows"><button class="prev" aria-label="Previous">{ic("arrow")}</button><button class="next" aria-label="Next">{ic("arrow")}</button></div></div>'
            f'<div class="reel">{items}</div></div></section>')

VA_CMP = ('<section class="lav" id="setup-vs-support"><div class="wrap"><div class="head rv"><h2>One-time setup or ongoing monthly support?</h2>'
          '<p>Two different ways to work with us. Pick the one that fits where your account is today.</p></div><div class="vcmp">'
          '<div class="vc rv"><span class="vt" style="background:#1E7BFF">One-time project</span><h3>Build it once, hand it over</h3><ul>'
          '<li>A fixed scope agreed before we start</li><li>One build: a sub-account, funnel, workflow set or SaaS setup</li><li>Tested end to end, then handed over with a walkthrough</li><li>Best when you know exactly what you need built</li></ul>'
          '<a class="btn btn--ghost" href="/services/">See one-time services</a></div>'
          '<div class="vc vc--on rv"><span class="vt" style="background:#FF6100">Monthly GHL VA</span><h3>Your own GoHighLevel specialist</h3><ul>'
          '<li>The same specialist every month, who learns your account</li><li>Send tasks as they come up: fixes, updates, new builds</li><li>Client onboarding and new sub-accounts for agencies</li><li>A monthly summary of everything done</li></ul>'
          '<a class="btn btn--orange" href="/book/">Talk about monthly support</a></div></div></div></section>')

NEWF = [('AI Studio', 'spark', '#7B2FF2', 'Build pages and simple sites from a prompt, with forms and calendars that book.'),
        ('Creator Studio', 'image', '#E5329E', 'Social posts, ads, flyers and short videos from a single prompt.'),
        ('Content AI', 'pen', '#FF6100', 'Social posts and SEO blogs written in your Brand Voice.'),
        ('Client App Builder', 'phone', '#00A86B', 'Branded member portals and Android apps, built by describing them.')]
def new_features():
    NG = {'Meeting Room': 'meeting-room', 'AI Studio': 'ai-studio', 'Creator Studio': 'creator-studio', 'Content AI': 'content-ai', 'Client App Builder': 'client-app-builder'}
    cards = ''.join(f'<a class="nf rv" href="/guides/how-to-use-gohighlevel-{NG[t]}/"><span class="nfi" style="background:{c}">{ic(i) if i in I else ic("spark")}</span><h3>{E(t)}</h3><p>{E(d)}</p></a>' for t, i, c, d in NEWF)
    return (f'<section class="lav" id="new-features"><div class="wrap"><div class="head rv"><span class="eyebrow">{ic("spark")}New in GoHighLevel</span>'
            f'<h2 style="margin-top:10px">How to use GoHighLevel&#39;s new AI tools</h2><p>Step-by-step guides for each one, checked against HighLevel&#39;s own help center.</p></div>'
            f'<div class="nfg">{cards}</div>'
            f'<div class="cta-row" style="justify-content:center;margin-top:26px"><a class="btn btn--orange" href="/services/gohighlevel-vibe-coding/">Want an app built? See vibe coding</a>'
            f'<a class="btn btn--ghost" href="/guides/">All guides</a></div></div></section>')

PAINS = [('clock', 'Leads go cold', 'New leads wait hours for a reply. By then they\'ve booked someone else.'),
         ('workflow', 'Nobody knows how it works', 'Workflows built by different people over time. Nobody is sure what fires when.'),
         ('alert', 'Things break quietly', 'Texts fail, emails land in spam, a form stops saving. You find out weeks later.'),
         ('team', 'Too much done by hand', 'Your team copies data, sends reminders and chases invoices manually.')]
WINS = [('Every lead answered in seconds', 'Calls, forms, chats and DMs get an instant reply, day or night.'),
        ('Follow-up that never forgets', 'Bookings, reminders and nurture run on their own, exactly as planned.'),
        ('One clear view of the business', 'Every contact, deal and conversation in one place, with pipelines you can trust.'),
        ('Your team back on real work', 'The system does the repetitive work, so people focus on clients and sales.')]
def problem_section():
    cards = ''.join(f'<div class="pain rv"><span class="pi">{ic(i) if i in I else ic("x")}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, t, d in PAINS)
    return (f'<section id="sound-familiar"><div class="wrap"><div class="head rv"><span class="eyebrow">{ic("search")}Sound familiar?</span>'
            f'<h2 style="margin-top:10px">Your GoHighLevel should be making money,<br>not giving you headaches.</h2>'
            f'<p>Most accounts we see have the same problems. None of them are your fault, and all of them can be fixed.</p></div>'
            f'<div class="pfam">{cards}</div>'
            f'<p class="stakes rv">Every week it stays this way, you pay for leads you never follow up, and your team spends hours on work the system should do.</p>'
            f'<figure class="proofq rv"><blockquote>&ldquo;Within a short amount of time, he pointed out what wasn&#39;t working and set up a smooth, reliable system that now works flawlessly.&rdquo;</blockquote>'
            f'<figcaption><span class="pq-stars">★★★★★</span> Client review on Upwork · <a href="/case-studies/gohighlevel-cold-calling-system/">Read the case study</a></figcaption></figure>'
            f'<div class="cta-row" style="justify-content:center"><a class="btn btn--ghost" href="#demo">See what we build instead {ic("arrow")}</a></div></div></section>')
def success_section():
    items = ''.join(f'<div class="win rv"><span class="wi">{ic("check")}</span><div><h3>{E(t)}</h3><p>{E(d)}</p></div></div>' for t, d in WINS)
    return (f'<section class="lav" id="after"><div class="wrap"><div class="head rv"><span class="eyebrow">{ic("star")}After we build it</span>'
            f'<h2 style="margin-top:10px">What changes when your system is built right</h2></div><div class="wins">{items}</div>'
            f'<div class="cta-row" style="justify-content:center;margin-top:26px"><a class="btn btn--orange" href="{BOOK}">Book a free consultation {ic("arrow")}</a></div></div></section>')

def chat_demo():
    tabs = ''.join(f'<button class="cd-tab{" on" if i == 0 else ""}" type="button" role="tab" aria-selected="{"true" if i == 0 else "false"}">{t}</button>' for i, t in enumerate(['Website chat', 'Instagram DM', 'SMS']))
    return (f'<div class="cdemo" aria-label="Example AI chat conversation"><div class="cd-card">'
            f'<div class="cd-head"><span class="cd-av"><img src="/assets/cat-ai.webp" alt="" loading="lazy" decoding="async"></span>'
            f'<span class="cd-who"><b>AI Assistant</b><small><i></i>Online · replies instantly</small></span>'
            f'<span class="cd-tag" hidden></span><button class="cd-replay" style="margin-left:auto" type="button" aria-label="Replay conversation">↻</button></div>'
            f'<div class="cd-tabs" role="tablist">{tabs}</div>'
            f'<div class="cd-msgs" aria-live="off"></div>'
            f'<div class="cd-foot"><span class="cd-in">Type a message…</span><span class="cd-send">{ic("arrow")}</span></div></div>'
            f'<p class="cd-note">Example conversations. Every agent is trained on your business.</p></div>'
            f'<script src="/assets/chat-demo.js" defer></script>')

def automations(start='Lead follow-up', title='<span class="hand">Live</span> Follow-up that runs while you sleep', sub='Pick an automation and watch every step fire, from new lead to booked and paid.', cls='lav'):
    return (f'<section class="{cls}" id="automations"><div class="wrap"><div class="head rv"><h2>{title}</h2><p>{sub}</p></div>'
            f'<div id="automation-canvas" data-start="{start}"></div></div></section><script src="/assets/automation-canvas.js" defer></script>')

from ghl_kb import GHL
from seo import SEO
def inside_ghl(s):
    g = GHL.get(s['slug'])
    if not g: return ''
    feats = ''.join(f'<div class="gf rv"><h3>{E(a)}</h3><span class="path">{E(b)}</span><p>{E(c)}</p></div>' for a, b, c in g['feat'])
    return (f'<section class="cream" id="inside-ghl"><div class="wrap"><div class="head rv"><h2><span class="hand" style="color:var(--blue2)">Inside</span> GoHighLevel: exactly what we set up</h2>'
            f'<p>Every part of {E(s["name"])} is built with HighLevel\'s own features, so you can find and manage it in your account.</p></div>'
            f'<div class="gfeat">{feats}</div>{guide_card(s["slug"])}{cs_card(s["slug"])}</div></section>')

def crumbs_ld(s):
    u = f'{DOMAIN}/services/{s["slug"]}/'
    data = [{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
              {"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},
              {"@type":"ListItem","position":2,"name":"Services","item":DOMAIN+"/services/"},
              {"@type":"ListItem","position":3,"name":s["name"],"item":u}]},
            {"@context":"https://schema.org","@type":"Service","name":s["name"],"serviceType":s["name"],"description":s["short"],"url":u,
             "provider":{"@type":"Organization","name":"GHL Architects","url":DOMAIN},"areaServed":"Worldwide"}]
    return ''.join('<script type="application/ld+json">' + json.dumps(d) + '</script>' for d in data)

from guides import GUIDES, UPDATED as G_UPD, UPDATED_D as G_UPD_D
from hire import HIRE
G_BY_SERVICE = {}
for _g in GUIDES: G_BY_SERVICE.setdefault(_g['service'], []).append(_g)
def guide_card(slug):
    return ''.join(
        (f'<a class="gcard rv" href="/guides/{g["slug"]}/" style="margin-top:16px"><span class="gico" style="background:{GCOL.get(g["service"], "#FF6100")}">{ic(GICON_ALL.get(g["service"], "book"))}</span><span><small>Free guide · {g["mins"]} min read</small>'
         f'<h3>{E(g["title"])}</h3><p>{E(g["short"])}</p></span><span class="go">Read the guide {ic("arrow")}</span></a>') for g in G_BY_SERVICE.get(slug, []))
def cs_card(slug):
    from casestudies import CASES
    c = next((c for c in CASES if c['service'] == slug), None)
    if not c: return ''
    return (f'<a class="gcard rv" href="/case-studies/{c["slug"]}/" style="margin-top:16px"><span class="gico" style="background:#14A800">{ic("star")}</span><span><small>Case study · {E(c["when"])}</small>'
            f'<h3>{E(c["title"])}</h3><p>{E(c["short"])}</p></span><span class="go">Read the case study {ic("arrow")}</span></a>')
def guide_body(g, svc):
    out = ''
    for kind, val in g['body']:
        if kind == 'p': out += f'<p>{E(val)}</p>'
        elif kind in ('h2', 'h3'): out += f'<{kind}>{E(val)}</{kind}>'
        elif kind == 'ul': out += '<ul>' + ''.join(f'<li>{E(x)}</li>' for x in val) + '</ul>'
        elif kind == 'ol': out += '<ol>' + ''.join(f'<li>{E(x)}</li>' for x in val) + '</ol>'
        elif kind == 'tip': out += f'<div class="tip"><b>Tip:</b> {E(val)}</div>'
        elif kind == 'cta': out += (f'<div class="acta"><p>Rather have it done for you? Our {E(svc["name"])} service sets this up inside your account and tests it before handover.</p>'
                                     f'<a class="btn btn--orange" href="/services/{svc["slug"]}/">See our {E(svc.get("anchor") or svc["name"] + " service")} {ic("arrow")}</a></div>')
    return out
KB_URL = 'https://help.gohighlevel.com/support/solutions/articles/'
def kb_refs(g):
    out = []
    for k in g.get('kb') or []:
        aid, _, t = k.partition(' ')
        if aid.isdigit(): out.append((KB_URL + aid, t.strip() or 'HighLevel Help Center article'))
        elif aid.startswith('https://'): out.append((aid, t.strip() or aid))
    return out
def kb_html(g):
    r = kb_refs(g)
    if not r: return ''
    return '<h2>Sources</h2><p>Checked against HighLevel’s help center and official pages:</p><ul>' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{E(t[:1].upper() + t[1:])}</a></li>' for u, t in r) + '</ul>'
def deep_html(s):
    if not s.get('deep'): return ''
    inner = ''.join(f'<h2>{E(t)}</h2>' + guide_body({'body': blocks}, None) for t, blocks in s['deep'])
    return f'<section style="padding-top:20px"><div class="wrap" style="display:block"><article class="article">{inner}</article></div></section>'
def related_html(g):
    by = {x['slug']: x for x in GUIDES}
    rel = [by[s] for s in g.get('related', []) if s in by and s != g['slug']]
    if not rel: return ''
    return '<h2>Related guides</h2><ul>' + ''.join(f'<li><a href="/guides/{x["slug"]}/">{E(x["title"])}</a></li>' for x in rel) + '</ul>'
def guide_ld(g, url):
    d = [{"@context":"https://schema.org","@type":"Article","headline":g["title"],"description":g["desc"],"datePublished":g["date"],"dateModified":g["date"],
          **({"citation":[{"@type":"CreativeWork","name":t,"url":u} for u, t in kb_refs(g)]} if kb_refs(g) else {}),
          "author":{"@type":"Organization","name":"GHL Architects","url":DOMAIN},"publisher":{"@type":"Organization","name":"GHL Architects","logo":{"@type":"ImageObject","url":DOMAIN+"/assets/icon-512.png"}},
          "mainEntityOfPage":url},
         {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+"/"},
          {"@type":"ListItem","position":2,"name":"Guides","item":DOMAIN+"/guides/"},{"@type":"ListItem","position":3,"name":g["title"],"item":url}]}]
    return ''.join('<script type="application/ld+json">' + json.dumps(x) + '</script>' for x in d)

JS = r"""<script>{
document.querySelectorAll('.track').forEach(t=>{t.innerHTML+=t.innerHTML.replace(/<span class="tool">/g,'<span class="tool" aria-hidden="true">')});
document.querySelectorAll('.btrack').forEach(t=>{const one=t.innerHTML,hid=one.replace(/<img /g,'<img aria-hidden="true" ');const w=t.scrollWidth||1;const k=Math.max(1,Math.ceil(Math.max(screen.width,innerWidth)*1.1/w));let h=one;for(let i=1;i<k;i++)h+=hid;t.innerHTML=h+h.replace(/<img (?!aria)/g,'<img aria-hidden="true" ');t.style.animationDuration=(40*k)+'s'});
document.querySelectorAll('.rtrack').forEach(t=>{const c=document.createElement('div');c.style.display='contents';c.setAttribute('aria-hidden','true');c.innerHTML=t.innerHTML;c.querySelectorAll('a,button').forEach(x=>x.tabIndex=-1);t.appendChild(c)});
document.querySelectorAll('.gcat').forEach(b=>{const sw=()=>{const m=b.closest('.mega');m.querySelectorAll('.gcat').forEach(x=>x.classList.toggle('on',x===b));m.querySelectorAll('.gpane').forEach(p=>p.classList.toggle('on',p.dataset.pane===b.dataset.pane))};b.addEventListener('mouseenter',sw);b.addEventListener('click',sw);b.addEventListener('focus',sw)});
{const top=document.querySelector('.top'),dds=[...document.querySelectorAll('[data-dd]')],bg=document.querySelector('.burger');
const wide=()=>matchMedia('(min-width:981px)').matches;let t;
const close=(x)=>dds.forEach(d=>{if(d!==x){d.classList.remove('open');d.querySelector('.ddb').setAttribute('aria-expanded','false')}});
const open=(d,on)=>{close(d);d.classList.toggle('open',on);d.querySelector('.ddb').setAttribute('aria-expanded',on)};
dds.forEach(d=>{const b=d.querySelector('.ddb');
 b.addEventListener('click',()=>{if(wide()&&matchMedia('(hover:hover)').matches){clearTimeout(t);open(d,true)}else open(d,!d.classList.contains('open'))});
 d.addEventListener('mouseenter',()=>{if(wide()&&matchMedia('(hover:hover)').matches){clearTimeout(t);open(d,true)}});
 d.addEventListener('mouseleave',()=>{if(wide()&&matchMedia('(hover:hover)').matches){t=setTimeout(()=>open(d,false),180)}});});
document.addEventListener('keydown',e=>{if(e.key==='Escape'){close();top.classList.remove('menu-open');bg&&bg.setAttribute('aria-expanded','false')}});
document.addEventListener('click',e=>{if(!top.contains(e.target)){close();top.classList.remove('menu-open');bg&&bg.setAttribute('aria-expanded','false')}});
bg&&bg.addEventListener('click',()=>{const on=!top.classList.contains('menu-open');top.classList.toggle('menu-open',on);bg.setAttribute('aria-expanded',on);if(!on)close()});}
const canHover=matchMedia('(hover:hover)').matches;document.querySelectorAll('.shot').forEach(f=>f.addEventListener('click',()=>{if(canHover)return;const on=!f.classList.contains('play');document.querySelectorAll('.shot.play').forEach(x=>x.classList.remove('play'));f.classList.toggle('play',on)}));
document.querySelectorAll('.reel-wrap').forEach(w=>{const r=w.querySelector('.reel');w.querySelectorAll('.arrows button').forEach(b=>b.addEventListener('click',()=>r.scrollBy({left:(b.classList.contains('prev')?-1:1)*(r.querySelector('.shot').offsetWidth+22),behavior:'smooth'})))});
const h=document.querySelector('.top');const onS=()=>h.classList.toggle('scrolled',scrollY>8);addEventListener('scroll',onS,{passive:true});onS();
const io=new IntersectionObserver(es=>{for(const e of es){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}},{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.rv').forEach((el,i)=>{const sib=el.parentElement?[...el.parentElement.children].indexOf(el):0;el.style.transitionDelay=Math.min(sib,6)*70+'ms';io.observe(el)});
const tabs=document.querySelectorAll('.tab');tabs.forEach(t=>t.addEventListener('click',()=>{tabs.forEach(x=>x.setAttribute('aria-pressed',x===t));const c=t.dataset.cat;document.querySelectorAll('#explore .card').forEach(k=>{k.hidden=!(c==='all'||k.dataset.cat===c)})}));
}</script>"""

MT_BG = ['linear-gradient(135deg,#FF8A3D,#FF6100)','linear-gradient(135deg,#3FB2FF,#0075E3)','linear-gradient(135deg,#A46BFF,#6C2BD9)',
         'linear-gradient(135deg,#8FD14F,#4F9A12)','linear-gradient(135deg,#FF7AB8,#E5329E)','linear-gradient(135deg,#3A4A9C,#0A1551)','linear-gradient(135deg,#FFD15C,#F2A900)']
CHEV_R = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" class="chr"><path d="M9 6l6 6-6 6"/></svg>'
CHEV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
def _mega_nav():
    from guides import GUIDES as _G
    def _si(x):
        return (f'<a class="si" href="/services/{x["slug"]}/"><span class="sic" style="background:{SOLID[x["cat"]]}">{ic(x["icon"])}</span>'
                f'<span><b>{E(x["name"])}</b><span>{E(x["short"])}</span></span></a>')
    svc = (f'<p class="msub">Build &amp; automate in HighLevel</p><div class="sgrid">{"".join(_si(x) for x in S if x["cat"] != "grow")}</div>'
           f'<p class="msub msub2">Marketing &amp; growth</p><div class="sgrid">{"".join(_si(x) for x in S if x["cat"] == "grow")}</div>')
    gd = ''.join(f'<a class="mi" href="/guides/{g["slug"]}/"><span class="mt" style="background:{MT_BG[(i + 3) % len(MT_BG)]}"><img src="/assets/{CAT_BY_SLUG.get(g["service"], "cat-design")}.webp" alt="" loading="lazy" decoding="async"></span>'
                 f'<span><b>{E(g.get("nav", g["title"]))}</b><span>{E(g["short"])}</span></span></a>' for i, g in enumerate(_G))
    def dd(key, label, head, allurl, alltxt, items, cls=''):
        return (f'<div class="dd" data-dd><button class="ddb" type="button" aria-expanded="false" aria-controls="mm-{key}">{label}{CHEV}</button>'
                f'<div class="mega" id="mm-{key}"><div class="wrap"><div class="mh"><b>{head}</b><a href="{allurl}">{alltxt} {ic("arrow")}</a></div><div class="mgrid {cls}">{items}</div></div></div></div>')
    GICON = {'gohighlevel-sub-account-setup': ('settings', 'Sub-account setup'), 'workflow-automation': ('workflow', 'Workflows'),
             'funnels-landing-pages': ('funnel', 'Funnels'), 'ai-voice-agents': ('phone', 'AI voice agents'),
             'conversation-ai-chatbots': ('chat', 'Conversation AI'), 'saas-mode-setup': ('cloud', 'SaaS Mode'), 'dedicated-ghl-va': ('team', 'Team & VA'), 'gohighlevel-a2p-registration': ('shield', 'A2P & SMS'), 'gohighlevel-vibe-coding': ('spark', 'New AI tools')}
    SVCN = {x['slug']: x for x in S}
    def gitem(g):
        icn = GICON_ALL.get(g['service'], 'book')
        return (f'<a class="gi" href="/guides/{g["slug"]}/"><span class="gic" style="background:{GCOL.get(g["service"], "#0075E3")}">{ic(icn)}</span><span><b>{E(g.get("nav", g["title"]))}</b>'
                f'<span>{E(g["short"])}</span></span></a>')
    _seen = set(); _FEAT = _G[:6] + [g for g in _G[6:] if g['service'].startswith('gohighlevel-') and SVCN.get(g['service'], {}).get('cat') == 'grow' and not (g['service'] in _seen or _seen.add(g['service']))]
    side = '<button class="gcat on" type="button" data-pane="feat">Featured guides' + CHEV_R + '</button>'
    panes = f'<div class="gpane on" data-pane="feat"><div class="mh"><b>Featured guides</b><a href="/guides/">See all {ic("arrow")}</a></div><div class="ggrid">{"".join(gitem(g) for g in _FEAT)}</div></div>'
    PANES = [(k, v[0], v[1], [k]) for k, v in GICON.items()] + [
        ('grow-msg', 'mail', 'SMS & email marketing', ['gohighlevel-sms-marketing', 'gohighlevel-email-marketing']),
        ('grow-seo', 'trend', 'SEO', ['gohighlevel-seo-services']),
        ('grow-ads', 'target', 'Meta & TikTok ads', ['gohighlevel-facebook-ads', 'gohighlevel-tiktok-ads']),
        ('grow-social', 'share', 'Social, video & design', ['gohighlevel-social-media-management', 'gohighlevel-video-editing', 'gohighlevel-graphic-design'])]
    for key, icn, label, slugs in PANES:
        gs = [g for g in _G if g['service'] in slugs]
        if not gs or not all(x in SVCN for x in slugs): continue
        side += f'<button class="gcat" type="button" data-pane="{key}">{E(label)}{CHEV_R}</button>'
        done = ''.join(f'<a class="gi gsvc" href="/services/{x}/"><span class="gic" style="background:#FF6100">{ic("rocket")}</span><span><b>Done for you: {E(SVCN[x]["name"])}</b><span>{E(SVCN[x]["short"])}</span></span></a>' for x in slugs)
        panes += (f'<div class="gpane" data-pane="{key}"><div class="mh"><b>{E(label)} guides</b><a href="/guides/">All guides {ic("arrow")}</a></div>'
                  f'<div class="ggrid">{"".join(gitem(g) for g in gs)}{done}</div></div>')
    side += f'<a class="gall" href="/guides/">See all guides {ic("arrow")}</a>'
    strip = (f'<div class="gstrip"><b>Popular topics</b>' + ''.join(f'<a href="/guides/{g["slug"]}/">{E(t)}</a>' for t, g in
             zip(['A2P & SMS setup', 'Workflow fixes', 'Funnel checkout', 'Voice AI', 'SaaS Mode'], [_G[0], _G[1], _G[2], _G[3], _G[5]]))
             + f'<a class="gcta" href="{BOOK}">Rather have it done for you? Book a free call {ic("arrow")}</a></div>')
    guides_dd = (f'<div class="dd" data-dd><button class="ddb" type="button" aria-expanded="false" aria-controls="mm-guides">Guides{CHEV}</button>'
                 f'<div class="mega mega-g" id="mm-guides"><div class="gwrap"><div class="gside"><b class="gbrowse">Browse</b>{side}</div>'
                 f'<div class="gmain">{panes}{strip}</div></div></div></div>')
    return (dd('services', 'Services', 'Services', '/services/', 'See all services', svc, 'mg-s')
            + guides_dd
            + '<a href="/#demo">What we build</a><a href="/about/">About</a><span class="nsep" aria-hidden="true"></span>')

GCOL = {'gohighlevel-sub-account-setup': '#0075E3', 'workflow-automation': '#7B4DFF', 'funnels-landing-pages': '#FF6100',
        'ai-voice-agents': '#E5266B', 'conversation-ai-chatbots': '#00A86B', 'saas-mode-setup': '#0AA3C2', 'dedicated-ghl-va': '#F2A100', 'gohighlevel-a2p-registration': '#4C6EF5', 'gohighlevel-vibe-coding': '#C2255C',
        'gohighlevel-sms-marketing': '#12B886', 'gohighlevel-email-marketing': '#1C7ED6', 'gohighlevel-seo-services': '#2F9E44', 'gohighlevel-social-media-management': '#AE3EC9',
        'gohighlevel-facebook-ads': '#1877F2', 'gohighlevel-tiktok-ads': '#111827', 'gohighlevel-video-editing': '#E8590C', 'gohighlevel-graphic-design': '#D6336C'}
GICON_ALL = {'gohighlevel-sub-account-setup': 'settings', 'workflow-automation': 'workflow', 'funnels-landing-pages': 'funnel',
             'ai-voice-agents': 'phone', 'conversation-ai-chatbots': 'chat', 'saas-mode-setup': 'cloud', 'dedicated-ghl-va': 'team', 'gohighlevel-a2p-registration': 'shield', 'gohighlevel-vibe-coding': 'spark',
             'gohighlevel-sms-marketing': 'sms', 'gohighlevel-email-marketing': 'mail', 'gohighlevel-seo-services': 'trend', 'gohighlevel-social-media-management': 'share',
             'gohighlevel-facebook-ads': 'target', 'gohighlevel-tiktok-ads': 'music', 'gohighlevel-video-editing': 'video', 'gohighlevel-graphic-design': 'palette'}

OG_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', 'og')
def og_tags(path, title):
    k = 'home' if path == '/' else path.strip('/').replace('/', '-')
    if not os.path.exists(os.path.join(OG_DIR, k + '.jpg')): k = 'home'
    img = f'{DOMAIN}/assets/og/{k}.jpg'
    typ = 'article' if path.startswith('/guides/') and path != '/guides/' else 'website'
    return (f'<meta property="og:type" content="{typ}"><meta property="og:locale" content="en_US">'
            f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta property="og:image:alt" content="{E(title)}"><meta name="twitter:card" content="summary_large_image">'
            f'<meta name="twitter:title" content="{E(title)}"><meta name="twitter:image" content="{img}">')

def head(title, desc, path):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><script>window.dataLayer=window.dataLayer||[];(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','GTM-52HPH7PR');</script>
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{DOMAIN}{path}"><meta property="og:url" content="{DOMAIN}{path}"><meta property="og:site_name" content="GHL Architects">{og_tags(path, title)}<link rel="icon" href="/assets/favicon.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta name="twitter:description" content="{E(desc)}">
<script>document.documentElement.classList.add('js');try{{if(!sessionStorage.getItem('lg')){{document.documentElement.classList.add('lg-anim');sessionStorage.setItem('lg','1')}}}}catch(e){{document.documentElement.classList.add('lg-anim')}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&family=Caveat:wght@700&display=swap" rel="stylesheet">
<style>{CSS}</style>{'<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"Organization","name":"GHL Architects","url":DOMAIN,"logo":DOMAIN+"/assets/icon-512.png","email":EMAIL,"telephone":PHONE,"contactPoint":{"@type":"ContactPoint","telephone":PHONE,"email":EMAIL,"contactType":"customer service"},"sameAs":[u for _, u, _ in SOCIAL]}) + '</script>' if path=='/' else ''}</head><body><noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-52HPH7PR" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript><script>document.addEventListener('click',function(e){{var a=e.target.closest&&e.target.closest('a');if(!a)return;var h=a.getAttribute('href')||'',ev=null;if(h.indexOf('tel:')===0)ev='phone_click';else if(h.indexOf('mailto:')===0)ev='email_click';else{{try{{var u=new URL(a.href,location.href);if(u.hostname===location.hostname&&/^\\/book\\/?$/.test(u.pathname))ev='book_click';}}catch(x){{}}}}if(ev)dataLayer.push({{event:ev,link_url:a.href,link_text:(a.textContent||'').trim().slice(0,100),click_location:(a.closest('header')?'header':a.closest('footer')?'footer':'page')}});}},true);</script>
<header class="top"><div class="wrap">{LOGO}
<nav class="nav" id="nav" aria-label="Main">{_mega_nav()}</nav>
<div class="hright"><a class="btn btn--orange" href="{BOOK}"><span>Book a<span class="full"> consultation</span><span class="short"> call</span></span></a>
<button class="burger" type="button" aria-label="Open menu" aria-expanded="false" aria-controls="nav"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button></div></div></header>
"""

from reviews import REVIEWS
def reviews_html():
    cards = ''.join(f'<figure class="rev"><div class="stars" aria-label="5 out of 5 stars">★★★★★</div><blockquote>“{E(q)}”</blockquote>'
                    f'<figcaption><b>{E(t)}</b>{E(d)}<br><span class="src">Client review on Upwork</span></figcaption></figure>' for t, d, q in REVIEWS)
    return (f'<section class="revs" aria-label="Client reviews"><div class="wrap"><div class="head rv"><h2><span class="hand" style="color:var(--orange)">Reviews</span> What clients say</h2>'
            f'<div class="score"><span class="stars">★★★★★</span>Reviews from our Upwork clients</div></div></div>'
            f'<div class="marquee"><div class="rtrack">{cards}</div></div></section>')

BADGES = [('certified-admin', 'HighLevel Certified Admin'), ('ai-voice', 'HighLevel AI Voice skills badge'), ('ai-employee', 'HighLevel AI Employee skills badge'),
          ('funnel-builder', 'HighLevel Funnel Builder skills badge'), ('a2p', 'HighLevel A2P skills badge'), ('whatsapp', 'HighLevel WhatsApp skills badge'),
          ('ai-tech-stack', 'HighLevel AI Tech Stack skills badge'), ('local-hero', 'HighLevel Local Hero skills badge')]
def badges_html():
    items = ''.join(f'<img src="/assets/badges/{f}.webp" alt="{E(a)}" title="{E(a)}" width="100" height="110" loading="lazy" decoding="async">' for f, a in BADGES)
    return (f'<section class="badges" aria-label="HighLevel certifications and skills badges"><div class="wrap"><p><b>HighLevel Certified Admin</b> with official HighLevel skills badges</p></div>'
            f'<div class="brow"><div class="btrack">{items}</div></div></section>')

def footer(revs=True):
    def lst(keys): return ''.join(f'<li><a href="/services/{s["slug"]}/">{E(s["name"])}</a></li>' for s in S if s['cat'] in keys)
    return (reviews_html() if revs else '') + badges_html() + f"""<footer><div class="wrap"><div class="fgrid">
<div>{LOGO}<p style="margin:16px 0 0;max-width:300px">GoHighLevel setup, automation, AI and support for agencies and businesses.</p>
<ul class="fcontact"><li><a href="mailto:{EMAIL}">{ic('mail')}{EMAIL}</a></li><li><a href="tel:{PHONE}">{ic('phone')}{PHONE_D}</a></li></ul><div class="fsocial">{''.join(f'<a href="{u}" target="_blank" rel="noopener me" aria-label="GHL Architects on {n}"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{p}</svg></a>' for n, u, p in SOCIAL)}</div>
<p style="margin:20px 0 0"><a class="btn btn--orange" href="{BOOK}">Book a consultation</a></p></div>
<div><h4>Build &amp; setup</h4><ul>{lst(['build'])}</ul><h4 style="margin-top:22px">Hire</h4><ul>{''.join(f'<li><a href="/hire/{(h["slug"] + "/") if h["slug"] else ""}">{E(h["nav"])}</a></li>' for h in HIRE)}</ul></div>
<div><h4>AI, agency &amp; SaaS</h4><ul>{lst(['ai','agency'])}</ul></div>
<div><h4>Marketing &amp; growth</h4><ul>{lst(['grow'])}</ul></div>
<div><h4>More services</h4><ul>{lst(['deliver','connect','support'])}</ul><h4 style="margin-top:22px">Free guides</h4><ul><li><a href="/guides/">All GoHighLevel guides</a></li></ul><h4 style="margin-top:22px">Company</h4><ul><li><a href="/about/">About us</a></li><li><a href="/case-studies/">Case studies</a></li></ul></div>
</div><div class="legal"><span>© 2026 {BRAND}. All rights reserved. · <a href="/privacy-policy/">Privacy Policy</a> · <a href="/terms/">Terms</a></span><span>GoHighLevel is a trademark of HighLevel, Inc. {BRAND} is an independent service provider.</span></div></div></footer>
{JS}<script src="https://widgets.leadconnectorhq.com/loader.js" data-resources-url="https://widgets.leadconnectorhq.com/chat-widget/loader.js" data-widget-id="6a33f2be8778a60677396e59"></script></body></html>"""

def card(s, rv=True):
    bg, fg = TINT[s['cat']]
    return (f'<a class="card{" rv" if rv else ""}" data-cat="{s["cat"]}" style="--c:{SOLID[s["cat"]]}" href="/services/{s["slug"]}/"><span class="badge" style="background:{bg};color:{fg}">{ic(s["icon"])}</span>'
            f'<h3>{E(s["name"])}</h3><p>{E(s["short"])}</p><span class="more">Learn more {ic("arrow")}</span></a>')

def chip(cls, icon, color, title, sub):
    return f'<div class="chip {cls}"><span class="ci" style="background:{color}">{ic(icon)}</span><span>{E(title)}<small>{E(sub)}</small></span></div>'

def faq_html(faqs):
    return '<div class="faq">' + ''.join(f'<details class="rv"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faqs) + '</div>'

def band(title="Let's build your GoHighLevel system", text="Book a free consultation. We'll look at your setup, tell you what we'd do and give you a clear quote."):
    return f"""<section class="dark band"><div class="wrap"><div>{mascot('cat-wave','GHL Architects mascot waving hello')}</div><div><h2>{E(title)}</h2><p>{E(text)}</p>
<div class="cta-row"><a class="btn btn--orange" href="{BOOK}">Book a consultation {ic('arrow')}</a><a class="btn btn--white" href="/services/">See all services</a></div></div></div></section>"""

STEP_C = ['#FF6100', '#E5329E', '#7B2FF2', '#1E7BFF']
def steps_html():
    return '<div class="steps">' + ''.join(f'<div class="step rv"><div class="n" style="background:{STEP_C[i]};--c:{STEP_C[i]};--d:{round(i*0.88,2)}s">{i+1}</div><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i, (a, b) in enumerate(STEPS)) + '</div>'

TOOLS = [
 [("GoHighLevel", "#FF6100"), ("ClickFunnels", "#2B6BEE"), ("Kajabi", "#1F6BFF"), ("Mailchimp", "#F5C400"), ("Calendly", "#006BFF"), ("Stripe", "#635BFF"),
  ("PayPal", "#003087"), ("Shopify", "#5E8E3E"), ("WordPress", "#21759B"), ("Webflow", "#4353FF"), ("Typeform", "#262627"), ("Jotform", "#FF6100"),
  ("Google Sheets", "#0F9D58"), ("Google Calendar", "#4285F4"), ("Zoom", "#0B5CFF"), ("Slack", "#4A154B"), ("QuickBooks", "#2CA01C"), ("HubSpot", "#FF7A59"),
  ("ActiveCampaign", "#356AE6"), ("Keap", "#2E9E48"), ("Teachable", "#1D1D1D"), ("Thinkific", "#6C4CE0"), ("Whop", "#FF6243")],
 [("Zapier", "#FF4F00"), ("Make", "#7B2FF2"), ("n8n", "#EA4B71"), ("Twilio", "#F22F46"), ("LC Phone", "#FF6100"), ("ChatGPT", "#10A37F"), ("OpenAI", "#0A1551"),
  ("Claude", "#D97757"), ("Meta Ads", "#0866FF"), ("Facebook", "#1877F2"), ("Instagram", "#E1306C"), ("WhatsApp", "#22B455"), ("TikTok Ads", "#000000"),
  ("Google Ads", "#FBBC04"), ("Google Business Profile", "#1E7BFF"), ("Google Analytics", "#E37400"), ("YouTube", "#FF0000"), ("LinkedIn", "#0A66C2"),
  ("Mailgun", "#F06B66"), ("SendGrid", "#1A82E2"), ("Gmail & Outlook", "#EA4335"), ("Airtable", "#18BFFF"), ("Notion", "#111111"), ("Webhooks & API", "#78BB07")],
]
def marquee():
    rows = ''.join('<div class="trow"><div class="track' + (' tr2' if i else '') + '">' + ''.join(f'<span class="tool"><i style="background:{c}"></i>{E(t)}</span>' for t, c in row) + '</div></div>' for i, row in enumerate(TOOLS))
    return f'<div class="tools" aria-label="Tools we work with"><p>We build with GoHighLevel and connect it to the tools you already use</p>{rows}</div>'

def demo_cards():
    st = ic('star')
    bars = ''.join(f'<i style="animation-delay:{(i%7)*0.11:.2f}s"></i>' for i in range(22))
    D = [
     ('ai-voice-agents', '#E5329E', 'phone', 'Voice AI Agent', 'Answers every call and books it in.',
      f'<div class="callc"><b>Incoming call</b><div class="big">{ic("phone")}</div><b>AI receptionist</b><div style="color:var(--mut);font-size:13px">Talking with a new caller</div><div class="bars">{bars}</div></div>'),
     ('conversation-ai-chatbots', '#7B2FF2', 'chat', 'Chat AI Agent', 'Replies to web chat, SMS and DMs in seconds.',
      f'<div class="who-row"><span class="av" style="background:var(--purple)">{ic("spark")}</span><span>AI Assistant<small>Online now</small></span></div>'
      '<div class="b in">Hi! Want to book a free consultation this week?</div><div class="b out">Yes, Thursday afternoon please.</div><div class="typing"><i></i><i></i><i></i></div>'),
     ('workflow-automation', '#F59E0B', 'workflow', 'Workflow Automation', 'Follow-up that runs on its own.',
      '<div class="flow">' + ''.join(f'<div class="node"><span class="ni" style="background:{c}">{ic(i)}</span>{t}</div>' for i, c, t in
       [('layout', '#1E7BFF', 'Form submitted'), ('bolt', '#F59E0B', 'Instant SMS + email'), ('calendar', '#22B455', 'Booking link sent'), ('kanban', '#7B2FF2', 'Moved to "Booked"')]) + '</div>'),
     ('calendar-booking-setup', '#22B455', 'calendar', 'Booking & Reminders', 'Calendars that fill themselves.',
      '<b>Pick a time</b><div style="color:var(--mut);font-size:13px">Thursday</div><div class="slots"><span class="slot">9:00</span><span class="slot">10:30</span><span class="slot on">1:00</span><span class="slot">2:30</span><span class="slot">4:00</span><span class="slot">5:30</span></div>'
      f'<div class="ok">{ic("check")}Booked. Reminder scheduled</div>'),
     ('funnels-landing-pages', '#1E7BFF', 'funnel', 'Funnels & Websites', 'Pages built around one clear action.',
      '<div class="page"><div class="bar"><i></i><i></i><i></i></div><div class="bd"><div class="ln" style="width:70%;height:14px;background:#D9DCF2"></div><div class="ln"></div><div class="ln" style="width:85%"></div><div class="cta"></div></div></div>'
      '<div class="meter">Visitors who take action<div class="tr"><b></b></div></div><div style="font-size:12px;color:var(--mut);margin-top:6px">Example</div>'),
     ('reputation-management', '#FF3D6E', 'star', 'Reviews on Autopilot', 'Every happy customer gets asked.',
      f'<div class="who-row"><span class="av" style="background:#FF3D6E">{ic("chat")}</span><span>Review request<small>Sent after the job</small></span></div>'
      '<div class="b in">Thanks for choosing us! Mind leaving a quick review?</div>'
      f'<div class="stars" style="margin:14px 0 6px">{st}{st}{st}{st}{st}</div><b>New 5-star review</b>'),
    ]
    return '<div class="demos">' + ''.join(
        (f'<a class="demo rv" href="/services/{slug}/" style="background:{c}">' if slug in LIVE else f'<div class="demo rv" style="background:{c}">') + f'<h3>{ic(i)}{E(t)}</h3><p>{E(sub)}</p><div class="screen">{scr}</div>' + ('</a>' if slug in LIVE else '</div>')
        for slug, c, i, t, sub, scr in D) + '</div>'

def build():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    shutil.copytree(os.path.join(os.path.dirname(__file__), 'assets'), os.path.join(OUT, 'assets'))
    # Redirects for likely old or guessed URLs (Cloudflare static assets _redirects)
    R = [('/contact', '/book/'), ('/contact-us', '/book/'), ('/book-a-call', '/book/'), ('/booking', '/book/'), ('/schedule', '/book/'),
         ('/about-us', '/about/'), ('/blog', '/guides/'), ('/blog/*', '/guides/'), ('/guide', '/guides/'), ('/service', '/services/'),
         ('/privacy', '/privacy-policy/'), ('/terms-of-service', '/terms/'), ('/terms-and-conditions', '/terms/'), ('/case-study', '/case-studies/'),
         ('/home', '/'),
         ('/services/a2p-10dlc-registration', '/services/gohighlevel-a2p-registration/'), ('/services/ghl-a2p-registration', '/services/gohighlevel-a2p-registration/'),
         ('/services/api-integrations', '/services/gohighlevel-integrations/'), ('/services/ghl-integrations', '/services/gohighlevel-integrations/'),
         ('/services/email-deliverability', '/services/gohighlevel-email-deliverability/'), ('/services/ghl-email-deliverability', '/services/gohighlevel-email-deliverability/'),
         ('/services/snapshot-creation', '/services/gohighlevel-snapshot-setup/'), ('/services/ghl-snapshot-setup', '/services/gohighlevel-snapshot-setup/'),
         ('/services/audit-troubleshooting', '/services/gohighlevel-troubleshooting/'),
         ('/services/gohighlevel-ai-studio-new-features', '/services/gohighlevel-vibe-coding/'), ('/guides/new-gohighlevel-features', '/guides/'), ('/services/ghl-troubleshooting', '/services/gohighlevel-troubleshooting/')]
    lines = []
    for a, b in R:
        lines.append(f'{a} {b} 301')
        if not a.endswith('*') and '.' not in a: lines.append(f'{a}/ {b} 301')
    with open(os.path.join(OUT, '_redirects'), 'w') as f: f.write('\n'.join(lines) + '\n')
    tabs = '<div class="tabs" role="toolbar" aria-label="Filter services"><button class="tab" data-cat="all" aria-pressed="true">All services</button>' + ''.join(
        f'<button class="tab" data-cat="{k}" aria-pressed="false">{E(l)}</button>' for k, l, _ in CATS) + '</div>'
    grid = '<div class="grid" id="explore">' + ''.join(card(s) for s in S) + '</div>'
    home = head('Hire GoHighLevel Experts | CRM & Automation – GHL Architects',
                'Hire GoHighLevel experts for CRM setup, workflow automation, funnels, AI agents, SaaS configuration and ongoing support. Book a free consultation.', '/') + f"""
<section class="hero"><div class="wrap"><div>
<span class="eyebrow">{ic('spark')}HighLevel Certified Admin · Top Rated Plus</span>
<h1>Hire GoHighLevel experts for <span class="grad">CRM setup, automation &amp; growth.</span></h1>
<p class="lead"><b>Experienced GoHighLevel specialists, not part-timers or beginners learning on your account.</b> We build, automate and manage GoHighLevel for agencies and businesses: CRM, workflows, funnels, AI agents and SaaS Mode.</p>
<div class="cta-row"><a class="btn btn--orange" href="{BOOK}">Book a consultation <span class="free">— it's free</span> {ic('arrow')}</a><a class="btn btn--ghost" href="#explore-services">Explore our services</a></div>
<span class="note hand">{SQUIGGLE}free call, clear quote</span>
<ul class="ticks"><li>{ic('check')}Work inside your own account</li><li>{ic('check')}Scope agreed before we start</li><li>{ic('check')}Tested before handover</li></ul>
</div><div class="stage"><i class="dot d1"></i><i class="dot d2"></i><i class="dot d3"></i>{mascot('m-home','GHL Architects mascot showing a CRM dashboard', eager=True)}
{chip('c1','phone','#22B455','Missed call texted back','Just now')}{chip('c2','calendar','#7B2FF2','Appointment booked','Thu, 1:00 PM')}
{chip('c3','star','#F59E0B','New 5-star review','Google')}{chip('c4','dollar','#E5329E','Invoice paid','via text-to-pay')}
</div></div></section>
{marquee()}
{problem_section()}
<section class="dark" id="demo"><div class="wrap"><div class="head rv"><h2><span class="hand">Demo</span> Every missed call, form and DM, handled</h2><p>What your GoHighLevel looks like when we build it: answering, booking and following up day and night.</p></div>{demo_cards()}</div></section>
{showcase()}
{automations()}
<section><div class="wrap"><div class="rows">
<div class="row rv"><div class="art" style="--bgc:#FFE1C9">{chat_demo()}</div>
<div><span class="eyebrow">{ic('spark')}AI agents</span><h2 style="margin-top:10px">Never miss a lead.<br>Day or night.</h2><p>Voice and chat AI that answers calls, replies to messages and books appointments straight into your calendar.</p>
<ul><li><span class="ic-w">{ic('check')}</span>Voice AI receptionist</li><li><span class="ic-w">{ic('check')}</span>Chat AI on SMS, web chat, Facebook and Instagram</li><li><span class="ic-w">{ic('check')}</span>Hand-off to your team when needed</li></ul>
<a class="btn btn--navy" href="/services/gohighlevel-ai-agents/">Explore GoHighLevel AI agents {ic('arrow')}</a></div></div>
<div class="row flip rv"><div class="art" style="--bgc:#E3DDFF">{mascot('m-snapshots','GHL Architects mascot launching client accounts from one snapshot')}{chip('c1','brand','#7B2FF2','Your brand, your domain','White-label ready')}</div>
<div><span class="eyebrow">{ic('cloud')}Agency &amp; SaaS</span><h2 style="margin-top:10px">Build once.<br>Launch for every client.</h2><p>Snapshots, SaaS mode, white-label branding and custom themes, so every new client account launches in minutes under your brand.</p>
<ul><li><span class="ic-w">{ic('check')}</span>Niche snapshots and deployment</li><li><span class="ic-w">{ic('check')}</span>SaaS mode, Stripe and rebilling</li><li><span class="ic-w">{ic('check')}</span>Custom dashboard themes</li></ul>
<a class="btn btn--navy" href="/services/saas-mode-setup/">Explore agency services {ic('arrow')}</a></div></div>
<div class="row rv"><div class="art" style="--bgc:#D6EEFF">{mascot('m-va','GHL Architects mascot with a task checklist')}{chip('c4','check','#22B455','Task done','Workflow fixed and tested')}</div>
<div><span class="eyebrow">{ic('user')}Ongoing support</span><h2 style="margin-top:10px">Your own GoHighLevel team.<br>On call every month.</h2><p>A dedicated specialist who knows your account handles builds, fixes and daily tasks, without you hiring in-house.</p>
<ul><li><span class="ic-w">{ic('check')}</span>Dedicated GHL VA</li><li><span class="ic-w">{ic('check')}</span>Builds, fixes and daily tasks</li><li><span class="ic-w">{ic('check')}</span>Monthly summary of work</li></ul>
<a class="btn btn--navy" href="/services/dedicated-ghl-va/">Explore support {ic('arrow')}</a></div></div>
</div></div></section>
<section id="explore-services"><div class="wrap"><div class="head rv"><span class="eyebrow">{ic('layers')}All services</span><h2 style="margin-top:10px">Professional GoHighLevel services for agencies &amp; businesses</h2><p>Pick exactly what you need. Every service has its own page.</p></div>{tabs}{grid}</div></section>{new_features()}
<section class="cream" id="how"><div class="wrap"><div class="head rv"><span class="eyebrow">{ic('rocket')}How it works</span><h2 style="margin-top:10px">From first call to launch</h2></div>{steps_html()}</div></section>
{success_section()}
<section><div class="wrap"><div class="head rv"><span class="eyebrow">{ic('team')}Who we work with</span><h2 style="margin-top:10px">Built for businesses and the agencies that serve them</h2></div>
<div class="whos">
<div class="whoc rv" style="background:var(--sky)">{ic('user')}<h3>Business owners</h3><p>Leads captured, followed up and booked without doing it all by hand. We set it up and keep it running.</p></div>
<div class="whoc rv" style="background:var(--orange)">{ic('team')}<h3>Marketing agencies</h3><p>Snapshots, client builds and extra hands. We work behind your brand as your GoHighLevel team.</p></div>
<div class="whoc rv" style="background:var(--purple)">{ic('cloud')}<h3>SaaS founders</h3><p>Selling GoHighLevel as your own software? We handle SaaS mode, white-label, onboarding and custom apps.</p></div>
</div></div></section>
<section class="lav" id="faq"><div class="wrap"><div class="head rv"><span class="eyebrow">{ic('chat')}FAQ</span><h2 style="margin-top:10px">Frequently asked questions</h2></div>{faq_html(HOME_FAQ)}</div></section>
{band()}{faq_ld(HOME_FAQ)}""" + footer()
    write('/', home)

    hub = head(f'GoHighLevel Services | {BRAND}', f'GoHighLevel services: setup, workflow automation, funnels, AI agents and SaaS mode, plus SMS and email marketing, SEO, social media, Meta and TikTok ads.', '/services/') + f"""
<section class="hero" style="padding:60px 0 70px"><div class="wrap"><div><span class="eyebrow">{ic('layers')}All services</span>
<h1>GoHighLevel services, <span class="grad">all in one place.</span></h1><p class="lead">Everything we build, grouped by what it does for you. Open any service to see exactly what's included.</p>
<div class="cta-row"><a class="btn btn--orange" href="{BOOK}">Book a consultation <span class="free">— it's free</span> {ic('arrow')}</a></div></div>
<div class="stage" style="min-height:360px">{mascot('m-services','GHL Architects mascot with GoHighLevel services', eager=True)}{chip('c1','workflow','#F59E0B','Workflow live','Tested end to end')}{chip('c4','check','#22B455','Handover done','Walkthrough recorded')}</div></div></section>
<section style="padding-top:64px"><div class="wrap">{tabs}{grid}</div></section>{band()}""" + footer()
    write('/services/', hub)

    for s in S:
        bg, fg = TINT[s['cat']]; col = SOLID[s['cat']]
        catname = next(c[1] for c in CATS if c[0] == s['cat'])
        related = [x for x in S if x['cat'] == s['cat'] and x['slug'] != s['slug']][:3]
        if len(related) < 3: related += [x for x in S if x['slug'] not in {r['slug'] for r in related} | {s['slug']}][:3 - len(related)]
        faqs = s['faqs'] + s.get('faqs_extra', []) + [("How long does it take?", "It depends on the scope. After a short call we give you a clear timeline before we start."),
                            ("What do you need from me?", "Access to your GoHighLevel account (or a user login), your branding and a quick call about how your business works.")]
        palette = ['#1E7BFF', '#E5329E', '#7B2FF2', '#F59E0B', '#22B455', '#FF6100', '#0A1551', '#FF3D6E']
        incl = ''.join(f'<div class="inc rv"><span class="ci" style="background:{palette[i % 8]}">{ic("check")}</span>{E(x)}</div>' for i, x in enumerate(s['includes']))
        page = head(*(SEO[s['slug']][:2] if s['slug'] in SEO else (f'{s["name"]} | {BRAND}', s['short'])), f'/services/{s["slug"]}/') + crumbs_ld(s) + f"""
<section class="hero shero"><div class="wrap"><div>
<div class="crumbs"><a href="/">Home</a> / <a href="/services/">Services</a> / {E(s['name'])}</div>
<span class="eyebrow">{ic(s['icon'])}{E(catname)}</span><h1>{E(SEO[s['slug']][2] if s['slug'] in SEO else s['h1'])}</h1><p class="lead">{E(s['intro'])}</p>
<div class="cta-row"><a class="btn btn--orange" href="{BOOK}">Book a consultation <span class="free">— it's free</span> {ic('arrow')}</a><a class="btn btn--ghost" href="#included">What's included</a></div></div>
<div class="stage">{mascot(CAT_BY_SLUG.get(s['slug'], 'cat-va'), 'GHL Architects mascot: ' + s['name'], eager=True)}
{chip('c1', 'check', col, s['includes'][0], 'Included')}{chip('c4', 'check', '#22B455', s['includes'][1], 'Included')}</div></div></section>
<section class="cream"><div class="wrap"><div class="head rv"><h2><span class="hand" style="color:var(--orange)">Sound familiar?</span> The problems we fix</h2></div>
<div class="pains">{''.join(f'<div class="pain rv"><span class="x">{ic("x")}</span><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in s['pains'])}</div></div></section>
<section id="included"><div class="wrap"><div class="head rv"><span class="eyebrow">{ic('check')}What's included</span><h2 style="margin-top:10px">{E(s.get('h2s',{}).get('inc') or 'Everything in ' + s['name'])}</h2><p>Each project is scoped to your business. These are the parts we typically cover.</p></div>
<div class="incl">{incl}</div></div></section>
{inside_ghl(s)}
{deep_html(s)}<section class="lav"><div class="wrap split">
<div class="fitbox rv"><h2>{E(s.get('h2s',{}).get('fit') or 'Is this right for you?')}</h2><ul>{''.join(f'<li>{ic("check")}{E(x)}</li>' for x in s['who'])}</ul><a class="btn btn--white" href="{BOOK}">Talk to us about your setup {ic('arrow')}</a></div>
<div class="rv"><span class="eyebrow">{ic('rocket')}How it works</span><div class="mini" style="margin-top:14px">{''.join(f'<div class="st"><div><h3>{E(a)}</h3><p>{E(b)}</p></div></div>' for a, b in STEPS)}</div></div></div></section>
{VA_CMP if s['slug'] == 'dedicated-ghl-va' else ''}
{('<section class="lav" id="live-chat"><div class="wrap"><div class="head rv"><h2><span class="hand">Live</span> Watch the AI book a lead</h2><p>The same agent works across website chat, Instagram, Facebook and SMS.</p></div>' + chat_demo() + '</div></section>') if s['slug'] == 'conversation-ai-chatbots' else ''}
{automations({'workflow-automation':'Lead follow-up','ai-voice-agents':'AI voice agent','conversation-ai-chatbots':'AI chatbot'}[s['slug']], cls='') if s['slug'] in ('workflow-automation','ai-voice-agents','conversation-ai-chatbots') else ''}
{showcase('<span class="hand">Our work</span> Funnels and pages we\'ve built', 'Hover or tap a page to scroll through it.', '') if s['slug']=='funnels-landing-pages' else ''}
<section><div class="wrap"><div class="head rv"><span class="eyebrow">{ic('chat')}FAQ</span><h2 style="margin-top:10px">{E(s.get('h2s',{}).get('faq') or s['name'] + ' questions')}</h2></div>{faq_html(faqs)}</div></section>
<section class="cream"><div class="wrap"><div class="head rv"><h2><span class="hand" style="color:var(--purple)">Often</span> paired with</h2></div><div class="grid">{''.join(card(r) for r in related)}</div></div></section>
{band(f'Ready to start your {s["name"]} project?')}{faq_ld(faqs)}""" + footer()
        write(f'/services/{s["slug"]}/', page)

    book = head(f'Book a Consultation | {BRAND}', 'Book a free GoHighLevel consultation with GHL Architects. Pick a time, talk through your setup and goals, and get a clear plan and quote.', '/book/') + f"""
<section class="hero" style="padding:56px 0 40px"><div class="wrap"><div><span class="eyebrow">{ic('calendar')}Free consultation</span><h1>Book a call with a <span class="grad">GoHighLevel expert.</span></h1>
<p class="lead">Pick a time. We'll go through your setup and goals, and you'll get a clear plan and quote afterwards.</p>
<ul class="ticks"><li>{ic('check')}Free, no obligation</li><li>{ic('check')}Clear quote after the call</li></ul></div>
<div class="stage" style="min-height:340px">{mascot('m-book','GHL Architects mascot booking a call', eager=True)}</div></div></section>
<section style="padding-top:40px"><div class="wrap"><div class="bookbox cal"><iframe src="https://api.leadconnectorhq.com/widget/booking/dY2MqnK6WPt2HxQ3VLuW" title="Book a consultation with GHL Architects" allow="payment" style="width:100%;border:none;overflow:hidden" scrolling="no" id="dY2MqnK6WPt2HxQ3VLuW_1796728788111"></iframe><script src="https://link.msgsndr.com/js/form_embed.js" type="text/javascript"></script></div></div></section>""" + footer()
    write('/book/', book)

    cal = '<div class="bookbox cal"><iframe src="https://api.leadconnectorhq.com/widget/booking/dY2MqnK6WPt2HxQ3VLuW" title="Book your kickoff call with GHL Architects" allow="payment" style="width:100%;border:none;overflow:hidden" scrolling="no" id="dY2MqnK6WPt2HxQ3VLuW_ty"></iframe><script src="https://link.msgsndr.com/js/form_embed.js" type="text/javascript"></script></div>'
    steps = [('#1E7BFF','Check your email','Your receipt and access details from Whop are on the way. Check spam if you don\'t see them in a few minutes.'),
             ('#7B2FF2','Book your kickoff call','Pick a time below. We\'ll go through your goals, logins and what you need built first.'),
             ('#FF6100','We get to work','After the call you get a clear timeline, and we start building. You\'ll get updates as we go.')]
    ty = head(f'Thank You | {BRAND}', 'Thank you for your purchase.', '/thank-you/').replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex, nofollow">', 1) + f"""
<section class="hero" style="padding:56px 0 50px"><div class="wrap"><div><div class="ty-check">{ic('check')}</div><span class="eyebrow">{ic('check')}Payment received</span><h1>You're in. <span class="grad">Welcome to GHL Architects.</span></h1>
<p class="lead">Thank you for your purchase. Your order is confirmed and our team has been notified.</p>
<div class="cta-row"><a class="btn btn--orange" href="#kickoff">Book your kickoff call {ic('arrow')}</a></div></div>
<div class="stage" style="min-height:340px">{mascot('m-success','GHL Architects mascot celebrating', eager=True)}</div></div></section>
<section class="cream"><div class="wrap"><div class="head rv"><h2><span class="hand" style="color:var(--orange)">Next</span> What happens now</h2></div>
<div class="ty-steps">{''.join(f'<div class="ty-step rv" style="background:{c}"><span class="n">{i+1}</span><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i,(c,a,b) in enumerate(steps))}</div></div></section>
<section id="kickoff"><div class="wrap"><div class="head rv"><span class="eyebrow">{ic('calendar')}Kickoff call</span><h2 style="margin-top:10px">Pick a time that suits you</h2><p>30 minutes. Bring any logins or examples you want us to look at.</p></div>{cal}<p style="text-align:center;margin-top:30px;color:var(--mut)">Questions about your order? Reach us any time.</p><div class="reach"><a class="btn btn--white" href="mailto:{EMAIL}">{ic('mail')}{EMAIL}</a><a class="btn btn--white" href="tel:{PHONE}">{ic('phone')}{PHONE_D}</a></div></div></section>""" + footer()
    ty = ty.replace('</body>', "<script>dataLayer.push({event:'whop_purchase',purchase_flow:'direct'});</script></body>", 1)
    write('/thank-you/', ty)

    steps2 = [('#1E7BFF','Check your email','Your receipt from Whop is on the way. Check spam if you don\'t see it in a few minutes.'),
              ('#7B2FF2','Send us what we need','We\'ll email you a short onboarding list: account access, brand files and anything we agreed on the call.'),
              ('#FF6100','We start building','We work to the plan and timeline from your call, and keep you updated as we go.')]
    wl = head(f'Welcome Aboard | {BRAND}', 'Thank you for your purchase.', '/welcome/').replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex, nofollow">', 1) + f"""
<section class="hero" style="padding:56px 0 50px"><div class="wrap"><div><div class="ty-check">{ic('check')}</div><span class="eyebrow">{ic('check')}Payment received</span><h1>Great to have you. <span class="grad">Let's build it.</span></h1>
<p class="lead">Thanks for the call and for your purchase. Your order is confirmed and we're getting your project ready now.</p>
<div class="cta-row"><a class="btn btn--orange" href="#next">See what happens next {ic('arrow')}</a></div></div>
<div class="stage" style="min-height:340px">{mascot('m-success','GHL Architects mascot celebrating', eager=True)}</div></div></section>
<section class="cream" id="next"><div class="wrap"><div class="head rv"><h2><span class="hand" style="color:var(--orange)">Next</span> What happens now</h2></div>
<div class="ty-steps">{''.join(f'<div class="ty-step rv" style="background:{c}"><span class="n">{i+1}</span><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i,(c,a,b) in enumerate(steps2))}</div></div></section>
<section><div class="wrap"><div class="head rv"><span class="eyebrow">{ic('chat')}Questions?</span><h2 style="margin-top:10px">Need to talk before we start?</h2><p>Book a quick follow-up call any time.</p>
<div class="cta-row" style="justify-content:center;margin-top:18px"><a class="btn btn--orange" href="{BOOK}">Book a follow-up call {ic('arrow')}</a></div><p style="margin-top:22px">Or reach us directly:</p><div class="reach"><a class="btn btn--white" href="mailto:{EMAIL}">{ic('mail')}{EMAIL}</a><a class="btn btn--white" href="tel:{PHONE}">{ic('phone')}{PHONE_D}</a></div></div></div></section>""" + footer()
    wl = wl.replace('</body>', "<script>dataLayer.push({event:'whop_purchase',purchase_flow:'after_call'});</script></body>", 1)
    write('/welcome/', wl)
    # Booking confirmation: set as the calendar's redirect URL after booking
    bk = head(f'You\'re Booked | {BRAND}', 'Your consultation is booked.', '/booked/').replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex, nofollow">', 1) + f"""
<section class="hero" style="padding:56px 0 50px"><div class="wrap"><div><div class="ty-check">{ic('check')}</div><span class="eyebrow">{ic('calendar')}Call booked</span><h1>You&#39;re booked. <span class="grad">Talk soon.</span></h1>
<p class="lead">Your free consultation is confirmed. Check your email for the details and the meeting link.</p>
<ul class="ticks"><li>{ic('check')}Add it to your calendar from the confirmation email</li><li>{ic('check')}Have your GoHighLevel login handy if you can</li><li>{ic('check')}Note what&#39;s not working today, so we can dig straight in</li></ul>
<div class="cta-row"><a class="btn btn--ghost" href="/guides/">Browse our guides while you wait {ic('arrow')}</a></div></div>
<div class="stage" style="min-height:340px">{mascot('m-success','GHL Architects mascot celebrating', eager=True)}</div></div></section>""" + footer()
    bk = bk.replace('</body>', "<script>dataLayer.push({event:'generate_lead',lead_source:'consultation_booking'});</script></body>", 1)
    write('/booked/', bk)

    from about import FOUNDER, PHOTO, LETTER, VALUES, PILLARS, HERO_H1, HERO_LEAD
    photo = (f'<img src="{PHOTO}" alt="{FOUNDER}, founder of GHL Architects" style="width:100%;max-width:380px;aspect-ratio:4/5;object-fit:cover;border-radius:28px;box-shadow:0 30px 60px -34px rgba(10,21,81,.55)">'
             if PHOTO else mascot('m-about', 'GHL Architects mascot', eager=True))
    person = {"@context":"https://schema.org","@type":"AboutPage","url":DOMAIN+"/about/","name":"About GHL Architects",
              "mainEntity":{"@type":"Person","name":FOUNDER,"jobTitle":"Founder","award":["Top Rated Plus on Upwork","HighLevel Certified Admin"],"hasCredential":[{"@type":"EducationalOccupationalCredential","name":n,"recognizedBy":{"@type":"Organization","name":"HighLevel"}} for n in ["HighLevel Certified Admin"] + [a.replace('HighLevel ', '').replace(' skills badge', '') + ' Skills Badge (HighLevel)' for _, a in BADGES[1:]]],"description":"Digital marketing specialist who builds marketing operating systems on GoHighLevel.",
                            "worksFor":{"@type":"Organization","name":"GHL Architects","url":DOMAIN},"sameAs":[u for _, u, _ in SOCIAL if 'linkedin' in u]}}
    about = head(f'About GHL Architects | {FOUNDER}, Founder', f'Meet {FOUNDER}, founder of GHL Architects. We design, build and run marketing operating systems on GoHighLevel for growing businesses and agencies.', '/about/') + '<script type="application/ld+json">' + json.dumps(person) + '</script>' + f"""
<section class="hero"><div class="wrap"><div><span class="eyebrow">{ic('spark')}About us</span>
<h1>{E(HERO_H1[0])} <span class="grad">{E(HERO_H1[1])}</span></h1>
<p class="lead">{E(HERO_LEAD)}</p>
<div class="trp"><span class="trp-b">{ic('star')}Top Rated Plus on Upwork</span><span class="trp-c"><img src="/assets/badges/certified-admin.webp" alt="" width="18" height="22">HighLevel Certified Admin</span><span>Real client reviews below · <a href="/case-studies/">Read our case studies</a></span></div>
<div class="cta-row"><a class="btn btn--orange" href="{BOOK}">Book a consultation <span class="free">— it's free</span></a></div></div>
<div class="stage" style="min-height:360px;display:grid;place-items:center">{photo}</div></div></section>
<section class="cream"><div class="wrap" style="display:block"><div class="article" style="margin:0 auto">
<span class="hand" style="color:var(--orange);font-size:34px">A note from our founder</span>
{''.join(f'<p>{E(x)}</p>' for x in LETTER)}
<p style="margin-top:28px"><span class="hand" style="font-size:40px;color:var(--navy)">{FOUNDER}</span><br><b>Founder, GHL Architects</b></p>
</div></div></section>
<section class="dark"><div class="wrap"><div class="head rv"><h2 style="color:#fff"><span class="hand" style="color:#FFB629">One system</span> Everything your business runs on</h2><p style="color:#C9CCEA">A marketing operating system connects every part of how you win and serve customers, in one GoHighLevel account.</p></div>
<div class="gfeat">{''.join(f'<div class="gf rv"><span class="gico" style="display:inline-grid;place-items:center;width:46px;height:46px;border-radius:14px;background:#E6F2FF;color:var(--blue2)">{ic(i)}</span><h3 style="margin-top:14px;color:var(--navy)">{E(a)}</h3><p style="color:var(--text)">{E(b)}</p></div>' for a,b,i in PILLARS)}</div></div></section>
<section><div class="wrap"><div class="head rv"><h2><span class="hand" style="color:var(--orange)">How we work</span> What you can count on</h2></div>
<div class="ty-steps">{''.join(f'<div class="ty-step rv" style="background:{c}"><span class="n">{i+1}</span><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i,(c,(a,b)) in enumerate(zip(['#1E7BFF','#7B2FF2','#FF6100'], VALUES)))}</div></div></section>
{band()}""" + footer()
    write('/about/', about)

    from casestudies import CASES
    SVCX = {x['slug']: x for x in S}
    def cs_ld(c, url):
        return '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@graph":[
            {"@type":"Article","headline":c['title'],"description":c['desc'],"url":url,"author":{"@type":"Organization","name":BRAND,"url":DOMAIN+'/'},
             "publisher":{"@type":"Organization","name":BRAND,"url":DOMAIN+'/'},"about":SVCX[c['service']]['name']},
            {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":DOMAIN+'/'},
             {"@type":"ListItem","position":2,"name":"Case studies","item":DOMAIN+'/case-studies/'},{"@type":"ListItem","position":3,"name":c['title'],"item":url}]}]}) + '</script>'
    cs_items = ''.join(f'<a class="gitem rv" href="/case-studies/{c["slug"]}/"><span class="tag">{E(SVCX[c["service"]]["name"])}</span><h2>{E(c["title"])}</h2><p>{E(c["short"])}</p><span class="meta">Upwork project · {E(c["when"])}</span></a>' for c in CASES)
    write('/case-studies/', head('GoHighLevel Case Studies – GHL Architects', 'Real GoHighLevel projects from GHL Architects: A2P 10DLC and toll-free setup, ongoing agency support and a cold calling system fix, with client feedback.', '/case-studies/') + f"""
<section class="hero" style="padding:56px 0 40px"><div class="wrap"><div><span class="eyebrow">{ic('star')}Case studies</span><h1>Real GoHighLevel projects, <span class="grad">in our clients' words.</span></h1>
<p class="lead">What the client needed, what we did inside GoHighLevel, and what they said when it was done. Every project here is a real Upwork job.</p></div>
<div class="stage" style="min-height:300px">{mascot('m-case-studies','GHL Architects mascot showing project results')}</div></div></section>
<section class="cream"><div class="wrap"><div class="glist">{cs_items}</div></div></section>{band()}""" + footer())
    for c in CASES:
        sv = SVCX[c['service']]; path = f'/case-studies/{c["slug"]}/'
        others = ''.join(f'<li><a href="/case-studies/{o["slug"]}/">{E(o["title"])}</a></li>' for o in CASES if o is not c)
        write(path, head(c['seo'], c['desc'], path) + cs_ld(c, DOMAIN + path) + f"""
<section class="hero" style="padding:50px 0 36px"><div class="wrap" style="display:block"><div class="crumbs"><a href="/">Home</a> / <a href="/case-studies/">Case studies</a></div>
<span class="eyebrow">{ic('star')}Case study · {E(sv['name'])}</span><h1 style="max-width:920px">{E(c['title'])}</h1>
<div class="byline"><span>Upwork project</span><span>{E(c['when'])}</span><span>{E(c['job'])}</span></div></div></section>
<section style="padding-top:34px"><div class="wrap" style="display:block"><article class="article">
<h2>The problem</h2><p>{E(c['problem'])}</p>
<h2>The goal</h2><p>{E(c['goal'])}</p>
<h2>What we did</h2><ul>{''.join(f'<li>{E(w)}</li>' for w in c['work'])}</ul>
<h2>The result</h2><p>{E(c['result'])}</p>
<h2>What the client said</h2><blockquote class="csq">“{E(c['quote'])}”<cite>Client review on Upwork · {E(c['when'])}</cite></blockquote>
<p>Need the same kind of help? See our <a href="/services/{sv['slug']}/">{E(sv['name'])} service</a> or <a href="{BOOK}">book a free consultation</a>.</p>
<h2>More case studies</h2><ul>{others}</ul></article></div></section>
{band(f'Want results like this for your {E(sv["name"])}?')}""" + footer())

    SVC = {x['slug']: x for x in S}
    items = ''.join(f'<a class="gitem rv" href="/guides/{g["slug"]}/"><span class="tag">{E(SVC[g["service"]]["name"])}</span><h2>{E(g["title"])}</h2><p>{E(g["short"])}</p><span class="meta">{g["mins"]} min read · Updated {g["date_d"]}</span></a>' for g in GUIDES)
    write('/guides/', head('GoHighLevel Guides & Tutorials – GHL Architects', 'Free GoHighLevel guides from GHL Architects: sub-account setup, workflow fixes, funnels, AI voice agents, Conversation AI, SaaS Mode and hiring a GHL VA.', '/guides/') + f"""
<section class="hero" style="padding:56px 0 40px"><div class="wrap"><div><span class="eyebrow">{ic('book')}Free guides</span><h1>GoHighLevel guides <span class="grad">from people who build it daily.</span></h1>
<p class="lead">Step-by-step guides for setting up, fixing and growing your GoHighLevel account. Written from real client builds.</p></div>
<div class="stage" style="min-height:300px">{mascot('m-guides','GHL Architects mascot with GoHighLevel guides')}</div></div></section>
<section class="cream"><div class="wrap"><div class="glist">{items}</div></div></section>{band()}""" + footer())
    for g in GUIDES:
        svc = SVC[g['service']]; path = f'/guides/{g["slug"]}/'
        others = ''.join(f'<li><a href="/guides/{o["slug"]}/">{E(o["title"])}</a></li>' for o in GUIDES if o is not g)
        write(path, head(g['seo'], g['desc'], path) + guide_ld(g, DOMAIN + path) + f"""
<section class="hero" style="padding:50px 0 36px"><div class="wrap" style="display:block"><div class="crumbs"><a href="/">Home</a> / <a href="/guides/">Guides</a></div>
<span class="eyebrow">{ic('book')}Guide · {E(svc['name'])}</span><h1 style="max-width:900px">{E(g['title'])}</h1>
<div class="byline"><span>By GHL Architects</span><span>Updated {g['date_d']}</span><span>{g['mins']} min read</span></div></div></section>
<section style="padding-top:34px"><div class="wrap" style="display:block"><article class="article">{guide_body(g, svc)}
{related_html(g)}<h2>Frequently asked questions</h2>{faq_html(g['faqs'])}
{kb_html(g)}
<h2>More GoHighLevel guides</h2><ul>{others}</ul></article></div></section>
{band(f'Want us to handle {svc["name"]} for you?')}{faq_ld(g['faqs'])}""" + footer())

    from legal import PRIVACY, TERMS, UPDATED
    for path, ttl, desc, body in [('/privacy-policy/','Privacy Policy','How GHL Architects collects, uses and protects your information, including SMS messaging.',PRIVACY),
                                  ('/terms/','Terms of Service','Terms for using ghlarchitects.com and buying GoHighLevel services from GHL Architects.',TERMS)]:
        sec = ''.join(f'<h2>{E(h)}</h2>' + ''.join(f'<p>{E(x)}</p>' for x in ps) for h, ps in body)
        write(path, head(f'{ttl} | {BRAND}', desc, path) + f"""
<section class="hero" style="padding:56px 0 36px"><div class="wrap" style="display:block"><span class="eyebrow">{ic('check')}Legal</span><h1>{ttl}</h1><p class="lead">Last updated: {UPDATED}</p></div></section>
<section style="padding-top:30px"><div class="wrap" style="display:block"><div class="legaltext">{sec}</div></div></section>""" + footer(False))
    # 404, robots, sitemap

    # ---- Hire pages (AEO: who to hire for GoHighLevel work)
    HMASCOT = {'': 'm-hire', 'gohighlevel-developer': 'm-hire-developer', 'gohighlevel-consultant': 'm-hire-consultant', 'gohighlevel-freelancer': 'm-hire-freelancer', 'gohighlevel-agency-partner': 'm-hire-agency'}
    GBY = {g['slug']: g for g in GUIDES}
    SBY = {s['slug']: s for s in S}
    for h in HIRE:
        path = '/hire/' + (h['slug'] + '/' if h['slug'] else '')
        url = DOMAIN + path
        crumbs = [("Home", DOMAIN + "/"), ("Hire a GoHighLevel expert", DOMAIN + "/hire/")] + ([(h['nav'], url)] if h['slug'] else [])
        ld = [{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(crumbs)]},
              {"@context":"https://schema.org","@type":"Service","name":h['h1'],"serviceType":h['nav'],"description":h['desc'],"url":url}]
        ldh = ''.join('<script type="application/ld+json">' + json.dumps(d) + '</script>' for d in ld)
        crumb_html = '<a href="/">Home</a> / ' + ('<a href="/hire/">Hire</a> / ' + E(h['nav']) if h['slug'] else 'Hire')
        secs = ''.join(f'<h2>{E(t)}</h2>' + guide_body({'body': blocks}, None) for t, blocks in h['sections'])
        cards = ''.join(card(SBY[x]) for x in h['svcs'] if x in SBY)
        cases = ''.join(cs_card(x) for x in h['cases'])
        gl = ''.join(f'<li><a href="/guides/{x}/">{E(GBY[x]["title"])}</a></li>' for x in h['guides'] if x in GBY)
        others = ''.join(f'<li><a href="/hire/{(o["slug"] + "/") if o["slug"] else ""}">{E(o["nav"])}</a></li>' for o in HIRE if o is not h)
        others += '<li><a href="/services/dedicated-ghl-va/">Hire a dedicated GoHighLevel VA</a></li>'
        (c1i, c1c, c1t, c1s), (c2i, c2c, c2t, c2s) = h['chips']
        page = head(h['seo'], h['desc'], path) + ldh + f"""
<section class="hero shero"><div class="wrap"><div>
<div class="crumbs">{crumb_html}</div>
<span class="eyebrow">{ic(h['icon'])}HighLevel Certified Admin · Top Rated Plus</span><h1>{E(h['h1'])}</h1><p class="lead">{E(h['lead'])}</p>
<div class="cta-row"><a class="btn btn--orange" href="{BOOK}">Book a consultation <span class="free">— it's free</span> {ic('arrow')}</a><a class="btn btn--ghost" href="#what-we-do">What we do</a></div></div>
<div class="stage">{mascot(HMASCOT.get(h['slug'], 'cat-va'), 'GHL Architects mascot: ' + h['nav'], eager=True)}{chip('c1', c1i, c1c, c1t, c1s)}{chip('c4', c2i, c2c, c2t, c2s)}</div></div></section>
<section style="padding-top:40px"><div class="wrap" style="display:block"><article class="article">{secs}</article></div></section>
<section class="cream" id="what-we-do"><div class="wrap"><div class="head rv"><span class="eyebrow">{ic('check')}What you can hire us for</span><h2 style="margin-top:10px">GoHighLevel work we do every week</h2></div><div class="grid">{cards}</div></div></section>
<section><div class="wrap"><div class="head rv"><span class="eyebrow">{ic('rocket')}How hiring works</span><h2 style="margin-top:10px">From first call to handover</h2></div>{steps_html()}</div></section>
{f'<section class="lav"><div class="wrap" style="display:block"><div class="head rv"><h2>Real GoHighLevel projects</h2></div>{cases}</div></section>' if cases else ''}
<section><div class="wrap" style="display:block"><article class="article"><h2>Frequently asked questions</h2>{faq_html(h['faqs'])}
{kb_html(h)}
{f'<h2>Free guides</h2><ul>{gl}</ul>' if gl else ''}<h2>More ways to hire GoHighLevel help</h2><ul>{others}</ul></article></div></section>
{band('Ready to hire a GoHighLevel expert?')}{faq_ld(h['faqs'])}""" + footer()
        write(path, page)
    write('/404/', head(f'Page not found | {BRAND}', 'Page not found.', '/404/').replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex">', 1) + f'''<section class="hero"><div class="wrap"><div><span class="eyebrow">404</span><h1>This page took a <span class="grad">coffee break.</span></h1>
<p class="lead">The page you're looking for doesn't exist. Try our services or book a call.</p><div class="cta-row"><a class="btn btn--orange" href="/services/">See services {ic('arrow')}</a><a class="btn btn--ghost" href="/">Home</a></div></div>
<div class="stage" style="min-height:320px">{mascot('m-404','GHL Architects mascot looking for a page', eager=True)}</div></div></section>''' + footer(False))
    os.replace(os.path.join(OUT, '404', 'index.html'), os.path.join(OUT, '404.html')); os.rmdir(os.path.join(OUT, '404'))
    _p = os.path.join(OUT, '404.html'); _h = open(_p).read()
    _h = re.sub(r'<link rel="canonical"[^>]*>', '', _h); _h = re.sub(r'<meta property="og:url"[^>]*>', '', _h)
    open(_p, 'w').write(_h)
    urls = ['/', '/services/', '/book/', '/guides/', '/about/', '/case-studies/', '/privacy-policy/', '/terms/'] + [f'/case-studies/{c["slug"]}/' for c in CASES] + [f'/guides/{g["slug"]}/' for g in GUIDES] + [f'/services/{s["slug"]}/' for s in S] + ['/hire/' + (h['slug'] + '/' if h['slug'] else '') for h in HIRE]
    # ---- llms.txt (llmstxt.org format) and llms-full.txt for AI tools
    SVCS = [x for x in S]
    lt = ['# GHL Architects', '',
          '> GHL Architects is a GoHighLevel (HighLevel) services agency. We set up, automate and support GoHighLevel accounts for agencies and businesses: sub-account setup, workflow automation, funnels, AI voice agents, Conversation AI chatbots, SaaS Mode and a dedicated GoHighLevel VA. GHL Architects is an independent service provider and is not owned by or affiliated with HighLevel, Inc.', '',
          f'Contact: {EMAIL} · {PHONE_D} · Book a free consultation: {DOMAIN}/book/', '', 'Social: ' + ' · '.join(f'{n}: {u}' for n, u, _ in SOCIAL), '',
          '## Services', '']
    lt += [f'- [{x["name"]}]({DOMAIN}/services/{x["slug"]}/): {SEO[x["slug"]][1] if x["slug"] in SEO else x["short"]}' for x in SVCS]
    lt += ['', '## Hire GoHighLevel help', '']
    lt += [f'- [{h["h1"]}]({DOMAIN}/hire/{(h["slug"] + "/") if h["slug"] else ""}): {h["lead"]}' for h in HIRE]
    lt += ['', '## Guides', '']
    lt += [f'- [{g["title"]}]({DOMAIN}/guides/{g["slug"]}/): {g["desc"]}' for g in GUIDES]
    lt += ['', '## Case studies', '']
    lt += [f'- [{c["title"]}]({DOMAIN}/case-studies/{c["slug"]}/): {c["desc"]}' for c in CASES]
    lt += ['', '## Optional', '',
           f'- [All services]({DOMAIN}/services/): Overview of every GoHighLevel service we offer',
           f'- [All guides]({DOMAIN}/guides/): Free GoHighLevel guides',
           f'- [About]({DOMAIN}/about/): Who we are and how we work',
           f'- [Full text for AI tools]({DOMAIN}/llms-full.txt): Every service page and guide as plain text',
           f'- [Privacy Policy]({DOMAIN}/privacy-policy/)', f'- [Terms of Service]({DOMAIN}/terms/)', '']
    with open(os.path.join(OUT, 'llms.txt'), 'w') as f: f.write('\n'.join(lt))
    ft = lt[:5] + ['']
    for x in SVCS:
        h1 = SEO[x['slug']][2] if x['slug'] in SEO else x['h1']
        ft += [f'# {x["name"]}', f'URL: {DOMAIN}/services/{x["slug"]}/', '', f'## {h1}', '', x['intro'], '', '### Common problems']
        ft += [f'- {a}: {b}' for a, b in x['pains']]
        ft += ['', "### What's included"] + [f'- {i}' for i in x['includes']]
        ft += ['', '### Who it is for'] + [f'- {w}' for w in x['who']]
        g = GHL.get(x['slug'])
        if g:
            ft += ['', '### Inside GoHighLevel: what we set up'] + [f'- {a} ({b}): {c}' for a, b, c in g['feat']]
        ft += ['', '### FAQ'] + sum([[f'Q: {q}', f'A: {a}', ''] for q, a in x['faqs']], []) + ['']
    for h in HIRE:
        ft += [f'# {h["h1"]}', f'URL: {DOMAIN}/hire/{(h["slug"] + "/") if h["slug"] else ""}', '', h['lead'], '']
        for t, blocks in h['sections']:
            ft += [f'## {t}', '']
            for kind, val in blocks:
                if kind == 'p': ft += [val, '']
                elif kind in ('ul', 'ol'): ft += [f'- {v}' for v in val] + ['']
        ft += ['## FAQ'] + sum([[f'Q: {q}', f'A: {a}', ''] for q, a in h['faqs']], []) + ['']
    for g in GUIDES:
        ft += [f'# {g["title"]}', f'URL: {DOMAIN}/guides/{g["slug"]}/', f'Updated: {g["date_d"]}', '']
        for kind, val in g['body']:
            if kind == 'p': ft += [val, '']
            elif kind == 'h2': ft += [f'## {val}', '']
            elif kind == 'h3': ft += [f'### {val}', '']
            elif kind == 'ul': ft += [f'- {v}' for v in val] + ['']
            elif kind == 'ol': ft += [f'{i+1}. {v}' for i, v in enumerate(val)] + ['']
            elif kind == 'tip': ft += [f'Tip: {val}', '']
        ft += ['## FAQ'] + sum([[f'Q: {q}', f'A: {a}', ''] for q, a in g['faqs']], []) + ['']
    with open(os.path.join(OUT, 'llms-full.txt'), 'w') as f: f.write('\n'.join(ft))
    # ---- IndexNow key file (Bing, Yandex etc.)
    _k = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'indexnow_key.txt')).read().strip()
    with open(os.path.join(OUT, _k + '.txt'), 'w') as f: f.write(_k)
    with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
        f.write('User-agent: *\nAllow: /\n' + (f'Sitemap: {DOMAIN}/sitemap.xml\n' if DOMAIN else ''))
    if DOMAIN:
        _LM = {f'/guides/{g["slug"]}/': g['date'] for g in GUIDES}
        with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
            f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{DOMAIN}{u}</loc><lastmod>{_LM.get(u, BUILD_DATE)}</lastmod></url>' for u in urls) + '</urlset>\n')
    import schema
    from casestudies import CASES as _CASES
    schema.run(OUT, S, GUIDES, _CASES)
    print('pages:', 4 + len(S))

if __name__ == '__main__':
    build()
