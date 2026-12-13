"""Site-wide schema pass.

Runs after every page is written. For each indexable page it collects the page-specific
JSON-LD nodes the templates already emit (Service, Article, BreadcrumbList, FAQPage, AboutPage),
removes the separate <script> blocks, and writes ONE connected @graph per page:

  Organization (#organization) <- WebSite (#website) <- WebPage (url#webpage) <- page entities

Rules followed (Google Search Central):
- Organization + WebSite (site name) on the home page; consistent @ids everywhere.
- Structured data only describes content visible on the page.
- No Review / AggregateRating markup: reviews of a business on its own site are "self-serving"
  and not shown for Organization/LocalBusiness.
- FAQPage kept as valid schema.org (no rich result expected; still helps machines read the page).
"""
import glob, html, json, os, re

D = 'https://ghlarchitects.com'
AREAS = [{"@type": "Country", "name": n} for n in ("United States", "United Kingdom", "Canada", "Australia", "United Arab Emirates")]
SCAT = {}
ORG = D + '/#organization'
SITE = D + '/#website'
PERSON = D + '/about/#mukashif-muzaffar'
LOGO = D + '/#logo'
LANG = 'en-US'
SKIP = {'/404.html', '/thank-you/', '/welcome/', '/booked/'}

SAME_AS = ['https://www.facebook.com/ghl.architects/', 'https://www.instagram.com/ghl.architects/',
           'https://www.linkedin.com/company/ghl-architects']
KNOWS = ['GoHighLevel', 'HighLevel', 'CRM setup', 'Marketing automation', 'Workflow automation', 'Sales funnels',
         'Conversation AI', 'Voice AI', 'A2P 10DLC registration', 'Email deliverability', 'SaaS Mode',
         'Snapshots', 'API and webhook integrations', 'Client App Builder', 'AI Studio']
CREDS = ['HighLevel Certified Admin', 'AI Voice Skills Badge', 'AI Employee Skills Badge', 'Funnel Builder Skills Badge',
         'A2P Skills Badge', 'WhatsApp Skills Badge', 'AI Tech Stack Skills Badge', 'Local Hero Skills Badge']


def _meta(h, prop, attr='property'):
    m = re.search(rf'<meta {attr}="{re.escape(prop)}" content="([^"]*)"', h)
    return html.unescape(m.group(1)) if m else None


def org_node(services, full):
    n = {"@type": "Organization", "@id": ORG, "name": "GHL Architects", "url": D + "/"}
    if not full:
        return n
    n.update({
        "alternateName": "GHLArchitects",
        "description": "GoHighLevel experts for CRM setup, workflow automation, funnels, AI agents, SaaS Mode and ongoing support for agencies and businesses.",
        "logo": {"@type": "ImageObject", "@id": LOGO, "url": D + "/assets/icon-512.png", "contentUrl": D + "/assets/icon-512.png",
                 "width": 512, "height": 512, "caption": "GHL Architects"},
        "image": {"@id": LOGO},
        "email": "hello@ghlarchitects.com",
        "telephone": "+1-725-327-1106",
        "contactPoint": [{"@type": "ContactPoint", "contactType": "sales", "telephone": "+1-725-327-1106",
                          "email": "hello@ghlarchitects.com", "availableLanguage": ["English"], "url": D + "/book/"},
                         {"@type": "ContactPoint", "contactType": "customer support", "email": "hello@ghlarchitects.com",
                          "availableLanguage": ["English"]}],
        "sameAs": SAME_AS,
        "founder": {"@id": PERSON},
        "knowsAbout": KNOWS,
        "areaServed": AREAS,
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "GoHighLevel services", "itemListElement": [
            {"@type": "OfferCatalog", "name": cname, "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "@id": f'{D}/services/{s["slug"]}/#service',
                                                    "name": s["name"], "url": f'{D}/services/{s["slug"]}/'}} for s in services if (s["cat"] == "grow") == grow]}
            for cname, grow in (("Build & automate in GoHighLevel", False), ("Marketing & growth on GoHighLevel", True))]},
    })
    return n


def site_node():
    return {"@type": "WebSite", "@id": SITE, "url": D + "/", "name": "GHL Architects",
            "alternateName": ["GHLArchitects", "ghlarchitects.com"],
            "description": "GoHighLevel setup, automation, AI and support for agencies and businesses.",
            "publisher": {"@id": ORG}, "inLanguage": LANG}


def person_node(full):
    n = {"@type": "Person", "@id": PERSON, "name": "Mukashif Muzaffar", "url": D + "/about/"}
    if full:
        n.update({"jobTitle": "Founder", "worksFor": {"@id": ORG},
                  "description": "Digital marketing specialist and founder of GHL Architects, building marketing operating systems on GoHighLevel.",
                  "award": ["Top Rated Plus on Upwork", "HighLevel Certified Admin"],
                  "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": c,
                                     "credentialCategory": "certification" if 'Certified' in c else "badge",
                                     "recognizedBy": {"@type": "Organization", "name": "HighLevel", "url": "https://www.gohighlevel.com/"}}
                                    for c in CREDS],
                  "knowsAbout": KNOWS})
    return n


