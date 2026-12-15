import os, html, json, shutil
from services import S, CATS

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
BRAND = 'GHL Architects'
BOOK = '/book/'          # swap for your calendar link when ready
E = html.escape

I = {  # 24px stroke icons
 'sms':'<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>',
 'trend':'<path d="M3 17l6-6 4 4 8-8"/><path d="M14 7h7v7"/>',
 'share':'<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/>',
 'target':'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 'music':'<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
 'clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 'alert':'<path d="M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0z"/><path d="M12 9v4M12 17h.01"/>',
 'video':'<rect x="2" y="6" width="14" height="12" rx="2"/><path d="M16 10l6-3v10l-6-3z"/>',
 'image':'<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="9" cy="9" r="2"/><path d="M21 15l-5-5L5 21"/>',
 'pen':'<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/>',
 'settings':'<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 'kanban':'<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M8 7v7M12 7v4M16 7v9"/>',
 'workflow':'<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/><path d="M10 6.5h4a3 3 0 0 1 3 3V14"/>',
 'funnel':'<path d="M3 4h18l-7 8.5V19l-4 2v-8.5z"/>',
 'layout':'<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18M9 21V9"/>',
 'calendar':'<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18M8 15h2"/>',
 'book':'<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
 'cart':'<circle cx="9" cy="21" r="1"/><circle cx="20" cy="21" r="1"/><path d="M1 1h4l2.7 13.4a2 2 0 0 0 2 1.6h9.7a2 2 0 0 0 2-1.6L23 6H6"/>',
 'star':'<path d="M12 2l3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
 'chart':'<path d="M3 3v18h18"/><path d="M7 15l4-4 3 3 5-6"/>',
 'phone':'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 'chat':'<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>',
 'spark':'<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M19 17l.8 2.2L22 20l-2.2.8L19 23l-.8-2.2L16 20l2.2-.8z"/>',
 'whatsapp':'<path d="M3 21l1.7-5A8.5 8.5 0 1 1 8 19.3z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 .8a4 4 0 0 1-2-2l.8-1-1-2z"/>',
 'layers':'<path d="M12 2 2 7l10 5 10-5z"/><path d="m2 17 10 5 10-5M2 12l10 5 10-5"/>',
 'cloud':'<path d="M18 10h-1.3A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"/>',
 'brand':'<path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><circle cx="7" cy="7" r="1.5"/>',
 'palette':'<circle cx="13.5" cy="6.5" r="1"/><circle cx="17.5" cy="10.5" r="1"/><circle cx="8.5" cy="7.5" r="1"/><circle cx="6.5" cy="12.5" r="1"/><path d="M12 2a10 10 0 0 0 0 20c.9 0 1.7-.7 1.7-1.7 0-.4-.2-.8-.4-1.1-.3-.3-.5-.7-.5-1.1 0-.9.8-1.7 1.7-1.7h2A5.6 5.6 0 0 0 22 11c0-5-4.5-9-10-9z"/>',
 'rocket':'<path d="M4.5 16.5c-1.5 1.3-2 5-2 5s3.7-.5 5-2c.7-.8.7-2.1-.1-2.9a2.2 2.2 0 0 0-2.9-.1z"/><path d="M12 15l-3-3a22 22 0 0 1 2-3.9A12.9 12.9 0 0 1 22 2c0 2.7-.8 7.5-6 11a22.4 22.4 0 0 1-4 2z"/><path d="M9 12H4s.6-3 2-4c1.6-1.1 5 0 5 0M12 15v5s3-.6 4-2c1.1-1.6 0-5 0-5"/>',
 'code':'<path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/>',
 'shield':'<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
 'mail':'<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/>',
 'plug':'<path d="M12 22v-5M9 8V2M15 8V2M18 8v5a6 6 0 0 1-12 0V8z"/>',
 'move':'<path d="M5 12h14M13 6l6 6-6 6"/><path d="M3 5v14"/>',
 'copy':'<rect x="9" y="9" width="13" height="13" rx="2"/><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>',
 'search':'<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
 'user':'<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 'team':'<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 'cap':'<path d="M22 10 12 5 2 10l10 5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/>',
 'check':'<path d="M20 6 9 17l-5-5"/>',
 'arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>',
 'x':'<path d="M18 6 6 18M6 6l12 12"/>',
}
def ic(n, cls='ic'): return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'

