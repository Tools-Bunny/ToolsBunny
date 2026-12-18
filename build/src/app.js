const SL={"reply":"missed-call-text-back-for-contractors","followup":"quote-and-invoice-follow-up-for-contractors","recall":"past-customer-reactivation-campaigns","reviews":"get-more-google-reviews-for-contractors","back-office":"back-office-help-for-contractors","roofing":"missed-call-text-back-for-roofers","hvac":"missed-call-text-back-for-hvac-contractors","plumbing":"missed-call-text-back-for-plumbers","solar":"solar-quote-follow-up-service","pest-control":"pest-control-lead-follow-up","pool-service":"pool-service-lead-follow-up","landscaping":"landscaping-and-snow-removal-lead-follow-up","outdoor":"pool-pest-landscaping-lead-follow-up","restoration":"water-and-mold-restoration-lead-response","foundation-repair":"foundation-repair-lead-follow-up","remodeling":"remodeling-lead-follow-up","demo":"missed-call-text-back-demo","calculator":"missed-call-revenue-calculator","writer":"payment-and-quote-reminder-writer","pricing":"lead-follow-up-service-pricing","how":"how-missed-call-text-back-works","faq":"missed-call-text-back-faq-tcpa-rules","areas":"lead-follow-up-service-areas-all-50-states"};const U=k=>!k||k==="home"?"/":"/"+(SL[k]||k)+"/";

