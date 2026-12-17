#!/usr/bin/env python3
"""Checks how many queries from the matrix are covered by the built pages.
    python3 build/coverage.py [matrix.xlsx]
A query counts as covered when every meaningful word (simple stemming) appears on its target page, or, for local
queries, the place name appears on /areas/ and the service words appear on the trade page. Token presence is a
rough proxy for topical coverage, not proof of ranking."""
import re,sys,os,html,collections
import openpyxl
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
X=sys.argv[1] if len(sys.argv)>1 else R+'/build/data/ToolsBunny_Search_Query_Matrix.xlsx'
STOP=set('a an the for of and in on to by is are do does how what when should my our your with at from or vs it i'.split())
def stem(w):
    for a,b in(('ies','y'),('ing',''),('ed',''),('ers',''),('er',''),('ion','')):
        if w.endswith(a) and len(w)-len(a)>=3: return w[:-len(a)]+b
    if re.search(r'(ss|x|ch|sh)es$',w): return w[:-2]
    if w.endswith('s') and not w.endswith('ss') and len(w)>3: return w[:-1]
    return w
def toks(t): return {stem(w) for w in re.findall(r"[a-z0-9]+",t.lower().replace("'",'')) if w not in STOP}
def page_text(slug):
    f=R+('/index.html' if slug=='/' else slug+'index.html')
    if not os.path.exists(f): return set()
    h=open(f,encoding='utf8').read()
    h=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S); h=re.sub(r'<[^>]+>',' ',h); return toks(html.unescape(h))
SLUG={'Roofing':'roofing','HVAC':'hvac','Plumbing':'plumbing','Solar installers':'solar','Pest control':'pest-control','Pool service':'pool-service','Landscaping & snow removal':'landscaping','Water & mold restoration':'restoration','Foundation repair':'foundation-repair','Remodeling':'remodeling'}
ws=openpyxl.load_workbook(X,read_only=True)['Queries']; rows=list(ws.iter_rows(values_only=True)); H=rows[0]; ix={h:i for i,h in enumerate(H)}
cache={}
def pt(s):
    if s not in cache: cache[s]=page_text(s)
    return cache[s]
stats=collections.Counter(); miss=[]
for r in rows[1:]:
    q,biz,loc,pg,grp=r[ix['Query']],r[ix['Business']],r[ix['Location']],r[ix['Target page']],r[ix['Pattern group']]
    if not q: continue
    page='/'+SLUG[biz]+'/' if biz in SLUG and pg in('/pool-pest-landscaping-lead-follow-up/','/remodeling-lead-follow-up/','/water-and-mold-restoration-lead-response/','/solar-quote-follow-up-service/','/missed-call-text-back-for-roofers/','/missed-call-text-back-for-hvac-contractors/','/missed-call-text-back-for-plumbers/') else pg
    if grp.startswith('Local'):
        trade=pt('/'+SLUG[biz]+'/'); place=pt('/lead-follow-up-service-areas-all-50-states/')
        qt=toks(q); lt=toks(loc.replace(',',' '))
        ok=(qt-lt)<=trade and lt<=place
    else:
        ok=toks(q)<=pt(page) or toks(q)<=(pt(page)|pt('/'+SLUG.get(biz,'x')+'/'))
    stats[(grp,ok)]+=1
    if not ok and not grp.startswith('Local'): miss.append((q,page,sorted(toks(q)-pt(page))))
g=sorted({k[0] for k in stats})
tot=0;cov=0
for k in g:
    a,b=stats[(k,True)],stats[(k,False)]; tot+=a+b; cov+=a; print(f'{k:26} covered {a:5} / {a+b:5}  ({100*a/(a+b):.0f}%)')
print(f'{"TOTAL":26} covered {cov:5} / {tot:5}  ({100*cov/tot:.0f}%)')
if '-v' in sys.argv or True:
    for m in miss[:int(os.environ.get('SHOW','40'))]: print('MISS',m)