TINT = {'build': ('#E5F4FF', '#0075E3'), 'ai': ('#FFEEE3', '#E05500'), 'agency': ('#F3F3FE', '#4A4FC4'),
        'deliver': ('#FFF5DC', '#B7790A'), 'connect': ('#ECF6DE', '#4F8A00'), 'support': ('#FCF1E1', '#C25A00'), 'grow': ('#FFEAF3', '#C2185B')}

LOGO = '<a class="logo" href="/" aria-label="GHL Architects home"><img src="/assets/logo.png" alt="GHL Architects" width="244" height="34"></a>'

CAT_BY_SLUG = {
 'dedicated-ghl-va':'m-va','white-label-fulfillment-team':'cat-va','training-consulting':'cat-va','gohighlevel-troubleshooting':'m-troubleshooting',
 'dashboard-theme-customization':'cat-theme','white-label-branding':'cat-theme','gohighlevel-snapshot-setup':'m-snapshots','saas-mode-setup':'m-saas',
 'client-onboarding-automation':'cat-va','custom-app-development':'cat-design','gohighlevel-vibe-coding':'m-vibe-coding',
 'gohighlevel-ai-agents':'m-ai-agents','ai-voice-agents':'m-voice-ai','conversation-ai-chatbots':'m-conversation-ai','ai-agent-studio':'cat-ai','whatsapp-integration':'cat-ai',
 'funnels-landing-pages':'m-funnels','ecommerce-payments-setup':'cat-funnel','memberships-courses-communities':'cat-funnel',
 'website-design':'cat-design','calendar-booking-setup':'cat-va','reputation-management':'cat-mail',
 'gohighlevel-email-deliverability':'m-deliverability','gohighlevel-a2p-registration':'m-a2p',
 'gohighlevel-sub-account-setup':'m-sub-account','crm-pipeline-setup':'cat-dashboard','reporting-dashboards':'cat-dashboard','workflow-automation':'m-workflow',
 'gohighlevel-integrations':'m-integrations','migration-to-gohighlevel':'cat-funnel','account-migration-transfer':'cat-dashboard',
 'gohighlevel-sms-marketing':'m-sms','gohighlevel-email-marketing':'m-email-marketing','gohighlevel-seo-services':'m-seo','gohighlevel-social-media-management':'m-social',
 'gohighlevel-facebook-ads':'m-meta-ads','gohighlevel-tiktok-ads':'m-tiktok-ads','gohighlevel-video-editing':'m-video-editing','gohighlevel-graphic-design':'m-graphic-design'}
def mascot(name, alt, cls='mascot', eager=False):
    return f'<img class="{cls}" src="/assets/{name}.webp" alt="{E(alt)}" {"" if eager else "loading=\"lazy\" "}decoding="async">'

