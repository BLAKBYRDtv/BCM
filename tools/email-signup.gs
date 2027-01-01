/**
 * Church Google account (bcmadmin2025@gmail.com), script.google.com project "BCM website".
 * 1. Signups: the website form posts {first, last, email, interests, phone, sms_ok, page, website(honeypot)} to doPost.
 *    Deploy > New deployment > Web app, Execute as: Me, Who has access: Anyone.
 * 2. Nightly prayer email to Pastor Derek, about 6:30 PM Eastern. Run setup() once to make the header row and start it.
 * Sheet columns (found by their titles, so they can be moved but not renamed): Signed up | First name | Last name | Email | Interests | Source page | Phone | Text OK
 */
const ALLOWED = ['Daily prayer', 'Church news & events', 'Sunday service reminders', 'Grand opening updates', 'Volunteering & serving', 'Prayer ministry'];

const SHEET_ID = '1EFdVn6N7I1WHu9c9AeIjvuAYJrd7wu6NCulm2_uaT84';   // the "BCM Email List" Sheet
const HEADERS = ['Signed up', 'First name', 'Last name', 'Email', 'Interests', 'Source page', 'Phone', 'Text OK'];
const PASTOR = 'PASTOR_EMAIL_HERE';
const COPY = 'gbakersays@gmail.com';
// Date of the prayer : its title. The email goes out the evening before. Jan 2 to 4 were sent from Gregory's Gmail.
const PRAYERS = {
  "2027-01-05": "Wings Like Eagles",
  "2027-01-06": "Follow the Light",
  "2027-01-07": "Arise and Shine",
  "2027-01-08": "Peace Beyond Understanding",
  "2027-01-09": "Ready to Gather",
  "2027-01-10": "This Is the Day",
  "2027-01-11": "Not Forsaking the Assembly",
  "2027-01-12": "God Our Refuge",
  "2027-01-13": "Hope That Overflows",
  "2027-01-14": "All Things Working Together",
  "2027-01-15": "Let Justice Roll Down",
  "2027-01-16": "What the Lord Requires",
  "2027-01-17": "Blessed Are the Peacemakers",
  "2027-01-18": "Anointed to Serve",
  "2027-01-19": "Free Indeed",
  "2027-01-20": "My Help Comes from the Lord",
  "2027-01-21": "Unless the Lord Builds",
  "2027-01-22": "The Glory of This House",
  "2027-01-23": "Glad in the House of the Lord",
  "2027-01-24": "Living Stones",
  "2027-01-25": "Every Good Gift",
  "2027-01-26": "Beauty for Ashes",
  "2027-01-27": "Weeping and Joy",
  "2027-01-28": "Light of the World",
  "2027-01-29": "God Our Unchanging",
  "2027-01-30": "The Blessing",
  "2027-01-31": "Fullness of Joy",
  "2027-02-01": "Peace in the Rush",
  "2027-02-02": "Strength for Today",
  "2027-02-03": "New Every Morning",
  "2027-02-04": "Rest for the Weary",
  "2027-02-05": "Trust and Direction",
  "2027-02-06": "For Those Who Serve",
  "2027-02-07": "Worship Where You Are",
  "2027-02-08": "Light in the Long Night",
  "2027-02-09": "Near to the Brokenhearted",
  "2027-02-10": "The Gift of Family",
  "2027-02-11": "God With Us",
  "2027-02-12": "Joy Is Our Strength",
  "2027-02-13": "An Unspeakable Gift",
  "2027-02-14": "Love Came Down",
  "2027-02-15": "He Heals",
  "2027-02-16": "A Grateful Heart",
  "2027-02-17": "Numbering Our Days",
  "2027-02-18": "Watching and Praying",
  "2027-02-19": "A New Thing",
  "2027-02-20": "All Things New",
  "2027-02-21": "Be Strong and Courageous",
  "2027-02-22": "Work With Purpose",
  "2027-02-23": "A Lamp for the Path",
  "2027-02-24": "Beside Still Waters",
  "2027-02-25": "Faith to See It",
  "2027-02-26": "First Things First",
  "2027-02-27": "Run the Race",
  "2027-02-28": "More Than We Can Ask"
};

function setup() {
  const sh = SpreadsheetApp.openById(SHEET_ID).getSheets()[0];
  if (sh.getLastRow() === 0) {
    sh.appendRow(HEADERS);
    sh.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold');
    sh.setFrozenRows(1);
  } else if (sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0].indexOf('First name') < 0) {
    sh.insertColumnsAfter(1, 2);                                   // older list: make room for names after "Signed up"
    sh.getRange(1, 2, 1, 2).setValues([['First name', 'Last name']]).setFontWeight('bold');
  }
  const on = ScriptApp.getProjectTriggers().some(function (t) { return t.getHandlerFunction() === 'sendTomorrowsPrayer'; });
  if (!on) ScriptApp.newTrigger('sendTomorrowsPrayer').timeBased().everyDays(1).atHour(18).nearMinute(30).inTimezone('America/New_York').create();
}

