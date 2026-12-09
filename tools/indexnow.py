"""Ping IndexNow (set INDEXNOW_ALL=1, or put [indexnow-all] in the commit message, to send every page) with the pages that changed in the last push.
Usage: python3 tools/indexnow.py <before_sha> <after_sha>   (or no args = changed in last commit)"""
import os, sys, json, subprocess, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = 'https://ghlarchitects.com'
KEY = open(os.path.join(ROOT, 'src', 'indexnow_key.txt')).read().strip()
before = sys.argv[1] if len(sys.argv) > 1 and set(sys.argv[1]) != {'0'} else 'HEAD~1'
after = sys.argv[2] if len(sys.argv) > 2 else 'HEAD'
ALL = os.environ.get('INDEXNOW_ALL') == '1'
files = subprocess.run(['git', 'diff', '--name-only', before, after, '--', 'site/'], cwd=ROOT, capture_output=True, text=True).stdout.split()
sitemap = open(os.path.join(ROOT, 'site', 'sitemap.xml')).read()
urls = []
for f in files:
    rel = f[len('site/'):]
    if rel.endswith('index.html'): u = DOMAIN + '/' + rel[:-len('index.html')]
    elif rel in ('llms.txt', 'llms-full.txt'): u = DOMAIN + '/' + rel
    else: continue
    if u.endswith('.txt') or f'<loc>{u}</loc>' in sitemap: urls.append(u)
if ALL:
    import re
    urls = re.findall(r'<loc>(.*?)</loc>', sitemap) + [DOMAIN + '/llms.txt', DOMAIN + '/llms-full.txt']
urls = sorted(set(urls))
if not urls: print('IndexNow: nothing changed'); sys.exit(0)
body = json.dumps({'host': 'ghlarchitects.com', 'key': KEY, 'keyLocation': f'{DOMAIN}/{KEY}.txt', 'urlList': urls}).encode()
req = urllib.request.Request('https://api.indexnow.org/indexnow', data=body, headers={'Content-Type': 'application/json; charset=utf-8'})
try:
    r = urllib.request.urlopen(req, timeout=30); print('IndexNow', r.status, len(urls), 'URLs'); print('\n'.join(urls))
except urllib.error.HTTPError as e:
    print('IndexNow error', e.code, e.read()[:300]); sys.exit(0 if e.code in (202,) else 1)