CSS = r"""
:root{--navy:#0A1551;--navy2:#0C174E;--blue:#0099FF;--blue2:#0075E3;--orange:#FF6100;--orange2:#E85700;--gold:#FFB629;--green:#78BB07;
--cream:#FCF1E1;--lav:#F3F3FE;--sky:#E5F4FF;--text:#454E80;--mut:#6C73A8;--line:#E3E5F5;--bg:#fff}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font:400 17px/1.6 Figtree,system-ui,-apple-system,Segoe UI,sans-serif}
h1,h2,h3,h4{color:var(--navy);margin:0;line-height:1.18;font-weight:600;letter-spacing:-.01em}
a{color:var(--blue2)}img,svg{display:block}
.wrap{max-width:1180px;margin:0 auto;padding:0 20px}
.ic{width:22px;height:22px}
.eyebrow{display:inline-block;color:var(--orange);font-weight:600;font-size:15px;letter-spacing:.06em;text-transform:uppercase}
.btn{display:inline-flex;align-items:center;gap:8px;padding:14px 26px;border-radius:6px;font-weight:600;font-size:16px;text-decoration:none;border:2px solid transparent;transition:background .15s,transform .15s}
.btn .ic{width:18px;height:18px}
.btn--orange{background:var(--orange);color:#fff}.btn--orange:hover{background:var(--orange2)}
.btn--blue{background:var(--blue);color:#fff}.btn--blue:hover{background:var(--blue2)}
.btn--ghost{border-color:var(--line);color:var(--navy);background:#fff}.btn--ghost:hover{border-color:var(--navy)}
.btn--white{background:#fff;color:var(--navy)}.btn--white:hover{background:var(--cream)}
/* header */
.top{position:sticky;top:0;z-index:50;background:#fff;border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;height:68px;gap:16px}
.logo{white-space:nowrap;display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--navy);font-size:20px;letter-spacing:-.01em}
.logo img{height:34px;width:auto}
.nav{display:flex;align-items:center;gap:26px}
.nav a{color:var(--navy);text-decoration:none;font-size:15px;font-weight:500}.nav a:hover{color:var(--blue2)}
.nav .btn{color:#fff;padding:10px 18px;font-size:15px}
.nav .short{display:none}@media(max-width:480px){.nav .short{display:inline}}
.menu{display:none;background:none;border:0;color:var(--navy);padding:6px;cursor:pointer}
@media(max-width:860px){.nav a:not(.btn){display:none}.nav .btn{padding:9px 14px;font-size:14px}}
@media(max-width:480px){.logo img{height:28px}.nav .btn{white-space:nowrap}.nav .btn .full{display:none}}
/* hero */
.hero{padding:72px 0 56px;text-align:center}
.hero h1{font-size:clamp(34px,5.4vw,58px);max-width:920px;margin:14px auto 0}
.hero h1 em{font-style:normal;color:var(--orange)}
.hero p.lead{font-size:clamp(17px,2vw,20px);max-width:760px;margin:20px auto 0}
.cta-row{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:30px}
.ticks{display:flex;flex-wrap:wrap;gap:10px 24px;justify-content:center;margin:26px 0 0;padding:0;list-style:none;font-size:15px;color:var(--navy)}
.ticks li{display:flex;align-items:center;gap:7px}.ticks .ic{width:18px;height:18px;color:var(--green)}
/* hero board */
.board{max-width:1000px;margin:46px auto 0;display:grid;grid-template-columns:repeat(4,1fr);gap:14px;text-align:left}
.board a{display:flex;flex-direction:column;gap:10px;padding:18px;border-radius:12px;text-decoration:none;color:var(--navy);font-weight:600;font-size:15px;line-height:1.3;transition:transform .15s}
.board a:hover{transform:translateY(-3px)}
.board .bi{width:40px;height:40px;border-radius:50%;background:#fff;display:grid;place-items:center}
@media(max-width:760px){.board{grid-template-columns:repeat(2,1fr)}}
/* sections */
section{padding:80px 0}
.sec-cream{background:var(--cream)}.sec-lav{background:var(--lav)}.sec-navy{background:var(--navy);color:#C8CEED}
.sec-navy h2,.sec-navy h3{color:#fff}
.head{text-align:center;max-width:760px;margin:0 auto 44px}
.head h2{font-size:clamp(28px,3.6vw,42px);margin-top:10px}
.head p{margin:14px 0 0;font-size:18px}
/* cards */
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
@media(max-width:960px){.grid{grid-template-columns:repeat(2,1fr)}}@media(max-width:620px){.grid{grid-template-columns:1fr}}
.card{background:#fff;border:1px solid var(--line);border-radius:12px;padding:26px;display:flex;flex-direction:column;gap:10px;text-decoration:none;color:var(--text);transition:border-color .15s,box-shadow .15s,transform .15s}
a.card:hover{border-color:#C8CEED;box-shadow:0 14px 34px -18px rgba(10,21,81,.35);transform:translateY(-2px)}
.card h3{font-size:20px}
.card p{margin:0;font-size:16px}
.card .more{margin-top:auto;padding-top:8px;color:var(--blue2);font-weight:600;font-size:15px;display:flex;align-items:center;gap:6px}
.card .more .ic{width:16px;height:16px}
.badge{width:48px;height:48px;border-radius:50%;display:grid;place-items:center}
.cat{margin-top:56px}.cat:first-of-type{margin-top:0}
.cat-h{display:flex;align-items:baseline;gap:14px;flex-wrap:wrap;margin-bottom:20px;border-bottom:1px solid var(--line);padding-bottom:12px}
.cat-h h2{font-size:26px}.cat-h p{margin:0;color:var(--mut)}
/* steps */
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;counter-reset:s}
@media(max-width:860px){.steps{grid-template-columns:repeat(2,1fr)}}@media(max-width:520px){.steps{grid-template-columns:1fr}}
.step{position:relative;padding:26px;border-radius:12px;background:#fff;border:1px solid var(--line)}
.step:before{counter-increment:s;content:counter(s);display:grid;place-items:center;width:38px;height:38px;border-radius:50%;background:var(--orange);color:#fff;font-weight:700;margin-bottom:14px}
.step h3{font-size:19px}.step p{margin:8px 0 0;font-size:15.5px}
/* service page */
.crumbs{font-size:14px;color:var(--mut);padding-top:26px}.crumbs a{color:var(--mut);text-decoration:none}.crumbs a:hover{color:var(--blue2)}
.s-hero{padding:34px 0 64px}
.s-hero .wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:center}
@media(max-width:900px){.s-hero .wrap{grid-template-columns:1fr}}
.s-hero h1{font-size:clamp(32px,4.6vw,50px);margin-top:12px}
.s-hero p.lead{font-size:18.5px;margin:18px 0 0}
.s-hero .cta-row{justify-content:flex-start}
.panel{border-radius:16px;padding:28px;position:relative;overflow:hidden}
.panel h4{font-size:15px;text-transform:uppercase;letter-spacing:.06em;margin-bottom:14px}
.panel ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.panel li{display:flex;gap:10px;align-items:flex-start;background:#fff;border-radius:8px;padding:11px 14px;color:var(--navy);font-weight:500;font-size:15.5px;box-shadow:0 6px 16px -12px rgba(10,21,81,.4)}
.panel li .ic{flex:none;width:18px;height:18px;margin-top:3px}
.pains{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
@media(max-width:860px){.pains{grid-template-columns:1fr}}
.pain{background:#fff;border-radius:12px;padding:24px;border-top:4px solid var(--orange)}
.pain h3{font-size:18.5px}.pain p{margin:8px 0 0;font-size:15.5px}
.incl{display:grid;grid-template-columns:repeat(2,1fr);gap:12px 28px;list-style:none;padding:0;margin:0;max-width:900px;margin:0 auto}
@media(max-width:640px){.incl{grid-template-columns:1fr}}
.incl li{display:flex;gap:12px;align-items:flex-start;padding:14px 0;border-bottom:1px solid var(--line);color:var(--navy);font-weight:500}
.incl .ic{flex:none;width:22px;height:22px;color:#fff;background:var(--green);border-radius:50%;padding:4px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start}
@media(max-width:860px){.split{grid-template-columns:1fr}}
.who{list-style:none;padding:0;margin:18px 0 0;display:grid;gap:10px}
.who li{display:flex;gap:10px;align-items:center;font-weight:500;color:var(--navy)}
.who .dot{width:10px;height:10px;border-radius:50%;background:var(--blue);flex:none}
/* faq */
.faq{max-width:820px;margin:0 auto}
.faq details{background:#fff;border:1px solid var(--line);border-radius:10px;margin-bottom:10px}
.faq summary{cursor:pointer;list-style:none;padding:18px 22px;font-weight:600;color:var(--navy);display:flex;justify-content:space-between;gap:12px}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";color:var(--orange);font-size:22px;line-height:1}
.faq details[open] summary:after{content:"\2212"}
.faq details p{margin:0;padding:0 22px 20px}
/* cta band */
.band{text-align:center}
.band h2{font-size:clamp(28px,3.8vw,44px);color:#fff}
.band p{max-width:640px;margin:14px auto 0;font-size:18px}
.band .cta-row{margin-top:28px}
/* footer */
footer{padding:56px 0 30px;font-size:15px;border-top:1px solid var(--line)}
.fgrid{display:grid;grid-template-columns:1.4fr repeat(3,1fr);gap:32px}
@media(max-width:860px){.fgrid{grid-template-columns:1fr 1fr}}@media(max-width:520px){.fgrid{grid-template-columns:1fr}}
footer h4{font-size:16px;margin-bottom:14px}
footer ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}
footer a{color:var(--text);text-decoration:none}footer a:hover{color:var(--blue2)}
.legal{margin-top:40px;padding-top:20px;border-top:1px solid var(--line);font-size:13.5px;color:var(--mut);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
/* mascots */
.hero2{padding:56px 0 40px}
.hero2 .wrap{display:grid;grid-template-columns:1.05fr .95fr;gap:40px;align-items:center}
.hero2 h1{font-size:clamp(34px,5vw,56px);margin-top:14px}
.hero2 h1 em{font-style:normal;color:var(--orange)}
.hero2 p.lead{font-size:clamp(17px,2vw,20px);margin:20px 0 0}
.hero2 .cta-row,.hero2 .ticks{justify-content:flex-start}
.hero2 .art{position:relative}
.hero2 .art:before,.s-art:before{content:"";position:absolute;inset:8% 6% 4%;border-radius:50%;background:radial-gradient(circle,#FFE3CF 0,#F3F3FE 55%,transparent 72%);z-index:0}
.mascot{position:relative;z-index:1;width:100%;height:auto;max-width:520px;margin:0 auto}
.s-art{position:relative}
.s-art .mascot{max-width:440px}
@media(max-width:900px){.hero2 .wrap{grid-template-columns:1fr;text-align:center}.hero2 .cta-row,.hero2 .ticks{justify-content:center}.hero2 .art{max-width:420px;margin:0 auto}.s-art{max-width:340px;margin:0 auto}}
.band2 .wrap{display:grid;grid-template-columns:260px 1fr;gap:36px;align-items:center;text-align:left}
.band2 .cta-row{justify-content:flex-start}.band2 p{margin-left:0}
.band2 .mascot{max-width:260px}
@media(max-width:760px){.band2 .wrap{grid-template-columns:1fr;text-align:center}.band2 .cta-row{justify-content:center}.band2 p{margin:14px auto 0}.band2 .mascot{max-width:180px}}
/* book */
.bookbox{max-width:760px;margin:0 auto;background:#fff;border:1px solid var(--line);border-radius:16px;padding:32px;min-height:420px;display:grid;place-items:center;text-align:center}
"""

