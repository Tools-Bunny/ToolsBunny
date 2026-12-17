import re,json
p='/home/claude/tb/build/src/app.js'
js=open(p).read()
def rep(old,new,count=1):
    global js
    assert js.count(old)>=1,('missing',old[:60])
    js=js.replace(old,new) if count==0 else js.replace(old,new,count)

# A. config
rep('// EDIT THESE TWO\nconst FORM_ENDPOINT=window.TB_ENDPOINT||"", EMAIL="hello@toolsbunny.com";',
'''/* Site settings live in /config.js (endpoint, legal name, address, phone). */
const FORM_ENDPOINT=window.TB_ENDPOINT||"", EMAIL="hello@toolsbunny.com";
const LEGAL=window.TB_LEGAL_NAME||"ToolsBunny", ADDR=window.TB_ADDRESS||"", PHONE=window.TB_PHONE||"", LAW=window.TB_GOVERNING_LAW||"";
const UPDATED="December 17, 2026", GA="G-KWDTFRL31N";
const PAGE=document.body.dataset.page;
/* old single-page links like /#reply -> /reply/ (not on /demo/, which uses the hash for its tabs) */
(()=>{const k=location.hash.slice(1),R=["reply","followup","recall","reviews","back-office","roofing","hvac","plumbing","solar","outdoor","restoration","remodeling","demo","calculator","writer","pricing","how","about","faq","contact","privacy","terms"];
const to=k==="admin"?"back-office":k;if(PAGE!=="demo"&&PAGE!==to&&R.includes(to))location.replace("/"+to+"/")})();''')
rep('const PAGE=document.body.dataset.page;\ninit[PAGE]?.();closeAll();','init[PAGE]?.();closeAll();')

# C. rename S key
rep('admin:["🗂️","Back-office admin"','"back-office":["🗂️","Back-office admin"')

# E. pricing data
m=re.search(r'const PR=(\[.*?\]\]);',js,re.S)
PR=json.loads(m.group(1))
out={}
for st,tr,*v in PR:
    tr='Landscaping and snow removal' if tr in('Landscaping','Snow removal and landscaping') else tr
    L=out.setdefault(tr,[None,None])
    if st=='California': L[1]=v
    elif L[0] is None: L[0]=v
    else: assert L[0]==v,(st,tr,v,L[0])
for tr,L in out.items():
    if L[1]==L[0]: L[1]=None
newPR='const PR='+json.dumps({k:[x for x in v] for k,v in out.items()},ensure_ascii=False,separators=(',',':'))+';'
js=js.replace(m.group(0),newPR)
i=js.find('pricing(){'); j=js.find('\n',i)
js=js[:i]+'''pricing(){const show=()=>{const L=PR[$("tr").value],p=$("loc").value==="CA"&&L[1]||L[0];$("q").innerHTML=`<h3>Your range</h3>Setup, one time<div class="big">${rg(p[0],p[1])}</div>Monthly<div class="big">${rg(p[2],p[3])}</div><p>Plus ${usd(p[4])} per booked appointment</p><a class="btn c" href="/contact/">Start free pilot</a>`};$("tr").innerHTML=opt(Object.keys(PR));$("tr").onchange=show;$("loc").onchange=show;show()},'''+js[j:]
rep('<label for="loc">State</label><select id="loc"></select><label for="tr">Trade</label><select id="tr"></select>',
 '<label for="tr">Trade</label><select id="tr"></select><label for="loc">Location</label><select id="loc"><option value="US">Anywhere in the US except California</option><option value="CA">California</option></select>')
rep('Price ranges in USD. Final quotes depend on scope.','Price ranges in USD. Prices are the same in every state except California, where roofing and solar cost more. Final quotes depend on scope.')
assert 'rg(p[2],p[3])' not in js.split('pricing(){')[0]

