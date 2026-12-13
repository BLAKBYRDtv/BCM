/**
 * BCM email signups -> "BCM Email List" Google Sheet.
 * Deploy: Deploy > New deployment > Web app, Execute as: Me, Who has access: Anyone.
 * The website posts {email, interests, phone, sms_ok, page, website(honeypot)} here.
 * Sheet columns: Signed up | Email | Interests | Source page | Phone | Text OK
 */
const SHEET_ID = '1PeteFJi-rVQy2wMgTnAemonrIAziZm4OyxyrC2pbINU';
const ALLOWED = ['Daily prayer', 'Church news & events', 'Sunday service reminders', 'Grand opening updates', 'Volunteering & serving', 'Prayer ministry'];

function doPost(e) {
  const p = (e && e.parameter) || {};
  if (p.website) return json_({ ok: true });                       // bot trap
  const email = String(p.email || '').trim().toLowerCase().slice(0, 254);
  if (!/^[^\s@=+\-][^\s@]*@[^\s@]+\.[^\s@]{2,}$/.test(email)) return json_({ ok: false, error: 'invalid_email' });
  const picked = String(p.interests || '').split('|').filter(function (i) { return ALLOWED.indexOf(i) > -1; });
  const page = String(p.page || '').replace(/^[=+\-@]/, '').slice(0, 200);
  const phone = String(p.phone || '').replace(/[^0-9+]/g, '').slice(0, 16);
  const smsOk = (p.sms_ok === 'yes' && phone) ? 'yes' : 'no';
  const lock = LockService.getScriptLock();
  lock.waitLock(15000);
  try {
    const sh = SpreadsheetApp.openById(SHEET_ID).getSheets()[0];
    const last = sh.getLastRow();
    const emails = last > 1 ? sh.getRange(2, 2, last - 1, 1).getValues().map(function (r) { return String(r[0]).toLowerCase(); }) : [];
    const row = [new Date(), email, picked.join(', '), page, phone ? "'" + phone : '', smsOk];
    const i = emails.indexOf(email);
    if (i > -1) sh.getRange(i + 2, 1, 1, 6).setValues([row]); else sh.appendRow(row);
  } finally { lock.releaseLock(); }
  return json_({ ok: true });
}
function doGet() { return json_({ ok: true, service: 'BCM email signup' }); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