def head(title, desc, path):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{path}"><link rel="icon" href="/assets/favicon.png"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header class="top"><div class="wrap">{LOGO}
<nav class="nav"><a href="/services/">Services</a><a href="/#how">How it works</a><a href="/#faq">FAQ</a>
<a class="btn btn--orange" href="{BOOK}"><span>Book a<span class="full"> consultation</span><span class="short"> call</span></span></a></nav></div></header>
"""

def footer():
    cols = []
    for key, label, _ in CATS[:3]:
        items = ''.join(f'<li><a href="/services/{s["slug"]}/">{E(s["name"])}</a></li>' for s in S if s['cat'] == key)
        cols.append(f'<div><h4>{E(label)}</h4><ul>{items}</ul></div>')
    rest = ''.join(f'<li><a href="/services/{s["slug"]}/">{E(s["name"])}</a></li>' for s in S if s['cat'] in ('deliver', 'connect', 'support'))
    return f"""<footer><div class="wrap"><div class="fgrid">
<div>{LOGO}<p style="margin:16px 0 0;max-width:300px">GoHighLevel setup, automation, AI and support for agencies and businesses.</p>
<p style="margin:18px 0 0"><a class="btn btn--orange" href="{BOOK}">Book a consultation</a></p></div>
{cols[0]}<div><h4>{E(CATS[1][1])}</h4><ul>{''.join(f'<li><a href="/services/{s["slug"]}/">{E(s["name"])}</a></li>' for s in S if s['cat']=='ai')}{''.join(f'<li><a href="/services/{s["slug"]}/">{E(s["name"])}</a></li>' for s in S if s['cat']=='agency')}</ul></div>
<div><h4>More services</h4><ul>{rest}</ul></div>
</div><div class="legal"><span>© 2026 {BRAND}. All rights reserved.</span><span>GoHighLevel is a trademark of HighLevel, Inc. {BRAND} is an independent service provider.</span></div></div></footer>
</body></html>"""

def card(s):
    bg, fg = TINT[s['cat']]
    return (f'<a class="card" href="/services/{s["slug"]}/"><span class="badge" style="background:{bg};color:{fg}">{ic(s["icon"])}</span>'
            f'<h3>{E(s["name"])}</h3><p>{E(s["short"])}</p><span class="more">Learn more {ic("arrow")}</span></a>')

STEPS = [("Book a call", "Tell us what you need and how your business works. We'll ask the right questions."),
         ("Agree the scope", "You get a clear plan of what we'll build, how long it takes and what it costs, before we start."),
         ("We build and test", "We build inside your account and test every form, workflow and message end to end."),
         ("Handover and support", "You get a walkthrough of everything we built, and we stay on hand for changes.")]
def steps_html():
    return '<div class="steps">' + ''.join(f'<div class="step"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in STEPS) + '</div>'

def faq_html(faqs):
    return '<div class="faq">' + ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faqs) + '</div>'

def faq_ld(faqs):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}) + '</script>'

def band(title="Let's build your GoHighLevel system", text="Book a free consultation. We'll look at your setup, tell you what we'd do and give you a clear quote."):
    return f"""<section class="sec-navy band band2"><div class="wrap">{mascot('cat-wave','GHL Architects mascot waving hello')}<div><h2>{E(title)}</h2><p>{E(text)}</p>
