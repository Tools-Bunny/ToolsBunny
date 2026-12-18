#!/usr/bin/env python3
import json as _j, os as _o
SL = _j.load(open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), "src", "slugs.json")))
"""Generates build/src/content.js (window.TBC) from build/content_trades.py and the query matrix.

    python3 build/content.py [path/to/ToolsBunny_Search_Query_Matrix.xlsx]
    python3 build/build.py

TBC holds page HTML. Tokens replaced in app.js: {{CTA}}, {{BASE}} (the original page), {{BASE_NO_CTA}}, {{CARDS_S}}.
Needs: python3, openpyxl (only for the Locations sheet).
"""
import json, re, os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_trades import T, SV
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XLSX = sys.argv[1] if len(sys.argv) > 1 else R + '/build/data/ToolsBunny_Search_Query_Matrix.xlsx'
src = open(R + '/build/src/app.js').read()
PR = json.loads(re.search(r'const PR=(\{.*?\});', src).group(1))
e = lambda s: html.escape(s, quote=False)
usd = lambda n: '$' + format(n, ',')
rg = lambda a, b: usd(a) + '–' + usd(b)
NM = {'roofing': 'roofing', 'hvac': 'HVAC', 'plumbing': 'plumbing', 'solar': 'solar', 'pest-control': 'pest control', 'pool-service': 'pool service',
      'landscaping': 'landscaping', 'restoration': 'water damage restoration', 'foundation-repair': 'foundation repair', 'remodeling': 'remodeling'}
for t in T: t['nm'] = NM[t['slug']]
TB = {t['slug']: t for t in T}
TOOLS = 'your existing CRM or field-service system, where the required access and connection are supported'

