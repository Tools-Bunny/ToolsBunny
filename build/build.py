#!/usr/bin/env python3
"""Builds the whole site from build/src into the repo root.

    python3 build/build.py

Needs: python3, playwright (with chromium). Steps:
  1. hash and write assets/app.<hash>.css|js (cache-forever filenames)
  2. render every page with a headless browser (so the HTML works without JS and for SEO)
  3. write per-page head: title, description, canonical, Open Graph, Twitter, JSON-LD
  4. write sitemap.xml and robots.txt
Edit page text in build/src/app.js, titles/descriptions in build/src/pages.json,
legal name/address/phone in config.js.
"""
import os,re,json,hashlib,glob,http.server,threading,socketserver,datetime,html,functools,shutil
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));S=R+'/build/src'
SITE='https://toolsbunny.com'
TODAY=datetime.date.today().isoformat()
pages=json.load(open(S+'/pages.json'))
SL=json.load(open(S+'/slugs.json'))  # page key -> long-tail URL slug
P=lambda k:SL.get(k,k)
esc=lambda s:html.escape(s,quote=True)

# 1. assets
for f in glob.glob(R+'/assets/app.*.css')+glob.glob(R+'/assets/app.*.js'): os.remove(f)
out={}
for ext in('css','js'):
    data=open(f'{S}/app.{ext}','rb').read();h=hashlib.sha256(data).hexdigest()[:10]
    name=f'app.{h}.{ext}';open(f'{R}/assets/{name}','wb').write(data);out[ext]='/assets/'+name