<div class="cta-row"><a class="btn btn--orange" href="{BOOK}">Book a consultation {ic('arrow')}</a><a class="btn btn--white" href="/services/">See all services</a></div></div></div></section>"""

def write(path, content):
    d = os.path.join(OUT, path.strip('/'))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w').write(content)

HOME_FAQ = [
 ("Do you work inside my existing GoHighLevel account?", "Yes. We work in your account or your agency's sub-account, so everything we build stays yours."),
 ("Do you work with agencies as well as businesses?", "Yes. We build for business owners directly, and we work behind the scenes for agencies under their brand."),
 ("How much does it cost?", "Every project is scoped first. After a short call you get a clear quote and timeline before any work starts."),
 ("Can you fix a setup someone else built?", "Yes. We audit what's there, keep what works and rebuild what doesn't."),
 ("Do you offer ongoing support?", "Yes. You can book one-off projects or a monthly plan with a dedicated GoHighLevel specialist."),
]

def build():
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    shutil.copytree(os.path.join(os.path.dirname(__file__), 'assets'), os.path.join(OUT, 'assets'))
    # ---- home
    feat = ['gohighlevel-sub-account-setup', 'workflow-automation', 'ai-voice-agents', 'funnels-landing-pages',
            'saas-mode-setup', 'a2p-10dlc-registration', 'migration-to-gohighlevel', 'dedicated-ghl-va']
    bymap = {s['slug']: s for s in S}
    board = ''.join(f'<a href="/services/{k}/" style="background:{TINT[bymap[k]["cat"]][0]}"><span class="bi" style="color:{TINT[bymap[k]["cat"]][1]}">{ic(bymap[k]["icon"])}</span>{E(bymap[k]["name"])}</a>' for k in feat)
    cats = ''
    for key, label, blurb in CATS:
        cats += f'<div class="cat"><div class="cat-h"><h2>{E(label)}</h2><p>{E(blurb)}</p></div><div class="grid">{"".join(card(s) for s in S if s["cat"]==key)}</div></div>'
    home = head(f'{BRAND} | GoHighLevel Experts for Agencies & Businesses',
                'GoHighLevel setup, workflow automation, funnels, AI voice and chat agents, SaaS mode, A2P registration, migrations and monthly support.', '/') + f"""
