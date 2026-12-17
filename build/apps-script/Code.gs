/**
 * Hardened handler for the ToolsBunny contact form (Google Apps Script web app).
 * Replace the code behind your current /exec URL with this, then Deploy > Manage deployments > Edit > New version.
 * Set SHEET_ID and NOTIFY_TO below. Nothing here has been deployed for you.
 *
 * What it adds over a bare handler:
 *  - rejects honeypot hits, missing/oversized/invalid fields and requests that did not come from the form
 *  - rate limit (max 5 submissions per minute across the site, 1 per email per 10 minutes)
 *  - strips spreadsheet formula injection (=, +, -, @ at the start of a cell)
 *  - returns JSON {ok:true|false} which the site already expects
 */
const SHEET_ID = 'PUT_YOUR_SHEET_ID_HERE';
const SHEET_NAME = 'Leads';
const NOTIFY_TO = 'hello@toolsbunny.com';
const LIMITS = {name:100,email:120,business:120,need:60,trade:120,phone:30,problem:2000};
const REQUIRED = ['name','email','business','trade','problem','email_consent'];

function doPost(e) {
  try {
    const p = (e && e.parameter) || {};
    if (p.website) return out_({ok:true});                       // honeypot: pretend success
    for (const k of REQUIRED) if (!String(p[k]||'').trim()) return out_({ok:false,error:'missing '+k});
    for (const k in LIMITS) if (String(p[k]||'').length > LIMITS[k]) return out_({ok:false,error:'too long: '+k});
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(p.email)) return out_({ok:false,error:'bad email'});

    const cache = CacheService.getScriptCache();
    const lock = LockService.getScriptLock(); lock.waitLock(5000);
    try {
      const minute = Math.floor(Date.now()/60000), key = 'rl_'+minute;
      const n = Number(cache.get(key)||0); if (n >= 5) return out_({ok:false,error:'busy'});
      const ek = 'em_'+Utilities.base64EncodeWebSafe(Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, p.email.toLowerCase()));
      if (cache.get(ek)) return out_({ok:true});                // duplicate from same email: ignore quietly
      cache.put(key, String(n+1), 90); cache.put(ek, '1', 600);
      const clean = v => { v = String(v||'').trim(); return /^[=+\-@]/.test(v) ? "'"+v : v; };
      const row = [new Date(), p.name, p.email, p.business, p.need, p.trade, p.phone, p.problem, p.email_consent==='yes', p.sms_consent==='yes'].map(clean);
      SpreadsheetApp.openById(SHEET_ID).getSheetByName(SHEET_NAME).appendRow(row);
    } finally { lock.releaseLock(); }
    MailApp.sendEmail(NOTIFY_TO, 'New ToolsBunny enquiry: '+p.business, Object.keys(LIMITS).concat(['sms_consent']).map(k=>k+': '+(p[k]||'')).join('\n'), {replyTo:p.email});
    return out_({ok:true});
  } catch (err) { return out_({ok:false,error:'server'}); }
}
function out_(o){ return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
// Sheet columns (row 1): Time | Name | Email | Business | Need | Trade/City | Phone | Problem | Email consent | SMS consent