/* Site settings live in /config.js (endpoint, legal name, address, phone). */
const FORM_ENDPOINT=window.TB_ENDPOINT||"", EMAIL="hello@toolsbunny.com";
const LEGAL=window.TB_LEGAL_NAME||"ToolsBunny", ADDR=window.TB_ADDRESS||"", PHONE=window.TB_PHONE||"", LAW=window.TB_GOVERNING_LAW||"";
const WA=(window.TB_WHATSAPP||"").replace(/\D/g,""), WAURL=WA?"https://wa.me/"+WA+"?text="+encodeURIComponent("Hi ToolsBunny, I have a question about lead follow-up."):"";
const UPDATED="December 17, 2026", GA="G-KWDTFRL31N";
const PAGE=document.body.dataset.page;
/* old single-page links like /#reply -> /reply/ (not on /demo/, which uses the hash for its tabs) */
(()=>{const k=location.hash.slice(1),R=["reply","followup","recall","reviews","back-office","roofing","hvac","plumbing","solar","outdoor","pest-control","pool-service","landscaping","restoration","foundation-repair","remodeling","areas","demo","calculator","writer","pricing","how","about","faq","contact","privacy","terms"];
const to=k==="admin"?"back-office":k;if(PAGE!=="demo"&&PAGE!==to&&R.includes(to))location.replace("/"+to+"/")})();
const $=i=>document.getElementById(i);
/* ---- product simulation (sample data) ---- */
const EV=[
// ch, time, caption, changes
{c:0,t:"Mon 6:42 PM",h:"A call is missed",d:"The crew is still on a roof. Nobody picks up.",missed:1,log:"Missed call from (512) 555-0147"},
{c:0,t:"Mon 6:42 PM",h:"A text goes out in seconds",d:"The caller hears from you before trying the next roofer.",m:["us","Hi, this is Ridgeline Roofing. Sorry we missed your call. What can we help with? Reply STOP to opt out."],log:"Text-back sent",lead:"New"},
{c:1,t:"Mon 6:44 PM",h:"The homeowner replies",d:"",m:["them","Hail last night. There's a stain on our bedroom ceiling."],name:"Dana Miller"},
{c:1,t:"Mon 6:44 PM",h:"Urgency is checked",d:"",m:["us","Sorry to hear that. Is water dripping inside right now?"]},
{c:1,t:"Mon 6:45 PM",h:"The owner is alerted",d:"Active leaks go straight to a person.",m:["them","A slow drip, yes."],alert:"Urgent: active leak. Dana Miller, hail damage.",log:"Owner alerted"},
{c:2,t:"Mon 6:46 PM",h:"Real open slots are offered",d:"",m:["us","I've flagged this as urgent. We can inspect Tue 9:00 AM or Tue 2:00 PM. Which works, and what's the address?"],slots:1},
{c:2,t:"Mon 6:48 PM",h:"Preferred time captured",d:"Your team confirms availability before the appointment is booked.",m:["them","Tuesday morning would work."],addr:"Requested: Tuesday morning",book:1,lead:"Needs confirmation",log:"Preferred time captured; awaiting team confirmation"},
{c:2,t:"Mon 6:48 PM",h:"A new customer record is created",d:"",m:["us","You're booked for Tuesday at 9:00 AM. We'll send a reminder."],rec:1,log:"Customer record created"},
{c:3,t:"Tue 8:00 AM",h:"Reminder before the visit",d:"",m:["us","Reminder: your roof inspection is today at 9:00 AM."],log:"Reminder sent"},
{c:3,t:"Tue 11:30 AM",h:"Estimate sent",d:"Your estimator inspects and prices the job.",m:["us","Dana, here is your estimate for the roof repair and replacement."],card:["📄 Estimate · PDF","Roof repair and replacement · $11,400"],lead:"Estimate",value:11400,log:"Estimate sent: $11,400"},
{c:4,t:"Fri 10:00 AM",h:"Follow-up happens on its own",d:"Day 3 nudge, so the quote does not go cold.",m:["us","Hi Dana, any questions on the estimate? Happy to walk you through it."],log:"Day 3 follow-up"},
{c:4,t:"Fri 10:12 AM",h:"Job won",d:"One missed call, turned into booked revenue.",m:["them","No questions. Let's go ahead."],lead:"Won",won:1,log:"Job won: $11,400"},
{c:4,t:"Next week",h:"Review requested",d:"After the job is done.",m:["us","Thanks Dana! Could you share your experience?"],card:["☆☆☆☆☆","Ridgeline Roofing · Leave a review"],log:"Review request sent"}];
const CH=["Missed call","Qualify","Book","Visit and quote","Win"];
/* ---- shared phone and player ---- */
const ICO='<svg width="44" height="11" viewBox="0 0 44 11" aria-hidden="true" fill="currentColor"><path d="M0 8h2.500v3H0zM4 6h2.500v5H4zM8 3h2.500v8H8zM12 0h2.500v11H12z"/><rect x="20.500" y=".5" width="20" height="10" rx="3" fill="none" stroke="currentColor" opacity=".45"/><rect x="22" y="2" width="14" height="7" rx="1.500"/><path d="M42 3.500v4c2-.5 2-3.500 0-4z"/></svg>';
const phone=(av,name,sub)=>`<div class="phone"><div class="ptop"><span class="clock"></span><i class="isle"></i>${ICO}</div><div class="pwho"><span class="back" aria-hidden="true">‹</span><span class="av">${av}</span><div>${name}<small>${sub}</small></div></div><div class="pbody"></div><div class="pin"><span class="draft">Text message</span><i aria-hidden="true">↑</i></div><div class="ring" hidden><span class="av">${av}</span><b>${name}</b><small></small><em aria-hidden="true">✆</em></div></div>`;
const day=t=>t.replace(/ \d.*$/,"");
/* list = [{t,who,text,card,call}], typing = show dots from the business */
function thread(box,list,fresh,typing){
let prev="",html="";
list.forEach((m,i)=>{const d=day(m.t),now=fresh&&i===list.length-1?" new":"";
if(d!==prev){html+=`<div class="stamp">${m.t}</div>`;prev=d}
if(m.call)html+=`<div class="call">✆ Outgoing call · no answer</div>`;
else html+=`<div class="b ${m.who}${now}">${m.text}</div>${m.card?`<div class="lcard${now}"><b>${m.card[0]}</b><small>${m.card[1]}</small></div>`:""}`});
const last=list[list.length-1];
if(typing)html+='<div class="b us dots new" aria-hidden="true"><i></i><i></i><i></i></div>';
else if(last&&last.who==="them")html+='<div class="seen">Delivered</div>';
box.innerHTML=html;box.scrollTop=box.scrollHeight}
/* o: len, loop, kind(n) -> {call}|{who,text}|{}, render(n,shown,typing,fresh), playing */
function player(el,o){
const q=s=>el.querySelector(s),still=matchMedia("(prefers-reduced-motion:reduce)").matches;
let n=still?o.len-1:0,playing=!still;
const later=(f,ms)=>{window.simT=setTimeout(()=>{if(!el.isConnected)return;const r=el.getBoundingClientRect();
if(document.hidden||r.bottom<80||r.top>innerHeight-80)return later(f,400);f()},ms)};
const stop=()=>{clearTimeout(window.simT);q(".ring").hidden=true;q(".draft").textContent="Text message";q(".pin").classList.remove("on")};
const label=()=>{q('[data-a=play]').textContent=playing?"Pause":(n===o.len-1?"Replay":"Play");q(".sh").setAttribute("aria-live",playing?"off":"polite")};
function show(){stop();o.render(n,n,false,false);label()}
function settle(){const k=o.kind(n);o.render(n,n,false,true);
later(()=>{if(n<o.len-1){n++;act()}else if(o.loop){n=0;act()}else{playing=false;label()}},1500+Math.min(1900,(k.text||"").length*24))}
function act(){stop();const k=o.kind(n);label();
if(k.call){o.render(n,n-1,false,false);const r=q(".ring"),t=r.querySelector("small");r.hidden=false;r.classList.remove("no");
let i=0;const tick=()=>{if(i<3){t.textContent="calling"+".".repeat(++i);later(tick,800)}else if(i++===3){t.textContent="No answer";r.classList.add("no");later(tick,1100)}else{r.hidden=true;settle()}};tick()}
else if(k.who==="us"){o.render(n,n-1,false,false);later(()=>{o.render(n,n-1,true,false);later(settle,Math.min(2000,700+k.text.length*11))},500)}
else if(k.who==="them"){o.render(n,n-1,false,false);const d=q(".draft"),pin=q(".pin");let i=0;
const type=()=>{pin.classList.add("on");i+=2;d.textContent=k.text.slice(0,i);if(i<k.text.length)later(type,55);else later(()=>{stop();settle()},350)};later(type,900)}
else settle()}
el.onclick=ev=>{const b=ev.target.closest("button");if(!b)return;
if(b.dataset.ch!==undefined){n=o.chapter(+b.dataset.ch);playing=false;show()}
else if(b.dataset.a==="play"){playing=!playing;if(playing){if(n===o.len-1)n=0;act()}else show()}
else{playing=false;n=Math.max(0,Math.min(o.len-1,n+(b.dataset.a==="next"?1:-1)));show()}};
show();if(playing)act()}
function sim(el,full){
clearInterval(window.simT);
el.innerHTML=`<div class="sim ${full?"full":"mini"}">
<div class="sbar"><div><b class="sh" aria-live="polite"></b><span class="sd"></span></div><div class="sctl"><button data-a="prev" aria-label="Previous step">‹</button><button data-a="play"></button><button data-a="next" aria-label="Next step">›</button></div></div>
${full?`<div class="schap">${CH.map((c,i)=>`<button data-ch="${i}">${i+1}. ${c}</button>`).join("")}</div>`:""}
<div class="sprog"><i></i></div>
<div class="sgrid">
${phone("RR","Ridgeline Roofing","Homeowner's phone")}
<div class="dash">
<div class="dtop"><b>Ridgeline Roofing</b><span>Owner dashboard · sample data</span></div>
<div class="toast" hidden></div>
<div class="kpis"><div><small>New leads</small><b class="k1">0</b></div><div><small>Visits booked</small><b class="k2">0</b></div><div><small>Open estimates</small><b class="k3">$0</b></div><div class="rev"><small>Revenue won</small><b class="k4">$0</b></div></div>
<div class="dcols"><div class="card"><h4>Calendar</h4><div class="cal"></div></div><div class="card"><h4>Customer</h4><div class="rec"></div></div></div>
<div class="card"><h4>Job pipeline</h4><div class="pipe"></div></div>
${full?'<div class="card"><h4>Activity</h4><ul class="log"></ul></div>':""}
</div></div>
<p class="snote">Illustration with a made-up business, homeowner and job value. Results vary. Texting features need carrier registration and setup.</p></div>`;
const q=s=>el.querySelector(s),money=n=>"$"+n.toLocaleString("en-US");
function render(n,k,typing,fresh){

const past=EV.slice(0,k+1),e=EV[k]||{},cur=EV[n],has=key=>past.find(x=>x[key]),last=key=>[...past].reverse().find(x=>x[key])?.[key];
const stage=last("lead"),val=last("value")||0,won=!!has("won"),name=last("name");
q(".sh").textContent=cur.h;q(".sd").textContent=cur.t+(cur.d?" · "+cur.d:"");q(".clock").textContent=cur.t.replace(/^\w{3} | [AP]M$/g,"").replace("Next week","10:00");
q(".sprog i").style.width=(n+1)/EV.length*100+"%";
el.querySelectorAll("[data-ch]").forEach(b=>b.className=+b.dataset.ch===cur.c?"on":+b.dataset.ch<cur.c?"done":"");
thread(q(".pbody"),past.filter(x=>x.m||x.missed).map(x=>({t:x.t,call:x.missed,who:x.m?.[0],text:x.m?.[1],card:x.card})),fresh&&(e.m||e.missed),typing);
const t=q(".toast"),al=e.alert||(e.missed?"Missed call · (512) 555-0147":e.book?"New booking: Tue 9:00 AM":e.won?"Job won: $11,400":"");t.hidden=!al;t.innerHTML=`<small>ToolsBunny · now</small>${al}`;t.className="toast"+(e.won?" good":e.book?"":" warn");
q(".k1").textContent=has("lead")?1:0;q(".k2").textContent=has("book")?1:0;q(".k3").textContent=money(won?0:val);q(".k4").textContent=money(won?val:0);q(".rev").classList.toggle("hit",won);
const days=["Mon 14","Tue 15","Wed 16","Thu 17","Fri 18"],busy={"0-1":"Gutter repair","2-2":"Crew: Elm St","3-0":"Inspection","4-2":"Material drop"};
q(".cal").innerHTML='<span></span>'+days.map(d=>`<b>${d}</b>`).join("")+["9 AM","11 AM","2 PM"].map((h,r)=>`<em>${h}</em>`+days.map((d,c)=>{if(c===1&&r===0&&has("book"))return `<span class="ev hot${e.book?" new":""}">Dana Miller<small>Leak inspection</small></span>`;if(e.slots&&c===1&&(r===0||r===2))return '<span class="ev open">Offered</span>';return busy[c+"-"+r]?`<span class="ev">${busy[c+"-"+r]}</span>`:"<span></span>"}).join("")).join("");
q(".rec").innerHTML=has("lead")?`<div class="who"><span class="av">${name?"DM":"?"}</span><div><b>${name||"Unknown caller"}</b><small>(512) 555-0147</small></div><i class="tag t${stage}">${stage}</i></div><dl><dt>Source</dt><dd>Missed call</dd><dt>Problem</dt><dd>${name?"Hail damage, ceiling leak":"Not known yet"}</dd><dt>Address</dt><dd>${last("addr")||"Not yet"}</dd><dt>Value</dt><dd>${val?money(val):"Not quoted"}</dd></dl>`:'<p class="empty">No record yet</p>';
q(".pipe").innerHTML=["New","Booked","Estimate","Won"].map(s=>`<div><small>${s}</small>${stage===s?`<span class="job${e.lead?" new":""}">Dana M.${val?"<br>"+money(val):""}</span>`:""}</div>`).join("");
const lg=q(".log");if(lg)lg.innerHTML=past.filter(x=>x.log).reverse().map(x=>`<li><time>${x.t}</time>${x.log}</li>`).join("");
}
player(el,{len:EV.length,loop:!full,render,chapter:c=>EV.findIndex(x=>x.c===c),kind:n=>{const x=EV[n];return x.missed?{call:1}:x.m?{who:x.m[0],text:x.m[1]}:{}}});
}
/* scenarios for the other services: s = [time, headline, message|0, kpi values, rows changed, log] */
const SV={
followup:{tab:"Quote and payment follow-up",who:"Customer's phone",kpi:["Open quotes","Unpaid invoices","Accepted","Collected"],table:"Quotes and invoices",rows:[["Carlos R. · Water heater quote","$2,300","Sent"],["Priya S. · Invoice #1042","$860","Overdue"]],s:[
["Mon 9:00 AM","Two items need chasing","",["$2,300","$860","$0","$0"],{},"Follow-up list checked"],
["Mon 9:05 AM","Quote nudge goes out",["us","Hi Carlos, did the water heater estimate reach you? Happy to answer questions."],0,{0:"Nudged"},"Day 1 quote nudge"],
["Mon 9:40 AM","The customer asks a question",["them","Does the price include removing the old one?"],0,{0:"Needs you"},"Question passed to your team"],
["Mon 10:15 AM","Your team answers, job accepted",["them","Great, go ahead."],["$0","$860","$2,300","$0"],{0:"Accepted"},"Quote accepted: $2,300"],
["Tue 10:00 AM","A polite payment reminder",["us","Hi Priya, invoice #1042 for $860 was due Friday. If there is a problem with it, just reply here."],0,{1:"Reminded"},"Invoice reminder sent"],
["Tue 1:20 PM","Payment marked as received",["them","Sorry, missed it. Paid just now."],["$0","$0","$2,300","$860"],{1:"Paid"},"Payment confirmed, reminders stopped"]]},
recall:{tab:"Past-customer recall",who:"Past customer's phone",kpi:["Due for service","Messages sent","Replies","Visits booked"],table:"Past customers",rows:[["Mark T. · AC tune-up, Apr 2026","Due","Waiting"],["Lena K. · AC tune-up, Mar 2026","Due","Waiting"],["Omar H. · Opted out","-","Skipped"]],s:[
["Mon 8:00 AM","Due customers are picked","",["2","0","0","0"],{},"Opted-out customers excluded"],
["Mon 10:00 AM","Seasonal reminder sent",["us","Hi Mark, it's Ridgeline Air. It's about time for your yearly AC tune-up. Want a spot? Reply STOP to opt out."],["2","2","0","0"],{0:"Sent",1:"Sent"},"2 reminders sent"],
["Mon 10:25 AM","A customer replies",["them","Yes please. Thursday?"],["2","2","1","0"],{0:"Replied"},"Mark replied"],
["Mon 10:26 AM","Visit booked",["us","Booked: Thursday at 10:00 AM. We'll send a reminder."],["1","2","1","1"],{0:"Booked"},"Visit added to calendar"],
["Thu 4:00 PM","No reply is left alone, not spammed",0,0,{1:"Retry next month"},"Lena moved to next month"]]},
reviews:{tab:"Review requests",who:"Customer's phone",kpi:["Jobs completed","Requests sent","Opened","Reviews posted"],table:"Finished jobs",rows:[["Dana M. · Roof repair","$11,400","Completed"],["Sam W. · Gutter repair","$420","Open complaint"]],s:[
["Fri 3:00 PM","A job is marked complete","",["2","0","0","0"],{},"Jobs checked"],
["Fri 5:00 PM","The review request goes out",["us","Thanks Dana! If you have a minute, you can share your experience here."],["2","1","0","0"],{0:"Requested"},"Request sent to Dana"],
["Fri 5:01 PM","Complaints go to a person first",0,0,{1:"Call customer"},"Sam flagged for a call"],
["Sat 9:10 AM","The customer opens the link",0,["2","1","1","0"],{0:"Link opened"},"Link opened"],
["Sat 9:18 AM","Honest review posted",["them","Done. Posted a review."],["2","1","1","1"],{0:"Reviewed"},"New review on your page"]]},
admin:{tab:"Back-office admin",who:"Your office inbox",kpi:["New entries","Records updated","Invoice drafts","Waiting approval"],table:"Today's work",rows:[["Web form · Jen P., drain repair","Lead","Unprocessed"],["Job #318 · Completed","$640","Not invoiced"],["Weekly report","-","Not started"]],s:[
["Fri 2:00 PM","Work arrives in different places",["them","New web form: Jen P., slow drain, 78704."],["1","0","0","0"],{},"Form received"],
["Fri 2:00 PM","Details are entered for you",0,["1","1","0","0"],{0:"In CRM"},"Customer record created"],
["Fri 2:05 PM","An invoice is drafted",["them","Job #318 marked complete by technician."],["1","2","1","1"],{1:"Draft ready"},"Invoice draft for $640"],
["Fri 2:20 PM","You approve before it is sent",["us","Approved. Send invoice #318."],["1","2","1","0"],{1:"Sent"},"Owner approved invoice"],
["Fri 5:00 PM","The weekly report is ready",["them","Your weekly summary of leads, bookings and unpaid invoices is ready."],0,{2:"Ready"},"Report prepared"]]}};
function sim2(el,key){
clearInterval(window.simT);const v=SV[key];
el.innerHTML=`<div class="sim full"><div class="sbar"><div><b class="sh" aria-live="polite"></b><span class="sd"></span></div><div class="sctl"><button data-a="prev" aria-label="Previous step">‹</button><button data-a="play"></button><button data-a="next" aria-label="Next step">›</button></div></div><div class="sprog"><i></i></div>
<div class="sgrid">${phone("RR","Ridgeline",v.who)}
<div class="dash"><div class="dtop"><b>${v.tab}</b><span>Owner dashboard · sample data</span></div><div class="kpis"></div><div class="card"><h4>${v.table}</h4><div class="tbl"></div></div><div class="card"><h4>Activity</h4><ul class="log"></ul></div></div></div>
<p class="snote">Illustration with made-up names and amounts. Results vary. Some features need setup and carrier registration.</p></div>`;
const q=s=>el.querySelector(s);
function render(n,k,typing,fresh){const past=v.s.slice(0,k+1),e=v.s[k],cur=v.s[n],kp=[...past].reverse().find(x=>x[3])?.[3]||v.kpi.map((_,i)=>i?v.s[0][3][i]:"0"),rows=v.rows.map(r=>[...r]);
past.forEach(x=>{for(const i in x[4])rows[i][2]=x[4][i]});
q(".sh").textContent=cur[1];q(".sd").textContent=cur[0];q(".clock").textContent=cur[0].replace(/^\w{3} | [AP]M$/g,"");q(".sprog i").style.width=(n+1)/v.s.length*100+"%";
thread(q(".pbody"),past.filter(x=>x[2]).map(x=>({t:x[0],who:x[2][0],text:x[2][1],card:key==="reviews"&&x[5].startsWith("Request sent")?["☆☆☆☆☆","Leave a review"]:0})),fresh&&e?.[2],typing);
q(".kpis").innerHTML=v.kpi.map((k,i)=>`<div><small>${k}</small><b>${kp[i]}</b></div>`).join("");
q(".tbl").innerHTML=rows.map((r,i)=>`<div class="tr${e?.[4][i]?" new":""}"><span>${r[0]}</span><span>${r[1]}</span><i class="tag">${r[2]}</i></div>`).join("");
q(".log").innerHTML=past.map(x=>`<li><time>${x[0]}</time>${x[5]}</li>`).reverse().join("")}
player(el,{len:v.s.length,render,kind:n=>{const m=v.s[n][2];return m?{who:m[0],text:m[1]}:{}}});}
function demos(){const tabs=[["reply","Instant lead reply"],...Object.entries(SV).map(([k,v])=>[k,v.tab])];
const open=k=>{const old=$("dsim"),el=document.createElement("div");el.id="dsim";old.replaceWith(el);$("dtabs").querySelectorAll("button").forEach(b=>{const on=b.dataset.k===k;b.classList.toggle("c",on);b.setAttribute("aria-pressed",on)});k==="reply"?sim(el,true):sim2(el,k)};
$("dtabs").innerHTML=tabs.map(t=>`<button class="btn" data-k="${t[0]}">${t[1]}</button>`).join("");$("dtabs").onclick=e=>{const b=e.target.closest("button");if(b)open(b.dataset.k)};
open(SV[location.hash.slice(1)]?location.hash.slice(1):"reply")}
const S={
reply:["📩","Instant lead reply","Prompt text or email after a configured new-lead trigger, subject to setup and carrier delivery.",["Text or email promptly after the configured trigger, subject to setup and carrier delivery","Asks the right first questions","Collects preferred times; your team confirms availability","Flags emergencies to you"],"sky"],
followup:["💰","Quote and payment follow-up","Nudges for open quotes and unpaid invoices.",["Quote nudges on day 1, 3 and 7","Polite invoice reminders","Answers common questions","Hands warm replies to your team"],"mint"],
recall:["🔁","Past-customer recall","Bring back past customers before the season.",["Seasonal service reminders","Re-contacts old quotes and customers","Easy opt-out in every campaign"],"butter"],
reviews:["⭐","Review requests","Ask for a review after the job is done.",["Asks after the job","Sends customers straight to your review page"],"lav"],
"back-office":["🗂️","Back-office admin","Repetitive work off your desk.",["Data entry and CRM updates","Invoice drafts for your approval","Monthly report on leads, reply times and bookings"],"sky"]};
const I={
roofing:["🏠","Roofing","Storms bring many enquiries at once. Each gets an immediate reply and an inspection time.","reply"],
hvac:["❄️","HVAC","Breakdowns are urgent. We answer after hours and recall customers before the season.","recall"],
plumbing:["🚰","Plumbing","Leaks can't wait. Urgent calls are flagged and routine jobs are booked.","reply"],
solar:["☀️","Solar","Long buying cycles need patient, consistent quote follow-up.","followup"],
"pest-control":["🐜","Pest control","Recurring plans depend on reminders. New enquiries are answered fast.","recall"],
"pool-service":["🏊","Pool service","Opening and closing seasons need reminders. Repair quotes get followed up.","recall"],
landscaping:["🌿","Landscaping and snow removal","Contract renewals and storm-day call spikes, handled.","recall"],
restoration:["💧","Water and mold restoration","Emergencies get a fast first response and a direct hand-off.","reply"],
"foundation-repair":["🧱","Foundation repair","High-value quotes get followed up until there is an answer.","followup"],
remodeling:["🔨","Remodeling","Long decisions and many pending quotes, kept warm until the homeowner is ready.","followup"]};
const PR={};
const usd=n=>"$"+n.toLocaleString("en-US"),rg=(a,b)=>usd(a)+"–"+usd(b),opt=a=>a.map(x=>"<option>"+x+"</option>").join("");
const MENU={Services:Object.entries(S).map(([k,v])=>[k,v[0]+" "+v[1],v[2]]),
Solutions:Object.entries(I).map(([k,v])=>[k,v[0]+" "+v[1],v[2]]),
"Free tools":[["demo","💬 Interactive walkthrough","See a lead get answered"],["calculator","🧮 Loss calculator","What slow replies may cost"],["writer","✍️ Reminder writer","Payment and quote messages"]],
Company:[["how","⚙️ How it works","From form to first week"],["about","👋 About","What we stand for"],["areas","📍 Areas we serve","All 50 states and D.C."],["faq","❓ FAQ","Common questions"],["contact","✉️ Contact","Tell us your problem"]]};
$("nav").innerHTML=Object.entries(MENU).map(([n,l],i)=>`<div><button class="top" aria-expanded="false" data-m="${i}">${n} ▾</button><div class="mega" id="m${i}" hidden><div class="w">${l.map(x=>`<a href="${U(x[0])}"><b>${x[1]}</b><small>${x[2]}</small></a>`).join("")}</div></div></div>`).join("")+`<a class="top" href="/lead-follow-up-service-pricing/">Pricing</a><a class="btn c" href="/contact/">Start free trial</a>`;
$("foot").innerHTML=Object.entries(MENU).map(([n,l])=>`<div><b>${n}</b>${l.map(x=>`<a href="${U(x[0])}">${x[1]}</a>`).join("")}</div>`).join("")+`<div><b>ToolsBunny</b><p>You do the job. We hop on the follow-up.</p><p><b>No long contract. 30 days' notice.</b></p><a href="/lead-follow-up-service-pricing/">Pricing</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><button class="linkbtn" id="ckset" type="button">Cookie settings</button></div>`;
function closeMenus(except){document.querySelectorAll("[data-m]").forEach(b=>{if(b!==except){b.setAttribute("aria-expanded","false");$("m"+b.dataset.m).hidden=true}})}
function closeAll(){closeMenus();$("nav").classList.remove("open");$("burger").setAttribute("aria-expanded","false")}
document.addEventListener("click",e=>{const b=e.target.closest("[data-m]");
if(b){const o=b.getAttribute("aria-expanded")!=="true";closeMenus(b);b.setAttribute("aria-expanded",o);$("m"+b.dataset.m).hidden=!o}
else if(e.target.id==="burger"){const o=$("nav").classList.toggle("open");e.target.setAttribute("aria-expanded",o)}
else if(e.target.closest("a")||!e.target.closest("header"))closeAll()});
document.addEventListener("keydown",e=>{if(e.key==="Escape"){const o=document.querySelector("[data-m][aria-expanded=true]");closeAll();(o||$("burger")).focus?.()}});
$("nav").addEventListener("focusout",e=>{if(e.relatedTarget&&!$("nav").contains(e.relatedTarget)&&getComputedStyle($("burger")).display==="none")closeMenus()});
const cta=`<div class="box lav" style="margin-top:40px"><h3>What's slowing your business down?</h3><p>Tell us in your own words. We reply in writing, no call needed.</p><a class="btn c" href="/contact/">Tell us your problem</a></div>`;
const cards=o=>`<div class="g">${Object.entries(o).map(([k,v])=>`<a class="box ${v[4]||""}" href="${U(k)}"><h3>${v[0]} ${v[1]}</h3><p>${v[2]}</p><b>See more →</b></a>`).join("")}</div>`;
const P={
home:()=>`<div class="hero"><h1>Miss the call. Still win the job.</h1><p style="max-width:640px;font-size:18px">Lead follow-up for US home-service businesses. We reply to new leads, coordinate the next step for a visit, chase the quote and keep your records straight while you're on site.</p><a class="btn c" href="/contact/">Start Your 30-Day Free Trial</a><a class="btn" href="/missed-call-text-back-demo/">See the full story</a><div id="hsim"></div></div><div class="box butter" style="margin:20px 0"><h3>No long contract. Only 30 days' notice.</h3><p style="margin:0">Month to month after your 30-Day Free Trial.</p></div><h2>What we take off your plate</h2>${cards(S)}<h2>Built for your trade</h2>${cards(I)}<h2>Three steps</h2>${steps}${cta}`,
how:()=>`<h1>How it works</h1>${steps}<h2>Your first 30 days</h2><div class="box"><p><b>Discovery:</b> Review your lead sources, business hours, consent process and current tools.</p><p><b>Configuration:</b> Agree on workflows, message wording, hand-off rules and supported integrations.</p><p><b>Testing:</b> Test with sample enquiries before using the workflow with customers.</p><p><b>30-day trial:</b> Evaluate the agreed workflow and review activity before deciding whether to continue.</p><p><small>Text messaging may require carrier registration. Timing and availability depend on the provider and setup.</small></p></div>${cta}`,
pricing:()=>'',
demo:()=>`<h1>Interactive contractor follow-up walkthrough</h1><p>Pick a service and watch a sample story. Pause or step through it.</p><div id="dtabs" role="group" aria-label="Choose a service"></div><div id="dsim"></div><div class="box"><h3>What would your numbers look like?</h3><a class="btn" href="/missed-call-revenue-calculator/">Estimate missed revenue</a><a class="btn c" href="/contact/">Start Your 30-Day Free Trial</a></div>`,
calculator:()=>`<h1>Loss calculator</h1><p>An estimate from your own numbers, not a promise.</p><div class="box"><label for="c1">Enquiries a month: <span id="v1"></span></label><input type="range" id="c1" min="5" max="500" value="40"><label for="c2">Missed or answered late: <span id="v2"></span>%</label><input type="range" id="c2" min="0" max="100" value="25"><label for="c3">Close rate: <span id="v3"></span>%</label><input type="range" id="c3" min="1" max="100" value="20"><label for="c4">Average job value ($)</label><input type="number" id="c4" min="0" value="3000"><p>Business tied to those missed enquiries each month</p><div class="big" id="loss"></div></div>${cta}`,
writer:()=>`<h1>Reminder writer</h1><p>Free. Fill in, copy, send from your own phone or email.</p><div class="g"><div class="box"><label for="w1">Type</label><select id="w1"><option value="pay">Unpaid invoice</option><option value="quote">Quote follow-up</option><option value="appt">Appointment reminder</option></select><label for="w2">Customer name</label><input id="w2"><label for="w3">Your business</label><input id="w3"><label for="w4">Amount, job or time</label><input id="w4"></div><div class="box butter"><div id="msg"></div><button class="btn" id="cp">Copy message</button></div></div>`,
about:()=>`<h1>About ToolsBunny</h1><p>You're on the job. We hop on the follow-up, so leads and quotes don't sit waiting.</p><div class="g"><div class="box sky"><h3>Honest scope</h3><p>If we can't do something well, we say so.</p></div><div class="box mint"><h3>You stay in charge</h3><p>Important messages and money stay under your approval.</p></div><div class="box butter"><h3>Your data is yours</h3><p>We ask only for the access the job needs.</p></div></div>${cta}`,
faq:()=>`<h1>Questions</h1><div class="box">${[["Do I need to get on a call?","No. You can do everything in writing."],["Do I need new software?","Often not. We first try to work with what you use."],["Is texting allowed?","US texting needs consent, so we use opt-in forms and STOP replies."],["Do I need a new CRM?","Usually not. We aim to work with what you use, your existing CRM or field-service system, if the required connection is supported."],["Which areas do you serve?","Home-service businesses in all 50 US states and Washington, D.C."],["Do you guarantee more sales?","No. We make sure replies and follow-ups happen."],["Can you solve a different problem?","Tell us. If we can do it well and lawfully, we'll quote it."],["Who owns the customer data?","You do."],["What work do you refuse?","Spam, fake reviews, threatening collection messages and anything unlawful."]].map(q=>`<details><summary>${q[0]}</summary><p>${q[1]}</p></details>`).join("")}</div>${cta}`,
contact:()=>`<h1>Tell us your problem</h1><form class="box" id="f"><div class="g"><div><label for="n">Name</label><input id="n" name="name" autocomplete="name" maxlength="100" required></div><div><label for="e">Email</label><input id="e" name="email" type="email" autocomplete="email" maxlength="120" required></div><div><label for="b">Business</label><input id="b" name="business" autocomplete="organization" maxlength="120" required></div><div><label for="s">Need</label><select id="s" name="need"><option>30-Day Free Trial</option><option>Lead reply</option><option>Quote and payment follow-up</option><option>Back-office admin</option><option>Something else</option></select></div><div><label for="t">Trade, city and state</label><input id="t" name="trade" maxlength="120" required></div><div><label for="ph">Mobile (optional)</label><input id="ph" name="phone" type="tel" autocomplete="tel" maxlength="30"></div></div><label for="p">What's the problem?</label><textarea id="p" name="problem" rows="4" maxlength="2000" required></textarea><input name="website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true"><p><label style="font-weight:500"><input type="checkbox" name="email_consent" value="yes" required style="width:auto"> I agree to be contacted by email about this request.</label><label style="font-weight:500"><input type="checkbox" name="sms_consent" value="yes" style="width:auto"> Optional: I agree to receive text messages from ToolsBunny about this request at the number above. Message frequency varies. Message and data rates may apply. Reply STOP to opt out, HELP for help. See the <a href="/privacy/">privacy policy</a>.</label></p><button class="btn c" type="submit">Send request</button><p id="st" role="status"></p>${WA?`<p>Prefer to chat? <a href="${WAURL}" target="_blank" rel="noopener noreferrer">Message us on WhatsApp<span class="sr"> (opens in a new tab)</span></a>.</p>`:""}${PHONE?`<p>Prefer to talk? Call <a href="tel:${PHONE.replace(/[^+\d]/g,"")}">${PHONE}</a>.</p>`:""}<div id="res" hidden><div class="box" id="out"></div><button class="btn" type="button" id="cp2">Copy</button><a class="btn" id="mail">Open email app</a></div></form>`,
privacy:()=>`<h1>Privacy Policy</h1><p>Last updated ${UPDATED}.</p><div class="box"><h2 style="margin-top:0">Who we are</h2><p>This site and the ToolsBunny service are run by ${LEGAL}${ADDR?`, ${ADDR}`:""}. Questions or requests: <a href="mailto:${EMAIL}">${EMAIL}</a>${PHONE?` or ${PHONE}`:""}.</p>
<h2>What we collect</h2><ul><li><b>Enquiry form:</b> your name, email, business name, trade and location, optional mobile number, and what you tell us about your problem.</li><li><b>Text-message consent:</b> if you tick the optional box, we keep a record of that choice, the number, and when and where you gave it.</li><li><b>Client lead data:</b> when a business uses our service, we handle its customers' names, phone numbers, email addresses, addresses, messages and job details, only to run the service for that business.</li><li><b>Website analytics:</b> pages viewed, device type and approximate location, only if you accept analytics cookies.</li></ul>
<h2>How we use it</h2><p>To reply to you, run a free trial or service you asked for, send the messages you agreed to, keep records, prevent abuse, and meet legal duties. We don't sell personal information. We don't use it for advertising and we don't share it for cross-context behavioral advertising.</p>
<h2>Text messages</h2><p>Text messages are optional and sent only if you opt in on our form, or if you contact a business that uses our service. We text about your request. Message frequency varies. Message and data rates may apply. Reply STOP to opt out at any time and HELP for help. Consent is not a condition of buying anything. Mobile numbers and text-message consent are not shared with third parties or affiliates for marketing or promotional purposes.</p>
<h2>Who processes it for us</h2><p>We use service providers to run the site and the service. These include website hosting (Netlify), form and email handling (Google Workspace and Google Apps Script), analytics (Google Analytics, only with your consent), WhatsApp if you message us there (your number and message are handled by WhatsApp under its own terms), and messaging, calendar and CRM tools used for a client's account. They may process data only to provide their service to us.</p>
<h2 id="analytics">Cookies and analytics</h2><p>We use Google Analytics to see how visitors use this site. It sets cookies and collects data such as pages viewed, device type and approximate location. It is off until you click Accept in the cookie notice. You can change your choice at any time with <b>Cookie settings</b> in the footer, and you can also block cookies in your browser.</p>
<h2>When we act for a business</h2><p>When we work for a home-service business, we handle its customers' information on that business's behalf. If you are one of those customers and want to see, correct or delete your information, contact the business first. You can also email us and we will pass your request on.</p>
<h2>How long we keep it</h2><p>We keep information only as long as needed for the purposes above or as the law requires, then delete or de-identify it. Ask us to delete it sooner by email.</p>
<h2>Your choices and rights</h2><p>You can ask to see, correct or delete your information, or to stop texts or emails, by emailing <a href="mailto:${EMAIL}">${EMAIL}</a>. California and some other states give residents extra rights, such as the right to know what we hold, to delete or correct it, and not to be treated worse for using these rights. We respond within the time the law requires.</p>
<h2>Where data is processed</h2><p>${LEGAL} operates from India and serves businesses in the United States. Information you give us may be processed in India and in the United States, including by the service providers listed above.</p>
<h2>Security and children</h2><p>We use reasonable safeguards, but no system is perfectly secure. Our service is for businesses and is not directed to children under 13.</p>
<h2>Changes</h2><p>If we change this policy we will update the date above. Material changes will be posted here.</p></div>`,
terms:()=>`<h1>Terms of Service</h1><p>Last updated ${UPDATED}.</p><div class="box"><p>These terms cover your use of this website and the services of ${LEGAL}${ADDR?` (${ADDR})`:""} ("ToolsBunny", "we"). Your written quote adds to these terms and controls where they differ.</p>
<h2>The service</h2><p>Scope, price and limits are set out in your written quote. We reply to leads, book visits, follow up on quotes and invoices, send reminders and review requests, and help with back-office admin, as described there.</p>
<h2>Fees</h2><p>Fees are a one-time setup fee, a monthly fee, and the monthly plan price and one-time setup fee shown in the current pricing page. The trial period is 30 days. The written order must identify the setup fee, monthly plan price and any additional third-party or usage charges before activation.</p>
<h2>Cancelling</h2><p>After the free trial the service is month to month. Either side may end it with 30 days' notice in writing. Email is fine.</p>
<h2>Your responsibilities</h2><p>You confirm that you may lawfully contact the people whose details you share with us, and that you have, or will help us collect, the consent the law requires before we text or call them. You give us accurate information and the access the job needs. You stay responsible for the work you do for your customers.</p>
<h2>Text messaging</h2><p>Messages we send for you carry your business name and STOP and HELP instructions. We honor opt-outs right away. Message frequency varies and message and data rates may apply. Carriers are not liable for delayed or undelivered messages. Text messages for this website's enquiry form are sent only to people who opted in on the form.</p>
<h2>What we don't do</h2><p>We refuse spam, fake reviews, threatening collection messages and anything unlawful. We may pause or end a service that breaks this rule.</p>
<h2>No guarantees</h2><p>We make sure replies and follow-ups happen. We don't guarantee revenue, bookings or results. The service and this website are provided "as is" without warranties of any kind, to the extent the law allows.</p>
<h2>Your data</h2><p>Your data is yours. We use it only to provide the service, as described in our <a href="/privacy/">Privacy Policy</a>. On request we will return or delete it when the service ends.</p>
<h2>Liability</h2><p>To the extent the law allows, we are not liable for indirect, incidental or lost-profit damages, and our total liability for any claim is limited to the fees you paid us in the three months before the claim.</p>
<h2>Law and changes</h2><p>These terms are governed by the laws of ${LAW||"the place where "+LEGAL+" is established"}. We may update these terms and will change the date above when we do. Continued use means you accept the update.</p>
<h2>Contact</h2><p><a href="mailto:${EMAIL}">${EMAIL}</a></p></div>`};