<section class="hero2"><div class="wrap"><div>
<span class="eyebrow">GoHighLevel experts</span>
<h1>Every GoHighLevel service your business needs, <em>built right</em></h1>
<p class="lead">From account setup, funnels and automation to AI agents, SaaS mode and monthly support. One team that builds, tests and supports your whole GoHighLevel system.</p>
<div class="cta-row"><a class="btn btn--orange" href="{BOOK}">Book a consultation {ic('arrow')}</a><a class="btn btn--ghost" href="/services/">Explore services</a></div>
<ul class="ticks"><li>{ic('check')}Work inside your own account</li><li>{ic('check')}Clear scope and quote before we start</li><li>{ic('check')}Tested before handover</li></ul>
</div><div class="art">{mascot('cat-dashboard','GHL Architects mascot showing a CRM dashboard', eager=True)}</div></div>
<div class="wrap" style="display:block"><div class="board">{board}</div></div></section>
<section class="sec-cream"><div class="wrap"><div class="head"><span class="eyebrow">Services</span><h2>{len(S)} GoHighLevel services, one team</h2><p>Pick exactly what you need. Every service has its own page with what's included.</p></div>{cats}</div></section>
<section id="how"><div class="wrap"><div class="head"><span class="eyebrow">How it works</span><h2>Simple from first call to launch</h2></div>{steps_html()}</div></section>
<section class="sec-lav"><div class="wrap"><div class="head"><span class="eyebrow">Who we work with</span><h2>Built for businesses and the agencies that serve them</h2></div>
<div class="grid">
<div class="card"><span class="badge" style="background:#E5F4FF;color:#0075E3">{ic('user')}</span><h3>Business owners</h3><p>You want leads captured, followed up and booked without doing it all by hand. We set it up and keep it running.</p></div>
<div class="card"><span class="badge" style="background:#FFEEE3;color:#E05500">{ic('team')}</span><h3>Marketing agencies</h3><p>You need snapshots, client builds and extra hands. We work behind your brand as your GoHighLevel team.</p></div>
<div class="card"><span class="badge" style="background:#F3F3FE;color:#4A4FC4">{ic('cloud')}</span><h3>SaaS founders</h3><p>You're selling GoHighLevel as your own software. We handle SaaS mode, white-label, onboarding and custom apps.</p></div>
</div></div></section>
<section id="faq"><div class="wrap"><div class="head"><span class="eyebrow">FAQ</span><h2>Questions, answered</h2></div>{faq_html(HOME_FAQ)}</div></section>
{band()}{faq_ld(HOME_FAQ)}""" + footer()
    write('/', home)

    # ---- services hub
    hub = head(f'GoHighLevel Services | {BRAND}', f'All {len(S)} GoHighLevel services: setup, automation, funnels, AI, SaaS, deliverability, integrations and support.', '/services/') + f"""