def link(slug, text=None): return f'<a href="/{SL.get(slug, slug)}/">{e(text or TB[slug]["n"])}</a>'
def lc(s): return s[0].lower() + s[1:]
def faq(items): return '<div class="box">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in items) + '</div>'
def tbl(head, rows, cap=None):
    c = f'<caption>{cap}</caption>' if cap else ''
    lab = f' aria-label="{cap}"' if cap else ''
    return (f'<div class="tw" tabindex="0" role="region"{lab}><table class="tbl">' + c + '<thead><tr>' + ''.join(f'<th scope="col">{h}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join((f'<th scope="row">{c}</th>' if i == 0 else f'<td>{c}</td>') for i, c in enumerate(r)) + '</tr>' for r in rows) + '</tbody></table></div>')
def toc(items): return '<p class="toc"><b>On this page:</b> ' + ' · '.join(f'<a href="#{i}">{l}</a>' for i, l in items) + '</p>'
def price_line(t):
    return ('ToolsBunny publishes the same prices nationwide: Solo is $199 per month plus a $299 one-time setup fee; '
            'Growth is $249 per month plus a $349 one-time setup fee; Pro is $399 per month plus a $499 one-time setup fee. '
            'The trial period is 30 days. Confirm the exact workflow scope and any third-party charges in writing.')


TBC = {}

# ---------- trade pages ----------
def trade_page(t):
    n, nm, ppl, co, cont, cust, biz = t['n'], t['nm'], t['ppl'], t['co'], t['cont'], t['cust'], t['biz']
    fq = ''.join(f'<li>{e(q)}</li>' for q in t['firstq'])
    why = f'{t["why"][0]}, {t["why"][1]} or {t["why"][2]}'
    seasons = ''.join(f'<li><b>{e(l)}.</b> {e(s)}</li>' for l, s in t['seasonal'])
    page = f'''<h1>{t['emoji']} {n}</h1><p style="font-size:18px;max-width:700px">{e(t['intro'])}</p>
<a class="btn c" href="/contact/">Start Your 30-Day Free Trial</a><a class="btn" href="/missed-call-text-back-demo/">See the demo</a>
{toc([('leads','Missed calls and new leads'),('quotes','Quotes and invoices'),('repeat','Past customers'),('reviews','Reviews'),('admin','Back office'),('seasons','Busy seasons'),('faq','Questions')])}
<h2 id="leads">Missed calls and new {nm} leads</h2><p>{e(t['pain'])}</p>
<h3>When a customer calls and nobody answers</h3>
<p>Speed to lead decides it, and a {co} losing leads to missed calls is paying for enquiries it never gets to answer. ToolsBunny provides outsourced lead follow-up for {ppl} as a done-for-you service, so you do not hire or train anyone. Each missed call or new enquiry goes through the same short sequence:</p>
<ol><li>A text from your business name goes out promptly after the configured trigger, subject to setup and carrier delivery, at any hour. It works as an auto reply text message for your {biz}.</li>
<li>The text asks the first questions a {co} needs answered:<ul>{fq}</ul></li>
<li>If it sounds like {t['urgent']}, you are alerted straight away.</li>
<li>Otherwise the customer is offered real open times for a {t['visit']}, so they can request a time by text. The appointment is confirmed only if a supported calendar connection verifies availability; otherwise your team confirms it.</li></ol>
<p>This is a text-based alternative to an answering service or virtual receptionist. We do not staff a phone line or run an AI voice receptionist, so a caller who needs to talk to someone is told you will call back, and you get the alert. {e(t['resp'])}</p>
<h2 id="quotes">Estimates, quotes and unpaid invoices</h2>
<p>Why don't {cust} respond to estimates and quotes? Often because {why}. A quote nobody follows up on is not a no; it is an unanswered question.</p>
<p>We follow up every {nm} quote and estimate: {lc(t['rhythm'])}. Warm replies go straight to your team, so you spend time with people who are ready to talk. This is a service rather than software to learn, and it can sit alongside {TOOLS}. Invoice reminders are polite and never threatening, which helps {ppl} get paid faster without hurting the relationship, and helps close more {nm} estimates that would otherwise stall.</p>
<p>Need wording to start with? The <a href="/payment-and-quote-reminder-writer/">free reminder writer</a> drafts a quote follow-up or invoice reminder you can copy, and the <a href="/quote-and-invoice-follow-up-for-contractors/">follow-up page</a> shows a sample message for each trade.</p>
<h2 id="repeat">Past customers and repeat work</h2><p>{e(t['repeat'])} A customer reactivation campaign for a {co} can be as simple as a seasonal service reminder for {cust} plus a re-contact of old quotes, which also supports customer retention for {ppl}. We text past customers for your {co} only if they have agreed to hear from you, with an easy opt-out in every message. See <a href="/past-customer-reactivation-campaigns/">past-customer recall</a>.</p>
<h2 id="reviews">Reviews for your {co}</h2>
<p>The best time to ask is {t['review']}. We send the request with a direct link to your Google review page, so asking is not awkward and 5-star reviews are easier to collect. A typical text reads: "Thanks for choosing us. If you were happy with the {nm} work, would you share a quick Google review? [link]". Think of it as review request management for your {co}: we handle the asking and the timing, and we never write, post or buy reviews. Details are on the <a href="/get-more-google-reviews-for-contractors/">review requests</a> page.</p>
<h2 id="admin">Back-office help for {cont}</h2>
<p>Paperwork eats evenings. For {ppl}, we can take on {t['admin']}. Think of it as a virtual assistant for your {co}: CRM data entry in {TOOLS}, invoice drafting help for your approval, and a monthly report on leads, reply times and bookings. To outsource admin work, hand us the typing and keep the approvals. See <a href="/back-office-help-for-contractors/">back-office admin</a>.</p>
<h2 id="seasons">Busy seasons and special jobs</h2><ul>{seasons}</ul>
<h2 id="faq">Questions {ppl} ask us</h2>
{faq([
 (f'How do I get more {nm} leads and win more jobs?', f'ToolsBunny does not do lead generation, sell leads or run ads. We make sure the leads you already get are answered fast and followed up, which is often the cheapest way to grow a {biz}: more of the enquiries you pay for turn into booked jobs.'),
 (f'How should a {co} handle lead and sales follow-up?', f'Reply within minutes, ask a few useful questions, book a time, then follow an estimate until the customer decides. A few customer service tips for a {co}: reply within minutes, give a clear next step and follow up politely. That is what we run for you.'),
 (f'What software or CRM do {ppl} need for scheduling and automation?', f'You usually do not need new software. We work with what you already use, your existing CRM or field-service system, if the required connection is supported, and we do not claim one is the best CRM or the best business software for everyone. Appointment scheduling and automation tools can help, but someone still has to write the messages and watch the replies, and that is the part we do.'),
 (f'Can you work as an AI receptionist or answering service for my {co}?', 'Not as a live phone answering service or an AI voice receptionist. We reply by text and email promptly after the configured trigger, subject to setup and carrier delivery, flag emergencies and book visits. If you need calls answered live, you may want a receptionist service alongside us.'),
 (f'Is texting {cust} legal?', 'In the US, automated and marketing texts generally need the customer\'s consent, and every message must offer STOP to opt out. We use opt-in forms, STOP replies and carrier registration. This is general information, not legal advice. See the <a href="/missed-call-text-back-faq-tcpa-rules/">FAQ</a> for the rules in more detail.'),
 (f'Can I use text message marketing for my {co}?', 'Only with consent. We send service messages, follow-ups and reminders to people who contacted you or agreed to hear from you. We do not blast purchased lists.'),
 (f'What business admin tasks can you take off my plate?', f'{t["admin"][0].upper() + t["admin"][1:]}. Anything involving money or customers stays under your approval.'),
 (f'How much does lead follow-up cost for a {co}?', price_line(t) + ' <a href="/lead-follow-up-service-pricing/">See the pricing page</a>.')])}
<h2>Where we work</h2><p>We work with {ppl} across the United States. Because the service runs remotely by text and email, your location changes your busy seasons rather than how it works. See <a href="/lead-follow-up-service-areas-all-50-states/">areas we serve</a>.</p>
<h2>Other services</h2>{{{{CARDS_S}}}}{{{{CTA}}}}'''
    return page

for t in T: TBC[t['slug']] = trade_page(t)

# ---------- outdoor hub ----------
TBC['outdoor'] = f'''<h1>🌿 Pool, pest and landscaping</h1><p style="font-size:18px;max-width:700px">These trades share one pattern: repeat work grows when past customers are reminded on time, and new enquiries come in spikes tied to the season. Pick your trade for the details.</p>
<div class="g">{''.join(f'<a class="box" href="/{s}/"><h3>{TB[s]["emoji"]} {TB[s]["n"]}</h3><p>{e(TB[s]["intro"])}</p><b>See more →</b></a>' for s in ['pest-control', 'pool-service', 'landscaping'])}</div>
<h2>What these trades have in common</h2><p>Plans, routes and seasonal contracts depend on customers renewing. A reminder before the season starts, a polite nudge when a visit is skipped and a review request after good service are small jobs that rarely get done when the crew is busy. That is the part ToolsBunny takes over. See <a href="/past-customer-reactivation-campaigns/">past-customer recall</a> and <a href="/get-more-google-reviews-for-contractors/">review requests</a>.</p>{{{{CTA}}}}'''

# ---------- service pages ----------
def by_trade_rows(fn): return [[link(t['slug']), *fn(t)] for t in T]

TBC['reply'] = '{{BASE_NO_CTA}}' + f'''
<h2>How instant lead reply works for contractors</h2><ol><li>A new lead arrives from your website form, ad or a missed call.</li><li>Promptly after the configured trigger, subject to setup and carrier delivery the customer gets a text or email from your business name.</li><li>It asks the first questions for your trade and checks for emergencies.</li><li>Urgent cases are flagged to you. For other enquiries, the customer can share a preferred time. A visit is confirmed only when a supported calendar connection verifies availability; otherwise your team confirms it.</li><li>You see every conversation, and the monthly report shows reply times and bookings.</li></ol>
<h2>How fast should a company respond to a new lead?</h2>
<p>Fast enough that the customer has not yet called someone else. Our goal is a prompt reply, subject to the configured workflow, integration and carrier delivery, because most customers contact several companies and the first useful reply tends to get the visit. Faster responses matter most in these trades:</p>
{tbl(['Trade', 'How fast to respond', 'First question we ask'], by_trade_rows(lambda t: [e(t['resp']), e(t['firstq'][0])]), 'Response speed by trade')}
<h2>Missed call text back, answering service or a receptionist?</h2>
<p>If you are comparing ways to handle calls you cannot answer, this is how they usually differ. Details vary by provider, so check each one.</p>
{tbl(['Option', 'Who does the work', 'Answers live calls?', 'Instant text to the caller?', 'Follows up quotes?'], [
 ['Missed call text back software', 'You set it up and run it', 'No', 'Yes', 'Usually extra setup'],
 ['Answering service or virtual receptionist', 'Their staff answer your phone', 'Yes', 'Varies', 'Usually not'],
 ['Hiring a receptionist', 'Your employee', 'Yes, during their hours', 'If trained to', 'If you assign it'],
 ['ToolsBunny', 'Our team, done for you', 'No', 'Yes, promptly after the configured trigger, subject to setup and carrier delivery', 'Yes, day 1, 3 and 7']], 'Ways to handle missed calls')}
<h2>Questions about instant lead reply</h2>{faq([
 ('How does missed call text back work?', 'When a call goes unanswered, a text goes out to the caller promptly after the configured trigger, subject to setup and carrier delivery asking what they need. See <a href="/how-missed-call-text-back-works/">how it works</a> for the full path from form to first week.'),
 ('Is it a done-for-you missed call text back service?', 'Yes. We write the scripts with you, run the replies and hand warm leads to your team. You do not have to learn new software.'),
 ('Does it work with Jobber, Housecall Pro or GoHighLevel?', 'Compatibility depends on the exact product, account and required permissions. We confirm the specific connection during onboarding and do not claim universal compatibility. If your system has its own texting features, compare those with the proposed workflow before starting.'),
 ('What about after-hours lead response for home services?', 'Configured workflows may run outside normal business hours, subject to integration and carrier delivery. Urgent situations are routed according to the approved hand-off rules; this is not a staffed phone line.')])}
<h2>Instant reply for your trade</h2><div class="g">{''.join(f'<a class="box" href="/{t["slug"]}/"><h3>{t["emoji"]} {t["n"]}</h3><p>{e(t["resp"])}</p></a>' for t in T[:6])}</div>{{{{CTA}}}}'''

def quote_sample(t): return f'Hi [name], it\'s [business]. Just checking in on your {t["est"]}. Any questions I can answer?'
TBC['followup'] = '{{BASE_NO_CTA}}' + f'''
<h2>How quote and payment follow-up works</h2><ol><li>Each estimate or invoice is logged when it is sent.</li><li>Quote nudges go out on day 1, 3 and 7, in your voice and with your approval of the wording.</li><li>Unpaid invoices get polite reminders, never threats.</li><li>Common questions are answered, and warm replies go straight to your team.</li></ol>
<h2>Estimate follow-up text templates, by trade</h2>
<p>How many times should you follow up on a quote? Three touches in the first week is a good default for most small jobs. Large, slow decisions need a gentler rhythm that continues for longer. Here is how that looks by trade, with a sample quote follow-up text and a past-due invoice reminder you can adapt. For email, use the same wording with a short subject line such as "Your estimate".</p>
{tbl(['Trade', 'Follow-up rhythm', 'Sample quote follow-up text'], by_trade_rows(lambda t: [e(t['rhythm']), e(quote_sample(t))]), 'Estimate follow-up text templates by trade')}
<h3>Polite invoice reminder text for customers</h3><p>The same template works for every trade. A past due invoice reminder should be short, friendly and easy to act on: "Hi [name], a friendly reminder from [business] that the invoice for your job is still open. Could you let us know when to expect it? Here is the link to pay: [link]."</p>
<h2>Why customers do not respond to estimates</h2><ul><li><b>They are comparing.</b> Most people collect two or three quotes. A friendly check-in keeps you in the running.</li><li><b>Nobody explained the next step.</b> Every follow-up should say what happens if they say yes.</li><li><b>The decision is bigger than the price.</b> Financing, insurance, a spouse or timing may be the real hold-up.</li></ul>
<h2>Questions about quote and invoice follow-up</h2>{faq([
 ('How do I follow up on unpaid invoices without being rude?', 'Keep it short, friendly and specific: the invoice, the amount and an easy way to pay. We send the first reminder politely and escalate gently. We do not send threatening collection messages.'),
 ('Can I write my own follow-up first?', 'Yes. The <a href="/payment-and-quote-reminder-writer/">free reminder writer</a> drafts an unpaid invoice, quote follow-up or appointment reminder you can copy and send from your own phone.'),
 ('Is this a quote and invoice follow-up service or software?', 'It is a service. We run the follow-up for you, and it can sit alongside the tools you already use.'),
 ('How do I stop leads going cold?', 'Follow up on a schedule, keep each message short and useful, and hand warm replies to a person quickly. That is what this service does.')])}
{{{{CTA}}}}'''

def recall_row(t): return [e(t['repeat'].split('. ')[0] + '.')]
TBC['recall'] = '{{BASE_NO_CTA}}' + f'''
<h2>How past-customer recall works</h2><ol><li>We take the list of customers and old quotes you already have.</li><li>Only people who may be contacted are included, and every message has an easy opt-out.</li><li>Reminders go out before each season or service due date, in your voice.</li><li>Replies that want a visit are booked or handed to your team.</li></ol>
<h2>Reminders and reactivation, by trade</h2>
<p>A customer reactivation campaign does not need to be clever. It needs to arrive at the right time. Here is what that looks like for each trade, followed by a sample maintenance or seasonal reminder text you can adapt. The same wording works as an annual service reminder template.</p>
{tbl(['Trade', 'What brings customers back'], by_trade_rows(recall_row), 'Reminders and reactivation by trade')}
<h3>Sample maintenance reminder text</h3><p>"Hi [name], it\'s [business]. It is time for your annual service check. Want us to book a time that suits you? Reply STOP to opt out." Adapt it for any trade.</p>
<h2>Questions about past-customer recall</h2>{faq([
 ('How do I bring back past customers?', 'Start with the people who already know you: last year\'s customers and quotes that never closed. A short, friendly message with an easy way to book, sent before the season starts, does most of the work.'),
 ('How do I re-engage old quotes?', 'Reference the original job, ask whether it is still needed and offer to update the price or timing. We send that message once, then follow up if they reply.'),
 ('Can you send seasonal reminder texts for home service customers?', 'Yes, to customers who have agreed to receive them. Every message includes STOP to opt out, and we honor opt-outs right away.')])}
{{{{CTA}}}}'''

def review_row(t): return [e(t['review'][0].upper() + t['review'][1:])]
TBC['reviews'] = '{{BASE_NO_CTA}}' + f'''
<h2>How review requests work for contractors</h2><ol><li>When a job is marked complete, a request goes out at the right time.</li><li>The text or email links directly to your Google review page.</li><li>Happy customers leave a review; unhappy ones can reply to you first.</li><li>You see the results in the monthly report.</li></ol>
<h2>When to ask for a review, by trade</h2>
<p>When should you ask a customer for a review? Soon after the job, while the result is fresh. Here is the best moment for each trade, followed by a sample review request text template that includes the review link.</p>
{tbl(['Trade', 'When to ask'], by_trade_rows(review_row), 'When to ask for a review by trade')}
<h3>Sample review request text</h3><p>"Thanks for choosing us, [name]. If you were happy with the work, would you share a quick Google review? [review link]" Keep it short and let the link do the work.</p>
<h2>Questions about review requests</h2>{faq([
 ('How do I get more Google reviews for my company?', 'Ask every happy customer, ask soon after the job, and make it one tap with a direct link. Most customers are glad to help but never get asked.'),
 ('Do you manage reviews or write them for me?', 'No. This is a review request service, not review writing. We never write, buy or incentivise fake reviews, and we refuse requests to.'),
 ('How do I get 5-star reviews?', 'You cannot guarantee stars, but you can make sure satisfied customers are asked. Good service, a friendly request and a direct link give the best chance.')])}
{{{{CTA}}}}'''

TBC['back-office'] = '{{BASE_NO_CTA}}' + f'''
<h2>What we take on</h2><ul><li><b>Data entry and CRM updates:</b> new customers, job details and notes entered in {TOOLS}.</li><li><b>Invoice drafts:</b> prepared for your approval, never sent without it.</li><li><b>Monthly report:</b> leads, reply times and bookings in one page.</li><li><b>Office admin:</b> scheduling, reminders and routine paperwork.</li></ul>
<h2>Back-office work by trade</h2>{tbl(['Trade', 'Typical admin we take on'], by_trade_rows(lambda t: [e(t['admin'][0].upper() + t['admin'][1:])]), 'Admin by trade')}
<h2>Outsourced back office, run from India</h2><p>ToolsBunny is run from India and serves home-service businesses in the United States. That keeps outsourced admin and virtual assistant support affordable for small contractors, and it lets work like data entry and report preparation continue while your team is on site. You stay in charge: money, customer messages and anything important stay under your approval, and your data stays yours. See <a href="/privacy/">privacy</a> for where it is processed.</p>
<h2>Questions about back-office help</h2>{faq([
 ('Can you act as a virtual assistant for my home service business?', 'For the admin tasks above, yes. We are not a general assistant, and if something is outside our scope we say so.'),
 ('Is offshore admin support safe for a US business?', 'We ask only for the access the job needs, keep invoices and messages under your approval, and honor your ownership of the data. Read our <a href="/privacy/">privacy policy</a> for how information is handled.')])}
{{{{CTA}}}}'''

# ---------- home & shared pages ----------
TBC['home'] = '{{BASE_NO_CTA}}' + f'''
<h2>Lead follow-up for contractors and home service businesses</h2>
<p>ToolsBunny is a done-for-you lead follow-up service for small contractors. We handle missed call text back for home service businesses, reply to new enquiries, coordinate appointment requests, follow up on quotes and invoices, and keep your records straight, so you do not need new software or a new hire.</p>
<h2>How to stop losing leads as a contractor</h2><ul><li><b>Reply fast.</b> Most customers contact several companies, and speed to lead decides who gets the visit.</li><li><b>Book, do not just answer.</b> Offer real times instead of asking them to call back.</li><li><b>Follow up.</b> Leads that go cold usually need two or three friendly nudges.</li><li><b>Keep records.</b> Every conversation logged means nothing falls through the cracks.</li></ul>
<h2>Run from India, built for the US</h2><p>ToolsBunny is outsourced lead follow-up for US contractors, operated from India, and it serves home-service businesses across the United States. Working remotely by text and email keeps the service affordable, and it lets us reply and handle admin while your crew is on site. See <a href="/lead-follow-up-service-areas-all-50-states/">where we work</a> and <a href="/about/">about us</a>.</p>{{{{CTA}}}}'''

TBC['pricing'] = '{{BASE_NO_CTA}}' + '<p>See the nationwide Solo, Growth and Pro plans above. Prices are the same in every US state.</p>'


TBC['faq'] = '{{BASE_NO_CTA}}' + f'''
<h2>Texting rules and consent</h2><p>US texting rules are strict. This section is general information, not legal advice, so check your own situation with a lawyer.</p>{faq([
 ('Is missed call text back legal?', 'Generally yes when it is a reply to someone who just contacted you about their own request, and when it identifies your business and offers STOP. Marketing messages are treated differently and need more consent.'),
 ('What are the TCPA text message rules for contractors?', 'The Telephone Consumer Protection Act limits automated texts and calls. Marketing texts generally need prior express written consent, and penalties for breaking the rules can be significant. Keep records of when and how each customer agreed.'),
 ('Is it legal to text customers without consent?', 'Replying to someone who contacted you is usually fine. Sending marketing or reminder texts to people who never agreed generally is not. When in doubt, get consent first.'),
 ('How do I get opt-in consent for texting customers?', 'Add a clear checkbox or line on your forms, in your own words, saying the customer agrees to receive texts from your business. Keep a record of the date and the number. Our <a href="/contact/">contact page</a> shows sample wording.'),
 ('What is A2P 10DLC registration for a small business?', 'It is the carrier registration US business texting needs on standard 10-digit numbers. You register your brand and the type of messages you send. It can take a few weeks, so we start early. Email can start sooner.'),
 ('What are STOP and HELP keywords?', 'Customers can reply STOP to opt out and HELP to get help. Text compliance means carriers expect businesses to honor both. We do, right away.')])}
<h2>Working with us</h2>{faq([
 ('Can you work with my current tools?', 'We aim to work with whatever you use, your existing CRM or field-service system, if the required connection is supported, and say so if something will not work.'),
 ('Do you run from the US?', 'ToolsBunny is run from India and serves businesses in all 50 US states and Washington, D.C. See <a href="/lead-follow-up-service-areas-all-50-states/">areas we serve</a>.')])}
{{{{CTA}}}}'''

TBC['how'] = '{{BASE_NO_CTA}}' + f'''
<h2>How does missed call text back work?</h2><ol><li><b>A call goes unanswered.</b> A supported phone integration or agreed call-routing setup identifies an eligible missed call.</li><li><b>A text is sent.</b> After the configured trigger, subject to setup, consent and carrier delivery, the caller receives an approved message from your business.</li><li><b>The enquiry is routed.</b> The customer can share what they need, and the reply is sent to the person responsible under the agreed hand-off rules.</li><li><b>A visit is coordinated.</b> The customer can share a preferred time. An appointment is confirmed only when a supported calendar connection verifies availability; otherwise your team confirms it.</li><li><b>Follow-up continues.</b> Approved estimate reminders and other agreed workflows run according to their own timing and stop conditions.</li></ol><p>Texting requires appropriate consent and may require carrier registration. Confirm the exact phone, CRM and calendar setup before activation. See the <a href="/missed-call-text-back-faq-tcpa-rules/">FAQ</a>.</p>{{{{CTA}}}}'''

TBC['calculator'] = '{{BASE_NO_CTA}}' + f'''
<h2>How the calculator works</h2><p>It multiplies four numbers: enquiries a month, the share missed or answered late, your close rate and your average job value. With the starting values, 40 enquiries × 25% missed × 20% close rate × $3,000 comes to about $6,000 a month tied to slow replies.</p>
<h2>How much do missed calls cost a contractor?</h2><p>The cost of missed calls for contractors depends on job value. One missed roofing or remodeling enquiry can be worth thousands, while a missed drain call is worth less but happens more often. Try your own numbers. The result is an estimate for lead response time and missed revenue, not a promise.</p>{{{{CTA}}}}'''

TBC['writer'] = '{{BASE_NO_CTA}}' + f'''
<h2>Example messages you can copy</h2><p>The reminder writer above doubles as a free quote follow-up message generator. These examples show the tone to aim for: short, friendly and specific.</p><div class="g">
<div class="box"><h3>Invoice reminder text message template</h3><p>Hi [name], a friendly reminder from [business]: your invoice of [amount] is still open. Could you let us know when to expect it? If you have already paid, please ignore this.</p></div>
<div class="box"><h3>Payment reminder message for customers</h3><p>Hi [name], this is [business]. Payment for [job] is due on [date]. Here is the link to pay: [link]. Thank you!</p></div>
<div class="box"><h3>Quote follow-up message</h3><p>Hi [name], this is [business]. Just checking on our quote for [job]. Any questions we can answer?</p></div>
<div class="box"><h3>Appointment reminder text template</h3><p>Hi [name], a reminder from [business] about your appointment on [day] at [time]. Reply here if you need to change it.</p></div>
<div class="box"><h3>Friendly payment reminder text</h3><p>Hi [name], hope the [job] is working well. A quick nudge that the payment of [amount] is still open. Thanks so much!</p></div>
<div class="box"><h3>Overdue invoice message to customer</h3><p>Hi [name], the invoice of [amount] from [date] is now overdue. Please let us know today when we can expect payment or if there is a problem we can help with.</p></div></div>{{{{CTA}}}}'''

TBC['demo'] = '{{BASE_NO_CTA}}' + f'''
<h2>What the demo shows</h2><p>It is a missed call text back demo and lead follow-up demo for contractors, using a made-up roofing business. You will see an illustrative missed call, a sample text exchange, a human hand-off, estimate follow-up and a review request. The example uses sample data and is not a live connection to a contractor account.</p>{{{{CTA}}}}'''

TBC['contact'] = '{{BASE}}' + f'''
<h2>Text-message consent wording for your own forms</h2><p>If your business texts customers, your forms need clear consent. Here is sample wording, adapted from our own form, for a home-service business. It is general information, not legal advice.</p>
<div class="box butter"><p style="margin:0">"I agree to receive text messages from [Business name] about my request, including appointment reminders and follow-ups. Message frequency varies. Message and data rates may apply. Reply STOP to opt out, HELP for help. Consent is not a condition of purchase."</p></div>'''

# ---------- areas ----------
def areas_page():
    from openpyxl import load_workbook
    ws = load_workbook(XLSX, read_only=True)['Locations']
    rows = [r for r in ws.iter_rows(values_only=True)]
    states, metros, in_m = [], [], False
    for r in rows[1:]:
        if r[0] is None: continue
        if r[0] == 'Metro': in_m = True; continue
        (metros if in_m else states).append(r)
    drv2slugs = [('hurricane', ['roofing', 'restoration']), ('hail', ['roofing', 'restoration']), ('termite', ['pest-control']), ('cooling', ['hvac']), ('pool', ['pool-service', 'solar']),
                 ('snow', ['landscaping', 'plumbing', 'roofing']), ('foundation', ['foundation-repair']), ('wet climate', ['restoration'])]
    slugify = lambda s: s.lower().replace(' ', '-')
    out = ['<h1>📍 Areas we serve</h1><p style="font-size:18px;max-width:700px">ToolsBunny works with home-service businesses in all 50 US states and Washington, D.C. We run the service remotely from India, by text and email, so your location changes your busy seasons rather than how it works.</p>',
           '<p>Pick your state to see what drives demand there and which trades are most affected. Prices are the same in every US state. See <a href="/lead-follow-up-service-pricing/">pricing</a>.</p>',
           '<p class="toc"><b>Jump to:</b> ' + ' · '.join(f'<a href="#{slugify(s[0])}">{s[1]}</a>' for s in states) + '</p>']
    rows_ = []
    for s, code, drivers, note in [r[:4] for r in states]:
        ds = [d.strip() for d in drivers.split(';')]
        gen = ds == ['General year-round demand']
        slugs = []
        for d in ds:
            for k, v in drv2slugs:
                if k in d.lower(): slugs += [x for x in v if x not in slugs]
        ms = [m[0] for m in metros if m[1] == code]
        drv = 'Steady, year-round demand across trades' if gen else '; '.join(lc(d) if i else d for i, d in enumerate(ds))
        if note and note != 'Standard pricing' and 'price' not in str(note).lower(): drv += f'. {note}'
        tr = 'All trades' if gen else ', '.join(link(x) for x in slugs)
        rows_.append([f'<span id="{slugify(s)}">{s}</span>', e(drv), tr, e(', '.join(ms)) or '—'])
    out.append(tbl(['State', 'What drives demand', 'Trades most affected', 'Metro areas we support'], rows_, 'Demand by state'))
    out.append('<h2>Not sure it covers you?</h2><p>If your area is not listed or you work across several states, tell us. We work by text and email, so service area is rarely a limit.</p>{{CTA}}')
    return ''.join(out)
try: TBC['areas'] = areas_page()
except Exception as ex: print('areas page skipped:', ex)

import re as _re
def fix(h): return _re.sub(r'\b([Aa]) (?=(HVAC|inspection|emergency|estimate)\b)', lambda m: m.group(1) + 'n ', h)
TBC = {k: fix(v) for k, v in TBC.items()}
open(R + '/build/src/content.js', 'w').write('window.TBC=' + json.dumps(TBC, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('wrote content for', len(TBC), 'pages:', ', '.join(TBC))
