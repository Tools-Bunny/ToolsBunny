#!/usr/bin/env python3
"""Static SEO and link checks; does not require a browser."""
from pathlib import Path
from bs4 import BeautifulSoup
import json, re, xml.etree.ElementTree as ET, sys
R=Path(__file__).resolve().parents[1]
errors=[]; counts={}; pages={}
for p in sorted(R.rglob('index.html')):
    s=BeautifulSoup(p.read_text(errors='ignore'),'html.parser')
    rel=str(p.relative_to(R)); pages['/'+str(p.parent.relative_to(R))+'/' if p.parent!=R else '/']=p
    if len(s.find_all('h1')) != 1: errors.append(f'{rel}: expected exactly one H1')
    title=s.title.get_text(' ',strip=True) if s.title else ''
    if not title: errors.append(f'{rel}: missing title')
    if len(title)>62: errors.append(f'{rel}: title is {len(title)} chars')
    desc=s.find('meta',attrs={'name':'description'})
    if not desc or not desc.get('content') or len(desc['content'])<60: errors.append(f'{rel}: missing/short meta description')
    if not s.find('link',rel='canonical'): errors.append(f'{rel}: missing canonical')
    ld=s.find('script',type='application/ld+json')
    if ld:
        try: json.loads(ld.string or ld.get_text())
        except Exception: errors.append(f'{rel}: invalid JSON-LD')
    if s.main: counts[rel]=len(s.main.get_text(' ',strip=True).split())
    text=s.get_text(' ',strip=True)
    if re.search(r'\bpilot\b',text,re.I): errors.append(f'{rel}: contains pilot wording')
    if re.search(r'within 60 seconds|within a minute',text,re.I): errors.append(f'{rel}: contains an absolute response-time claim')
    ids=[x.get('id') for x in s.find_all(id=True)]
    if len(ids)!=len(set(ids)): errors.append(f'{rel}: duplicate element IDs')
# Important SEO/commercial pages must have substantial main content.
required=['index.html','about/index.html','back-office-help-for-contractors/index.html','get-more-google-reviews-for-contractors/index.html','how-missed-call-text-back-works/index.html','lead-follow-up-service-areas-all-50-states/index.html','lead-follow-up-service-pricing/index.html','missed-call-text-back-faq-tcpa-rules/index.html','missed-call-text-back-for-contractors/index.html','missed-call-text-back-for-hvac-contractors/index.html','missed-call-text-back-for-plumbers/index.html','missed-call-text-back-for-roofers/index.html','past-customer-reactivation-campaigns/index.html','quote-and-invoice-follow-up-for-contractors/index.html','pool-pest-landscaping-lead-follow-up/index.html']
for rel in required:
    if counts.get(rel,0)<2000: errors.append(f'{rel}: only {counts.get(rel,0)} main-content words')
# Local links must resolve to a page or asset.
for p in R.rglob('*.html'):
    s=BeautifulSoup(p.read_text(errors='ignore'),'html.parser')
    for a in s.find_all('a',href=True):
        h=a['href']
        if not h.startswith('/') or h.startswith('/#') or h.startswith('/assets/'): continue
        target=R/h.lstrip('/')
        if h.endswith('/') or target.is_dir(): target=target/'index.html'
        if not target.exists(): errors.append(f'{p.relative_to(R)}: broken internal link {h}')
# Sitemap URLs must resolve.
try:
    root=ET.parse(R/'sitemap.xml').getroot()
    ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
    for loc in root.findall('.//s:loc',ns):
        url=loc.text or ''
        path=url.replace('https://toolsbunny.com/','')
        target=R/path
        if path.endswith('/'): target=target/'index.html'
        if not target.exists(): errors.append(f'sitemap URL missing: {url}')
except Exception as e: errors.append(f'sitemap parse error: {e}')
# The current nationwide pricing page must have exactly the three published plans and no location pricing controls.
ps=BeautifulSoup((R/'lead-follow-up-service-pricing'/'index.html').read_text(),'html.parser')
pt=ps.main.get_text(' ',strip=True)
for price in ('$199','$249','$399','$299','$349','$499'):
    if price not in pt: errors.append(f'pricing page missing {price}')
if ps.main.select_one('#tr') or ps.main.select_one('#loc'): errors.append('pricing page still has location/trade selector')
if re.search(r'California.{0,100}\$|\$[0-9,]+.{0,100}California',pt,re.I): errors.append('pricing page contains location-specific pricing')
# All rendered HTML must point to an existing JS bundle.
for p in R.rglob('*.html'):
    s=BeautifulSoup(p.read_text(errors='ignore'),'html.parser')
    for sc in s.find_all('script',src=True):
        src=sc['src']
        if src.startswith('/assets/') and not (R/src.lstrip('/')).exists(): errors.append(f'{p.relative_to(R)}: missing asset {src}')
print('ToolsBunny static audit')
print(f'Pages checked: {len(counts)}')
print(f'Core SEO pages over 2,000 words: {sum(counts.get(x,0)>=2000 for x in required)}/{len(required)}')
print('Main content word counts:')
for rel,n in sorted(counts.items()): print(f'  {n:4d}  {rel}')
if errors:
    print(f'\nFAILED: {len(errors)} issue(s)')
    for e in errors: print(' -',e)
    sys.exit(1)
print('\nPASS: metadata, canonical tags, JSON-LD, links, sitemap, pricing and content depth checks.')