<section class="hero" style="padding-bottom:40px"><div class="wrap"><span class="eyebrow">All services</span>
<h1>GoHighLevel services</h1><p class="lead">Everything we build, grouped by what it does for you. Open any service to see exactly what's included.</p></div></section>
<section style="padding-top:20px"><div class="wrap">{cats}</div></section>{band()}""" + footer()
    write('/services/', hub)

    # ---- service pages
    for s in S:
        bg, fg = TINT[s['cat']]
        catname = next(c[1] for c in CATS if c[0] == s['cat'])
        related = [x for x in S if x['cat'] == s['cat'] and x['slug'] != s['slug']][:3]
        if len(related) < 3: related += [x for x in S if x['slug'] not in {r['slug'] for r in related} | {s['slug']}][:3-len(related)]
        faqs = s['faqs'] + [("How long does it take?", "It depends on the scope. After a short call we give you a clear timeline before we start."),
                            ("What do you need from me?", "Access to your GoHighLevel account (or a user login), your branding and a quick call about how your business works.")]
        page = head(f'{s["name"]} | {BRAND}', s['short'], f'/services/{s["slug"]}/') + f"""
<div class="wrap crumbs"><a href="/">Home</a> / <a href="/services/">Services</a> / {E(s['name'])}</div>
<section class="s-hero"><div class="wrap"><div>
<span class="eyebrow">{E(catname)}</span><h1>{E(s['h1'])}</h1><p class="lead">{E(s['intro'])}</p>
<div class="cta-row"><a class="btn btn--orange" href="{BOOK}">Book a consultation {ic('arrow')}</a><a class="btn btn--ghost" href="#included">What's included</a></div></div>
<div class="s-art">{mascot(CAT_BY_SLUG.get(s['slug'],'cat-va'), 'GHL Architects mascot: '+s['name'], eager=True)}</div>
</div></section>
<section class="sec-cream"><div class="wrap"><div class="head"><span class="eyebrow">Sound familiar?</span><h2>The problems we fix</h2></div>
<div class="pains">{''.join(f'<div class="pain"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in s['pains'])}</div></div></section>
<section id="included"><div class="wrap"><div class="head"><span class="eyebrow">What's included</span><h2>Everything in {E(s['name'])}</h2><p>Each project is scoped to your business. These are the parts we typically cover.</p></div>
<ul class="incl">{''.join(f'<li>{ic("check")}{E(x)}</li>' for x in s['includes'])}</ul></div></section>
<section class="sec-lav"><div class="wrap split"><div><span class="eyebrow">Who it's for</span><h2 style="font-size:clamp(26px,3vw,36px);margin-top:10px">Is this right for you?</h2>
<ul class="who">{''.join(f'<li><span class="dot"></span>{E(x)}</li>' for x in s['who'])}</ul>
<p style="margin-top:22px"><a class="btn btn--blue" href="{BOOK}">Talk to us about your setup</a></p></div>
<div><span class="eyebrow">How it works</span><div style="margin-top:16px;display:grid;gap:12px;counter-reset:s">{''.join(f'<div class="step" style="padding:20px 22px"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in STEPS)}</div></div></div></section>
<section><div class="wrap"><div class="head"><span class="eyebrow">FAQ</span><h2>{E(s['name'])} questions</h2></div>{faq_html(faqs)}</div></section>
<section class="sec-cream"><div class="wrap"><div class="head"><span class="eyebrow">Related services</span><h2>Often paired with</h2></div><div class="grid">{''.join(card(r) for r in related)}</div></div></section>
{band(f'Ready to start your {s["name"]} project?')}{faq_ld(faqs)}""" + footer()
        write(f'/services/{s["slug"]}/', page)

    # ---- book
    book = head(f'Book a Consultation | {BRAND}', 'Book a free GoHighLevel consultation.', '/book/') + f"""
<section class="hero"><div class="wrap"><div style="max-width:200px;margin:0 auto 6px">{mascot('cat-mail','GHL Architects mascot holding an envelope', eager=True)}</div><span class="eyebrow">Free consultation</span><h1>Book a call with a GoHighLevel expert</h1>
<p class="lead">Pick a time. We'll go through your setup and goals, and you'll get a clear plan and quote afterwards.</p></div></section>
<section style="padding-top:0"><div class="wrap"><div class="bookbox"><!-- CALENDAR EMBED: paste your GoHighLevel booking widget code here -->
<p>Your booking calendar goes here.</p></div></div></section>""" + footer()
    write('/book/', book)
    print('pages:', 3 + len(S))

if __name__ == '__main__':
    build()
