// Smoke tests: node build/test.js http://localhost:8124   (serves with the _headers CSP; uses build/serve_test.py)
const {chromium}=require('playwright');const fs=require('fs');
const base=process.argv[2];const R=__dirname+'/..';
const keys=['','reply','followup','recall','reviews','back-office','roofing','hvac','plumbing','solar','outdoor','pest-control','pool-service','landscaping','restoration','foundation-repair','remodeling','areas','demo','calculator','writer','pricing','how','about','faq','contact','privacy','terms'];
let fail=0;const ok=(c,m)=>{if(!c){fail++;console.log('FAIL',m)}};
(async()=>{const b=await chromium.launch(fs.existsSync('/usr/bin/chromium')?{executablePath:'/usr/bin/chromium'}:{});
const ctx=await b.newContext({viewport:{width:390,height:844}});
const reqs=[];
await ctx.route('**/*',r=>{const u=r.request().url();reqs.push(u);u.startsWith(base)?r.continue():r.abort()});
for(const k of keys){
 const pg=await ctx.newPage();const errs=[];
 pg.on('console',m=>{if(m.type()==='error'&&!/ERR_FAILED/.test(m.text()))errs.push(m.text().slice(0,160))});pg.on('pageerror',e=>errs.push(e.message));
 await pg.addInitScript(()=>{Object.defineProperty(navigator,'webdriver',{get:()=>false})});
 await pg.goto(`${base}/${k}${k?'/':''}`);await pg.waitForLoadState('load');
 const r=await pg.evaluate(()=>{
  const q=s=>[...document.querySelectorAll(s)];
  const small=q('a,button,summary,select,input:not([type=hidden]):not([type=checkbox]):not([type=range])').filter(e=>e.offsetParent&&!e.closest('[aria-hidden=true]')&&e.getBoundingClientRect().height<44&&!(e.tagName==='A'&&e.closest('p,li'))&&!e.classList.contains('skip')).map(e=>e.tagName+':'+(e.textContent||e.id).trim().slice(0,25));
  const ld=q('script[type="application/ld+json"]').map(s=>{try{return JSON.parse(s.textContent)['@graph'].map(x=>x['@type']).join(',')}catch(e){return 'BAD'}});
  return {h1:q('h1').length,title:document.title.length,desc:(document.querySelector('meta[name=description]')||{}).content?.length,canon:!!document.querySelector('link[rel=canonical]'),og:!!document.querySelector('meta[property="og:image"]'),
   ow:document.documentElement.scrollWidth>document.documentElement.clientWidth,banner:!!document.getElementById('cb'),small,ld,skip:!!document.querySelector('a.skip'),emojiExposed:q('a,h1,h2,h3,summary,b').filter(e=>/^\s*\p{Extended_Pictographic}/u.test(e.firstChild?.nodeValue||'')).length};
 });
 const name=k||'home';
 ok(!errs.length,`${name} errors ${errs}`);ok(r.h1===1,`${name} h1=${r.h1}`);ok(r.title<=62&&r.desc>=60,`${name} title/desc ${r.title}/${r.desc}`);ok(r.canon&&r.og,`${name} canon/og`);
 ok(!r.ow,`${name} overflow`);ok(r.banner,`${name} banner`);ok(!r.ld.includes('BAD'),`${name} jsonld`);ok(r.skip,`${name} skip`);ok(r.emojiExposed===0,`${name} emoji exposed ${r.emojiExposed}`);
 if(r.small.length)console.log('small targets',name,r.small.length,r.small.slice(0,6).join(' | '));
 if(k==='faq')ok(r.ld[0].includes('FAQPage'),'faq ld');
 await pg.close();}
ok(!reqs.some(u=>u.includes('googletagmanager')),'GA requested before consent');
// consent flows
let pg=await ctx.newPage();await pg.goto(base+'/about/');await pg.click('[data-ck=yes]');await pg.waitForTimeout(300);
ok(reqs.some(u=>u.includes('googletagmanager.com/gtag/js')),'GA not loaded after accept');ok(!(await pg.$('#cb')),'banner stays after accept');
await pg.reload();ok(!(await pg.$('#cb')),'banner reappears after accept');
await pg.click('#ckset');await pg.click('[data-ck=no]');await pg.reload();ok(!(await pg.$('#cb')),'decline not remembered');
// keyboard: first Tab hits skip link, Enter moves to main
pg=await (await b.newContext()).newPage();await pg.goto(base+'/lead-follow-up-service-pricing/');await pg.keyboard.press('Tab');
ok(await pg.evaluate(()=>document.activeElement.className==='skip'),'skip not first tab');
// pricing: nationwide plans only; no location selector or California-specific price
await pg.goto(base+'/lead-follow-up-service-pricing/');
const pricingText=await pg.locator('main').innerText();
ok(pricingText.includes('$199')&&pricingText.includes('$249')&&pricingText.includes('$399'),'nationwide plan prices missing');
ok(!/California.{0,80}\$|\$[0-9,]+.{0,80}California/i.test(pricingText),'location-specific pricing found');
ok((await pg.locator('#tr').count())===0&&(await pg.locator('#loc').count())===0,'obsolete location pricing controls found');
// hash redirects
await pg.goto(base+'/#reply');await pg.waitForURL('**/reply/');await pg.goto(base+'/#admin');await pg.waitForURL('**/back-office/');
await pg.goto(base+'/missed-call-text-back-demo/#followup');await pg.waitForTimeout(400);ok(pg.url().endsWith('/missed-call-text-back-demo/#followup'),'demo hash redirected');
// contact form fallback (endpoint blocked) + no double-send message
await pg.goto(base+'/contact/');await pg.fill('#n','A B');await pg.fill('#e','a@b.co');await pg.fill('#b','Biz');await pg.fill('#t','Roofing, Austin TX');await pg.fill('#p','Need help');
await pg.check('input[name=email_consent]');await pg.click('button[type=submit]');await pg.waitForSelector('#res:not([hidden])',{timeout:20000});
ok((await pg.textContent('#st')).includes('do not send it twice'),'form fallback text');
// links + sitemap
const all=new Set(keys.map(k=>'/'+k+(k?'/':'')));const fs2=require('fs');let bad=[];
for(const f of ['index.html',...keys.filter(Boolean).map(k=>k+'/index.html'),'404.html']){const t=fs2.readFileSync(R+'/'+f,'utf8');for(const m of t.matchAll(/href="(\/[^"#?]*)"/g)){const h=m[1];if(h==='/'||h.startsWith('/assets/'))continue;if(!all.has(h))bad.push(f+' '+h)}}
ok(!bad.length,'bad links '+bad.slice(0,5));
for(const m of fs2.readFileSync(R+'/sitemap.xml','utf8').matchAll(/<loc>https:\/\/toolsbunny\.com(.*?)<\/loc>/g))ok(all.has(m[1]),'sitemap '+m[1]);
console.log(fail?fail+' FAILURES':'ALL PASS');await b.close();})();