const steps=`<div class="g"><div class="box"><h3>1. We learn your business</h3><p>Prices, service area, emergencies, crews and CRM.</p></div><div class="box"><h3>2. 30-Day Free Trial</h3><p>The trial period is 30 days. Confirm any setup, messaging or third-party costs in writing before activation.</p></div><div class="box"><h3>3. Stay only if it helps</h3><p>Month to month, with 30 days' notice to leave.</p></div></div>`;
for(const [k,v] of Object.entries(S))P[k]=()=>`<h1>${v[0]} ${v[1]}</h1><p>${v[2]}</p><div class="box ${v[4]}"><h3>What you get</h3><ul>${v[3].map(x=>`<li>${x}</li>`).join("")}</ul></div><a class="btn c" href="/contact/">Ask for a quote</a><a class="btn" href="/lead-follow-up-service-pricing/">See prices</a><h2>Other services</h2>${cards(S)}`;
for(const [k,v] of Object.entries(I))P[k]=()=>`<h1>${v[0]} ${v[1]}</h1><p>${v[2]}</p><h2>Where we'd start</h2>${cards({[v[3]]:S[v[3]]})}<a class="btn" href="/missed-call-text-back-demo/">Try the demo</a>${cta}`;
P["404"]=()=>`<h1>Page not found</h1><p>That page does not exist or has moved.</p><a class="btn c" href="/">Go home</a> <a class="btn" href="/contact/">Contact us</a>`;
const copy=(el,b)=>navigator.clipboard.writeText(el.textContent).then(()=>b.textContent="Copied").catch(()=>b.textContent="Select the text and copy");
const init={
pricing(){},
home(){sim($("hsim"),false)},
demo(){demos()},
calculator(){const f=()=>{for(const i of[1,2,3])$("v"+i).textContent=$("c"+i).value;$("loss").textContent=Math.round($("c1").value*$("c2").value/100*$("c3").value/100*Math.max(0,$("c4").value)).toLocaleString("en-US",{style:"currency",currency:"USD",maximumFractionDigits:0})};for(const i of[1,2,3,4])$("c"+i).oninput=f;f()},
writer(){const f=()=>{const n=$("w2").value||"[name]",b=$("w3").value||"[your business]",d=$("w4").value||"[details]";$("msg").textContent={pay:`Hi ${n}, a friendly reminder from ${b}: the payment of ${d} is still open. Could you let us know when to expect it? If you've already paid, please ignore this. Thank you.`,quote:`Hi ${n}, this is ${b}. Just checking on our quote for ${d}. Any questions we can answer?`,appt:`Hi ${n}, a reminder from ${b} about your appointment: ${d}. Reply here if you need to change it.`}[$("w1").value];$("cp").textContent="Copy message"};for(const i of[1,2,3,4])$("w"+i).oninput=f;$("cp").onclick=()=>copy($("msg"),$("cp"));f()},
contact(){$("f").onsubmit=async e=>{e.preventDefault();const form=e.target,d=new FormData(form);if(d.get("website"))return;d.delete("website");const text=[...d].map(x=>x.join(": ")).join("\n");
const fallback=m=>{$("st").textContent=m+" Copy the text below and email it to "+EMAIL+".";$("out").textContent=text;$("res").hidden=false;$("mail").href="mailto:"+EMAIL+"?subject=Enquiry&body="+encodeURIComponent(text);$("cp2").onclick=()=>copy($("out"),$("cp2"))};
if(!FORM_ENDPOINT)return fallback("Not sent yet.");
const btn=form.querySelector(".btn.c");btn.disabled=true;$("st").textContent="Sending…";
try{const r=await fetch(FORM_ENDPOINT,{method:"POST",body:new URLSearchParams(d),signal:AbortSignal.timeout?AbortSignal.timeout(15000):undefined});const j=await r.json();if(!j.ok)throw 0;form.reset();window.gtag&&gtag("event","generate_lead");$("st").textContent="Request received. We'll reply by email."}catch(x){fallback("We couldn't confirm it was sent. It may still have arrived, so please do not send it twice.")}btn.disabled=false}}};