header_pre=open(S+'/header_pre.html').read().replace('id="burger" aria-expanded="false"','id="burger" aria-expanded="false" aria-controls="nav"')
def shell(k,head,nav='',app='',foot='',extra=''):
    robots='<meta name="robots" content="noindex">' if k=='404' else ''
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
{head}
<link rel="stylesheet" href="{out['css']}">
</head>
<body data-page="{k}">
<a class="skip" href="#app">Skip to content</a>
<header>
{header_pre}
<nav id="nav" aria-label="Main">{nav}</nav></div>
</header>
<noscript><p class="w" style="padding-top:16px">Some tools on this site (demo, calculator, pricing, contact form) need JavaScript. You can always email <a href="mailto:hello@toolsbunny.com">hello@toolsbunny.com</a>.</p></noscript>
<main class="w" id="app" tabindex="-1" style="padding-top:24px;min-height:60vh">{app}</main>
<footer><div class="w g" id="foot">{foot}</div></footer>
<script src="/config.js"></script>
{extra}<script src="{out['js']}"></script>
</body></html>
'''
def url(k): return SITE+('/' if k=='home' else f'/{P(k)}/')
def basic_head(k):
    p=pages[k];rb='<meta name="robots" content="noindex">' if k=='404' else ''
    return f'<title>{esc(p["title"])}</title><meta name="description" content="{esc(p["desc"])}">{rb}'

# 2. prerender
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def translate_path(self,path):
        path=path.split('?')[0].split('#')[0];p=R+path
        return p+'index.html' if p.endswith('/') else p
srv=socketserver.TCPServer(('127.0.0.1',0),functools.partial(Q));port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
rendered={}
tmp=R+'/_render'
os.makedirs(tmp,exist_ok=True)
with sync_playwright() as pw:
    chrome=shutil.which('chromium') or shutil.which('chromium-browser')
    b=pw.chromium.launch(executable_path=chrome) if chrome else pw.chromium.launch();ctx=b.new_context();ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(f'http://127.0.0.1:{port}') else r.abort())
    for k in pages:
        open(f'{tmp}/{k}.html','w').write(shell(k,basic_head(k),extra='<script src="/build/src/content.js"></script>\n'))
        pg=ctx.new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto(f'http://127.0.0.1:{port}/_render/{k}.html');pg.wait_for_function('document.getElementById("foot").children.length>0')
        assert not errs,(k,errs)
        r=pg.evaluate('''()=>({nav:document.getElementById("nav").innerHTML,app:document.getElementById("app").innerHTML,foot:document.getElementById("foot").innerHTML,
          faq:[...document.querySelectorAll("#app details")].map(d=>[d.querySelector("summary").textContent,d.querySelector("p").textContent])})''')
        rendered[k]=r;pg.close()
    b.close()
srv.shutdown()
import shutil;shutil.rmtree(tmp)

# 3. final pages
ORG={"@type":"Organization","@id":SITE+"/#org","name":"ToolsBunny","url":SITE+"/","logo":{"@type":"ImageObject","url":SITE+"/assets/logo.png","width":512,"height":512},
 "description":pages['home']['desc'],"email":"hello@toolsbunny.com","areaServed":{"@type":"Country","name":"United States"},
 "contactPoint":{"@type":"ContactPoint","contactType":"sales","email":"hello@toolsbunny.com","areaServed":"US","availableLanguage":"en"}}
cfg=open(R+'/config.js').read()
m=re.search(r'TB_PHONE\s*=\s*"([^"]+)"',cfg)
if m: ORG["telephone"]=m.group(1)
def jsonld(k):
    p=pages[k];g=[ORG,{"@type":"WebSite","@id":SITE+"/#site","url":SITE+"/","name":"ToolsBunny","publisher":{"@id":SITE+"/#org"},"inLanguage":"en-US"}]
    g.append({"@type":"WebPage","@id":url(k)+"#page","url":url(k),"name":p["title"],"description":p["desc"],"isPartOf":{"@id":SITE+"/#site"},"inLanguage":"en-US"})
    if k!='home':g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"},{"@type":"ListItem","position":2,"name":p["name"],"item":url(k)}]})
    if p['kind'] in('service','industry'):
        g.append({"@type":"Service","@id":url(k)+"#service","name":p["title"].split(' | ')[0],"description":p["desc"],"url":url(k),"provider":{"@id":SITE+"/#org"},"areaServed":{"@type":"Country","name":"United States"},"serviceType":p["name"]})
    if rendered[k]['faq']:
        g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in rendered[k]['faq']]})
    return json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
def full_head(k):
    p=pages[k];t=esc(p['title']);d=esc(p['desc']);u=url(k);img=SITE+'/assets/og.png'
    h=[f'<title>{t}</title>',f'<meta name="description" content="{d}">']
    if k=='404': h.append('<meta name="robots" content="noindex">')
    else:
        h+=[f'<link rel="canonical" href="{u}">','<meta name="robots" content="index,follow,max-image-preview:large">']
    h+=['<meta name="theme-color" content="#2b2540">','<meta property="og:site_name" content="ToolsBunny">','<meta property="og:locale" content="en_US">','<meta property="og:type" content="website">',
        f'<meta property="og:title" content="{t}">',f'<meta property="og:description" content="{d}">',f'<meta property="og:url" content="{u}">',
        f'<meta property="og:image" content="{img}">','<meta property="og:image:width" content="1200">','<meta property="og:image:height" content="630">','<meta property="og:image:alt" content="ToolsBunny: Miss the call. Still win the job.">',
        '<meta name="twitter:card" content="summary_large_image">',f'<meta name="twitter:title" content="{t}">',f'<meta name="twitter:description" content="{d}">',f'<meta name="twitter:image" content="{img}">',
        '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">','<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">','<link rel="manifest" href="/assets/manifest.webmanifest">',
        f'<script type="application/ld+json">{jsonld(k)}</script>']
    return '\n'.join(h)
for k in pages:
    r=rendered[k];dest=R+('/index.html' if k=='home' else '/404.html' if k=='404' else f'/{P(k)}/index.html')
    os.makedirs(os.path.dirname(dest),exist_ok=True)
    open(dest,'w').write(re.sub(r'href="/([a-z-]+)/',lambda m:f'href="/{P(m[1])}/',shell(k,full_head(k),r['nav'],r['app'],r['foot'])))
for _o,_n in SL.items():
    if _o!=_n and os.path.isdir(R+'/'+_o): shutil.rmtree(R+'/'+_o)
# the old /admin/ page moved to /back-office/ (see _redirects)
if os.path.isdir(R+'/admin'): shutil.rmtree(R+'/admin')

# 4. sitemap + robots
urls=[k for k in pages if k!='404']
open(R+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{url(k)}</loc><lastmod>{TODAY}</lastmod></url>\n' for k in urls)+'</urlset>\n')
open(R+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nDisallow: /build/\n\nSitemap: {SITE}/sitemap.xml\n')
if 'TB_LEGAL_NAME' not in cfg or re.search(r'TB_LEGAL_NAME\s*=\s*""',cfg): print('NOTE: set TB_LEGAL_NAME / TB_ADDRESS in config.js, then rebuild, so Privacy and Terms name your company.')
print('built',len(pages),'pages')