function sendTomorrowsPrayer() {
  const today = Utilities.formatDate(new Date(), 'America/New_York', 'yyyy-MM-dd').split('-').map(Number);
  mailPrayer_(new Date(Date.UTC(today[0], today[1] - 1, today[2] + 1, 12)), PASTOR, COPY, '');
}

// Sends the next prayer on the list to Gregory only, to check the link.
function testPrayer() {
  mailPrayer_(new Date(Object.keys(PRAYERS)[0] + 'T12:00:00Z'), COPY, '', 'TEST. ');
}

function mailPrayer_(day, to, cc, prefix) {
  const key = Utilities.formatDate(day, 'UTC', 'yyyy-MM-dd');
  const title = PRAYERS[key];
  if (!title) return;
  const when = Utilities.formatDate(day, 'UTC', 'EEEE, MMMM d');
  const link = 'https://believerscm.org/daily-prayer/' + key + '/';
  const intro = 'Here is tomorrow\'s prayer, "' + title + '," for ' + when + '. It\'s ready to send in the morning:';
  const how = 'Open it on your phone, tap "Share this prayer" or "Text it," and pick your people.';
  MailApp.sendEmail({
    to: to, cc: cc, name: 'Believers Choice Ministries',
    subject: prefix + 'Tomorrow\'s prayer: ' + title + ' (' + when + ')',
    body: ['Good evening, Pastor.', intro, link, how, 'Gregory'].join('\n\n'),
    htmlBody: '<p>Good evening, Pastor.</p><p>' + intro + '</p><p><a href="' + link + '">' + link + '</a></p><p>' + how + '</p><p>Gregory</p>'
  });
}

function doPost(e) {
  const p = (e && e.parameter) || {};
  if (p.website) return json_({ ok: true });                       // bot trap
  const email = String(p.email || '').trim().toLowerCase().slice(0, 254);
  if (!/^[^\s@=+\-][^\s@]*@[^\s@]+\.[^\s@]{2,}$/.test(email)) return json_({ ok: false, error: 'invalid_email' });
  const first = name_(p.first), lastName = name_(p.last);
  const picked = String(p.interests || '').split('|').filter(function (i) { return ALLOWED.indexOf(i) > -1; });
  const page = String(p.page || '').replace(/^[=+\-@]/, '').slice(0, 200);
  const phone = String(p.phone || '').replace(/[^0-9+]/g, '').slice(0, 16);
  const smsOk = (p.sms_ok === 'yes' && phone) ? 'yes' : 'no';
  const lock = LockService.getScriptLock();
  lock.waitLock(15000);
  try {
    const sh = SpreadsheetApp.openById(SHEET_ID).getSheets()[0];
    const width = sh.getLastColumn(), last = sh.getLastRow();
    const heads = sh.getRange(1, 1, 1, width).getValues()[0];
    const col = function (h) { return heads.indexOf(h); };
    const emails = last > 1 ? sh.getRange(2, col('Email') + 1, last - 1, 1).getValues().map(function (r) { return String(r[0]).toLowerCase(); }) : [];
    const i = emails.indexOf(email);
    const row = i > -1 ? sh.getRange(i + 2, 1, 1, width).getValues()[0] : heads.map(function () { return ''; });
    const put = function (h, v) { if (col(h) > -1) row[col(h)] = v; };
    if (i < 0) put('Signed up', new Date());                       // a repeat signup keeps its first date
    if (first) put('First name', first);                           // and keeps a name or phone already given
    if (lastName) put('Last name', lastName);
    put('Email', email); put('Interests', picked.join(', ')); put('Source page', page);
    if (phone) { put('Phone', "'" + phone); put('Text OK', smsOk); }
    else if (i < 0) put('Text OK', 'no');
    else if (col('Phone') > -1 && row[col('Phone')]) put('Phone', "'" + row[col('Phone')]);
    if (i > -1) sh.getRange(i + 2, 1, 1, width).setValues([row]); else sh.appendRow(row);
  } finally { lock.releaseLock(); }
  return json_({ ok: true });
}
function name_(v) {
  const n = String(v || '').replace(/[<>"{}\[\]\\|]/g, '').replace(/\s+/g, ' ').replace(/^[\s=+\-@']+/, '').trim().slice(0, 60);
  return n === n.toLowerCase() ? n.charAt(0).toUpperCase() + n.slice(1) : n;   // "gregory" becomes "Gregory"
}
function doGet() { return json_({ ok: true, service: 'BCM email signup' }); }
function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