/* ---- analytics consent: Google Analytics loads only after "Accept" ---- */
const ck={get(){try{return localStorage.getItem("tb_consent")}catch(e){return null}},set(v){try{localStorage.setItem("tb_consent",v)}catch(e){}}};
function loadGA(){if(window.__ga)return;window.__ga=1;window["ga-disable-"+GA]=false;window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag("js",new Date());gtag("config",GA,{anonymize_ip:true});const s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id="+GA;document.head.appendChild(s)}
function banner(){if($("cb"))return;const b=document.createElement("div");b.id="cb";b.setAttribute("role","region");b.setAttribute("aria-label","Cookie notice");
b.innerHTML='<p>We use Google Analytics cookies to see which pages help visitors. They stay off unless you accept. <a href="/privacy/#analytics">Details</a></p><div><button class="btn" data-ck="no">Decline</button><button class="btn c" data-ck="yes">Accept</button></div>';document.body.appendChild(b);}
document.addEventListener("click",e=>{const b=e.target.closest("[data-ck]");if(b){ck.set(b.dataset.ck);if(b.dataset.ck==="yes")loadGA();else window["ga-disable-"+GA]=true;$("cb")?.remove();return}if(e.target.id==="ckset")banner()});
if(ck.get()==="yes")loadGA();else if(ck.get()===null)banner();
/* floating WhatsApp button */
if(WA&&!$("wa")){const a=document.createElement("a");a.id="wa";a.className="wa";a.href=WAURL;a.target="_blank";a.rel="noopener noreferrer";a.setAttribute("aria-label","Chat on WhatsApp (opens in a new tab)");
a.innerHTML='<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 2a8 8 0 1 1-4.2 14.8l-.4-.2-2.6.7.7-2.5-.3-.4A8 8 0 0 1 12 4Zm-3 3.5c-.3 0-.7.1-1 .5-.4.4-1 1.1-1 2.5s1 2.8 1.2 3c.1.2 2 3.2 5 4.4 2.4 1 2.9.8 3.4.7.6-.1 1.8-.8 2-1.5.3-.7.3-1.3.2-1.5l-.6-.3-1.800-.9c-.3-.1-.5-.1-.7.200l-.8 1c-.1.200-.3.200-.6.100-.3-.1-1.200-.4-2.200-1.400-.8-.8-1.400-1.700-1.500-2-.2-.3 0-.4.100-.6l.5-.6.300-.5v-.5l-.8-2c-.2-.5-.4-.5-.6-.5Z"/></svg><span>WhatsApp</span>';document.body.appendChild(a)}
/* emoji are decoration: hide them from screen readers */
function hideEmoji(root){const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),L=[],re=/^(\s*)((?:\p{Extended_Pictographic}\uFE0F?\u200D?)+)\s+/u;while(w.nextNode())L.push(w.currentNode);
for(const n of L){const m=n.nodeValue.match(re);if(!m||n.parentElement.closest("[aria-hidden]"))continue;const sp=document.createElement("span");sp.setAttribute("aria-hidden","true");sp.textContent=m[2];n.nodeValue=n.nodeValue.slice(m[0].length);n.parentNode.insertBefore(sp,n);n.parentNode.insertBefore(document.createTextNode(" "),n)}}
/* Page text from build/content.py (window.TBC) is only loaded while building; the built pages already contain it. */
function tbc(k){const t=window.TBC&&TBC[k];if(!t)return null;const base=P[k]?P[k]():"";return t.split("{{BASE_NO_CTA}}").join(base.split(cta).join("")).split("{{BASE}}").join(base).split("{{CARDS_S}}").join(cards(S)).split("{{CTA}}").join(cta)}
/* upgrade: home, pricing, trade pages */
const T="Start Your 30-Day Free Trial",go=`<a class="btn c" href="/contact/">${T}</a>`;
const sec=(h,b)=>`<h2>${h}</h2>${b}`,box=(a,c="")=>`<div class="g">${a.map(([h,p])=>`<div class="box ${c}"><h3>${h}</h3><p>${p}</p></div>`).join("")}</div>`;
const faq=a=>sec("Frequently asked questions",a.map(([q,x])=>`<details><summary>${q}</summary><p>${x}</p></details>`).join(""));
const end=h=>`<div class="box lav final"><h2>${h}</h2>${go}</div>`;
const PL=[["Solo",199,299,"Solo contractors, individual operators and small businesses","Essential lead follow-up without additional office staff.",["Missed call text-back","Automated lead response","Lead and estimate follow-up"]],
["Growth",249,349,"Growing companies juggling more enquiries and open estimates","More complete lead follow-up and customer reactivation.",["Everything in Solo","Quote reminders and reactivation","Appointment coordination"]],
["Pro",399,499,"Established and larger contractor operations","Advanced and customized business communication workflows.",["Everything in Growth","Customized workflows","Broader operational support"]]];
const plans=()=>`<div class="g plans">${PL.map(([n,m,s,w,p,f],i)=>`<div class="box ${i==1?"pop":""}"><h3>${n}</h3><div class="big">$${m}<small>/month</small></div><p><b>$${s} one-time setup fee</b></p><p>${p}</p><p>For: ${w}.</p><ul>${f.map(x=>`<li>${x}</li>`).join("")}</ul>${go}</div>`).join("")}</div>`;
const tbl=(h,r)=>`<div class="tw" tabindex="0"><table class="tbl"><tr>${h.map(x=>`<th>${x}</th>`).join("")}</tr>${r.map(x=>`<tr><th scope="row">${x[0]}</th>${x.slice(1).map(y=>`<td>${y}</td>`).join("")}</tr>`).join("")}</table></div>`;
const Y="Included",N="Not included";
const compare=()=>sec("Compare plans",tbl(["Feature","Solo","Growth","Pro"],[["Missed call text-back",Y,Y,Y],["Automated lead response",Y,Y,Y],["Lead follow-up",Y,Y,Y],["Estimate follow-up",Y,Y,Y],["Quote reminders",N,Y,Y],["Customer reactivation",N,Y,Y],["Appointment coordination",N,Y,Y],["Workflow customization","Standard setup","Standard setup","Customized"],["Reporting","Basic","Basic","Expanded"],["Customer support","Email","Email","Priority email"]])+`<p><small>Workflow scope, integrations and support are confirmed in your written plan before trial activation.</small></p>`);
const staff=()=>sec("ToolsBunny vs. Hiring Additional Office Staff",tbl(["","ToolsBunny","Additional employee"],[["Monthly cost","$199–$399 subscription","Wages, payroll taxes and any benefits"],["Initial setup","$299–$499 one time","Recruiting and training time"],["Availability","Configured automatic replies run any hour","Scheduled working hours"],["Repetitive follow-up","Sent on a set schedule","Competes with other duties"],["Lead response","Automatic first text","Depends on who is free"],["Scalability","Change plan","Hire and train more"],["Management","You approve messages and rules","Ongoing supervision"],["Human judgment","Limited: hands off to you","Strong"],["Complex customers","Your team handles them","Can handle them directly"]])+`<p>ToolsBunny automates configured repetitive communication and follow-up workflows, allowing your team to focus on work that requires human judgment.</p>`);
const how=sec("How ToolsBunny works",box([["1. Onboarding","You share your services, hours, service area and how you want customers answered. We set up the messages for your approval."],["2. Workflows run","Missed calls and new leads get a text. Estimates and quotes get follow-ups until the customer replies or opts out."],["3. You take over","You are notified when someone is ready to book or needs a person."]]));
const trust=sec("What to expect",box([["Remote service","ToolsBunny operates remotely from India and serves US contractors. Work is arranged online and in writing."],["Your customer data","Used to run your follow-up workflows. See our <a href='/privacy/'>Privacy Policy</a>."],["Limits","We do not answer live calls as a receptionist or guarantee booked jobs. Texting is subject to consent rules and carrier delivery."]]));
const demo=`<div id="demo7"></div>`;
const FQ=[["How long is the free trial?","30 days."],["What does it cost afterwards?","Solo $199, Growth $249 or Pro $399 per month, plus a one-time setup fee of $299, $349 or $499. Prices are the same in every US state."],["Does it replace my office staff?","No. It handles configured repetitive follow-up. People handle judgment calls."],["Where are you based?","We operate remotely from India and serve US contractors."]];
P.home=()=>`<section class="hero"><h1>Never Lose Another Contractor Lead to a Missed Call.</h1><p>ToolsBunny helps US contractors respond to missed calls, follow up on estimates, coordinate appointment requests and recover lost opportunities — without adding office staff.</p>${go}<a class="btn" href="#demo7">Explore Interactive Walkthrough</a></section>${sec("See a missed call become an appointment",demo)}${how}${sec("Services",cards(S))}${sec("Industries served",`<p><a href="${U("roofing")}">Roofing</a>, <a href="${U("hvac")}">HVAC</a>, <a href="${U("plumbing")}">plumbing</a>, <a href="${U("solar")}">solar</a>, <a href="${U("remodeling")}">remodeling</a>, <a href="${U("restoration")}">restoration</a>, <a href="${U("pest-control")}">pest control</a> and more.</p>`)}${sec("Why contractors choose ToolsBunny",box([["Done for you","We configure the workflows with you."],["Built for the field","Customers hear back while you are on a job."],["Clear pricing","Three plans, the same nationwide."]]))}${sec("Pricing",plans()+`<p><a href="${U("pricing")}">Compare all features</a></p>`)}${trust}${faq(FQ)}${end("Answer the next missed call, even when you can’t.")}`;
P.pricing=()=>`<h1>Contractor Lead Follow-Up Pricing</h1><p>Three plans. One price across the US. Each starts with a 30-Day Free Trial.</p>${plans()}${compare()}${staff()}${faq(FQ.slice(0,3))}${end("Try ToolsBunny Free for 30 Days")}`;

const ab=P.about;delete (window.TBC||{}).about;P.about=()=>ab()+sec("Why ToolsBunny exists",`<p>Contractors lose enquiries when they are too busy working to reply. ToolsBunny sets up the follow-up for them.</p>`)+how+trust;
init.home=()=>{const e=$("demo7");e&&sim(e,true)};init.pricing=()=>{};
if(!$("app").firstElementChild)$("app").innerHTML=tbc(PAGE)||P[PAGE]();
hideEmoji(document.body);
init[PAGE]?.();closeAll();
window.__r={P,S,I,PR};