# G. consent + GA + a11y helpers appended before init
helpers=r'''
/* ---- analytics consent: Google Analytics loads only after "Accept" ---- */
const ck={get(){try{return localStorage.getItem("tb_consent")}catch(e){return null}},set(v){try{localStorage.setItem("tb_consent",v)}catch(e){}}};
function loadGA(){if(window.__ga)return;window.__ga=1;window["ga-disable-"+GA]=false;window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag("js",new Date());gtag("config",GA,{anonymize_ip:true});const s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id="+GA;document.head.appendChild(s)}
function banner(){if($("cb"))return;const b=document.createElement("div");b.id="cb";b.setAttribute("role","region");b.setAttribute("aria-label","Cookie notice");
b.innerHTML='<p>We use Google Analytics cookies to see which pages help visitors. They stay off unless you accept. <a href="/privacy/#analytics">Details</a></p><div><button class="btn" data-ck="no">Decline</button><button class="btn c" data-ck="yes">Accept</button></div>';document.body.appendChild(b);}
document.addEventListener("click",e=>{const b=e.target.closest("[data-ck]");if(b){ck.set(b.dataset.ck);if(b.dataset.ck==="yes")loadGA();else window["ga-disable-"+GA]=true;$("cb")?.remove();return}if(e.target.id==="ckset")banner()});
if(ck.get()==="yes")loadGA();else if(ck.get()===null&&!navigator.webdriver)banner();
/* emoji are decoration: hide them from screen readers */
function hideEmoji(root){const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),L=[],re=/^(\s*)((?:\p{Extended_Pictographic}\uFE0F?\u200D?)+)\s+/u;while(w.nextNode())L.push(w.currentNode);
for(const n of L){const m=n.nodeValue.match(re);if(!m||n.parentElement.closest("[aria-hidden]"))continue;const sp=document.createElement("span");sp.setAttribute("aria-hidden","true");sp.textContent=m[2];n.nodeValue=n.nodeValue.slice(m[0].length);n.parentNode.insertBefore(sp,n);n.parentNode.insertBefore(document.createTextNode(" "),n)}}
'''
rep('const PAGE=document.body.dataset.page;','') if False else None
js=js.replace('init[PAGE]?.();closeAll();',helpers+'if(!$("app").firstElementChild)$("app").innerHTML=P[PAGE]();\nhideEmoji(document.body);\ninit[PAGE]?.();closeAll();')

# footer cookie settings button
rep('<p><b>No long contract. 30 days\' notice.</b></p><a href="/pricing/">Pricing</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a></div>`',
    '<p><b>No long contract. 30 days\' notice.</b></p><a href="/pricing/">Pricing</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><button class="linkbtn" id="ckset" type="button">Cookie settings</button></div>`')

# F. menu focus-out + sim aria-live
rep('document.addEventListener("keydown",e=>{if(e.key==="Escape")closeAll()});',
 'document.addEventListener("keydown",e=>{if(e.key==="Escape"){const o=document.querySelector("[data-m][aria-expanded=true]");closeAll();(o||$("burger")).focus?.()}});\n$("nav").addEventListener("focusout",e=>{if(e.relatedTarget&&!$("nav").contains(e.relatedTarget)&&getComputedStyle($("burger")).display==="none")closeMenus()});')
rep('q(".sh").textContent=e.h;','q(".sh").setAttribute("aria-live",playing?"off":"polite");q(".sh").textContent=e.h;')

# H. contact
for old,new in [('id="n" name="name" required','id="n" name="name" autocomplete="name" maxlength="100" required'),
 ('id="e" name="email" type="email" required','id="e" name="email" type="email" autocomplete="email" maxlength="120" required'),
 ('id="b" name="business" required','id="b" name="business" autocomplete="organization" maxlength="120" required'),
 ('id="t" name="trade" required','id="t" name="trade" maxlength="120" required'),
 ('id="ph" name="phone" type="tel"','id="ph" name="phone" type="tel" autocomplete="tel" maxlength="30"'),
 ('id="p" name="problem" rows="4" required','id="p" name="problem" rows="4" maxlength="2000" required')]: rep(old,new)
rep('fetch(FORM_ENDPOINT,{method:"POST",body:new URLSearchParams(d)})','fetch(FORM_ENDPOINT,{method:"POST",body:new URLSearchParams(d),signal:AbortSignal.timeout?AbortSignal.timeout(15000):undefined})')
rep('fallback("We couldn\'t confirm it was sent.")','fallback("We couldn\'t confirm it was sent. It may still have arrived, so please do not send it twice.")')
rep('<button class="btn c">Send request</button>','<button class="btn c" type="submit">Send request</button>')
rep('<p id="st" role="status"></p>','<p id="st" role="status"></p>${PHONE?`<p>Prefer to talk? Call <a href="tel:${PHONE.replace(/[^+\\d]/g,"")}">${PHONE}</a>.</p>`:""}')

# I. legal pages + 404
i=js.find('privacy:()=>'); j=js.find('\nconst steps=')
legal=open('/home/claude/tb/build/src/legal.js').read()
js=js[:i]+legal+js[j:]
js=js.replace('const copy=(el,b)','P["404"]=()=>`<h1>Page not found</h1><p>That page does not exist or has moved.</p><a class="btn c" href="/">Go home</a> <a class="btn" href="/contact/">Contact us</a>`;\nconst copy=(el,b)',1)
open(p,'w').write(js)
print('ok',len(js))