def _crumbs(url, name, items=None):
    items = items or [("Home", D + "/"), (name, url)]
    return {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def run(out, services, guides, cases):
    for _s in services:
        SCAT[f'/services/{_s["slug"]}/'] = "Marketing & growth on GoHighLevel" if _s["cat"] == "grow" else "GoHighLevel services"
    svc_urls = {f'{D}/services/{s["slug"]}/' for s in services}
    sname = {s["slug"]: s["name"] for s in services}
    topic = {f'/guides/{x["slug"]}/': x['service'] for x in guides}
    topic.update({f'/case-studies/{c["slug"]}/': c['service'] for c in cases})
    for path in glob.glob(os.path.join(out, '**', '*.html'), recursive=True):
        rel = '/' + os.path.relpath(path, out).replace('index.html', '')
        if rel in SKIP:
            continue
        h = open(path).read()
        if 'noindex' in (re.search(r'<meta name="robots"[^>]*>', h) or [''])[0]:
            continue
        old = []
        for s in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            d = json.loads(s)
            for n in d.get('@graph', [d]):
                n.pop('@context', None)
                old.append(n)
        h = re.sub(r'<script type="application/ld\+json">.*?</script>', '', h, flags=re.S)

        url = (_meta(h, 'og:url') or D + rel)
        title = html.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1))
        desc = _meta(h, 'description', 'name') or ''
        img = _meta(h, 'og:image')
        home = rel == '/'
        g = [org_node(services, home or rel == '/about/'), site_node()]

        # page type
        ptype = "WebPage"
        if rel == '/about/': ptype = "AboutPage"
        elif rel == '/book/': ptype = "ContactPage"
        elif rel in ('/services/', '/guides/', '/case-studies/'): ptype = "CollectionPage"
        page = {"@type": ptype, "@id": url + "#webpage", "url": url, "name": title, "description": desc,
                "isPartOf": {"@id": SITE}, "inLanguage": LANG}
        if img:
            page["primaryImageOfPage"] = {"@type": "ImageObject", "@id": url + "#primaryimage", "url": img, "width": 1200, "height": 630}
            page["image"] = {"@id": url + "#primaryimage"}
        if home or ptype in ("AboutPage", "ContactPage"):
            page["about"] = {"@id": ORG}
        g.append(page)

        has_crumb = False
        for n in old:
            t = n.get('@type')
            if t == 'BreadcrumbList':
                n['@id'] = url + '#breadcrumb'; has_crumb = True; g.append(n)
            elif t == 'Service':
                n.update({"@id": url + "#service", "provider": {"@id": ORG}, "mainEntityOfPage": {"@id": url + "#webpage"},
                          "areaServed": AREAS, "audience": {"@type": "BusinessAudience", "audienceType": "Agencies and businesses using GoHighLevel"},
                          "termsOfService": D + "/terms/", "category": SCAT.get(rel, "GoHighLevel services"),
                          "availableChannel": {"@type": "ServiceChannel", "serviceUrl": D + "/book/", "availableLanguage": "English"}})
                if img: n["image"] = img
                page["mainEntity"] = {"@id": url + "#service"}
                g.append(n)
            elif t == 'Article':
                n.update({"@id": url + "#article", "isPartOf": {"@id": url + "#webpage"}, "mainEntityOfPage": {"@id": url + "#webpage"},
                          "author": {"@type": "Organization", "@id": ORG, "name": "GHL Architects", "url": D + "/"},
                          "publisher": {"@id": ORG}, "inLanguage": LANG})
                n.setdefault("datePublished", "2026-12-09"); n.setdefault("dateModified", n["datePublished"])
                n.pop('url', None)
                if img: n["image"] = [img]
                ab = n.get('about')
                # link guide/case study to its service page when we can resolve it
                su = f'{D}/services/{topic.get(rel, "")}/'
                if su in svc_urls:
                    n["about"] = {"@type": "Service", "@id": su + "#service", "name": sname[topic[rel]], "url": su}
                elif isinstance(ab, str):
                    n["about"] = {"@type": "Thing", "name": ab}
                page["mainEntity"] = {"@id": url + "#article"}
                g.append(n)
            elif t == 'FAQPage':
                n.update({"@id": url + "#faq", "isPartOf": {"@id": url + "#webpage"}, "url": url, "inLanguage": LANG})
                g.append(n)
            elif t == 'AboutPage':
                pass  # replaced by our AboutPage + Person nodes
            elif t == 'Organization':
                pass  # replaced by the full Organization node
        if not home and not has_crumb:
            short = title.split(' | ')[0].split(' – ')[0]
            g.append(_crumbs(url, short))
            has_crumb = True
        if has_crumb:
            page["breadcrumb"] = {"@id": url + "#breadcrumb"}

        if rel == '/about/':
            page["mainEntity"] = {"@id": ORG}
            g.append(person_node(True))
        elif home:
            g.append(person_node(False))

        # hub pages: ItemList of what's on them
        lists = {'/services/': [(s["name"], f'{D}/services/{s["slug"]}/') for s in services],
                 '/guides/': [(x["title"], f'{D}/guides/{x["slug"]}/') for x in guides],
                 '/case-studies/': [(c["title"], f'{D}/case-studies/{c["slug"]}/') for c in cases]}
        if rel in lists:
            g.append({"@type": "ItemList", "@id": url + "#itemlist", "numberOfItems": len(lists[rel]),
                      "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": u} for i, (n, u) in enumerate(lists[rel])]})
            page["mainEntity"] = {"@id": url + "#itemlist"}

        blob = json.dumps({"@context": "https://schema.org", "@graph": g}, ensure_ascii=False).replace('</', '<\\/')
        h = h.replace('</head>', f'<script type="application/ld+json">{blob}</script></head>', 1)
        open(path, 'w').write(h)
