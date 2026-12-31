import os, html
import pathlib; ROOT=str(pathlib.Path(__file__).resolve().parents[1]); BASE='https://believerscm.org'
NT='<span class="sr-only"> (opens in a new tab)</span>'
MAP='https://www.google.com/maps/search/?api=1&amp;query=5069%20Highpoint%20Rd%2C%20Union%20City%2C%20GA%2030291'
CAL='https://calendar.google.com/calendar/render?action=TEMPLATE&amp;text=BCM%20Grand%20Opening%20%26%20Church%20Fellowship&amp;dates=20270123T170000Z/20270123T200000Z&amp;location=5069%20Highpoint%20Rd%2C%20Union%20City%2C%20GA%2030291&amp;details=Food%2C%20fun%2C%20fellowship%20and%20a%20few%20surprises.%20Questions%3A%20First%20Lady%20Lisa%2C%20404-710-4484.'
YT='https://www.youtube.com/@BelieversCM'
def btn(href,label,gold=False,ext=True):
    return f'<a class="btn{" gold" if gold else ""}" href="{href}"'+(' target="_blank" rel="noopener"' if ext else '')+f'>{label}{NT if ext else ""}</a>'
FLY_HB='No Sunday Services flyer from Believers Choice Ministries, with Founder and Senior Pastor Derek Griffin and First Lady Lisa Griffin. No Sunday services December 27, 2026 and January 3, 2027. Worship resumes online Sunday, January 10, 10:00 AM ET, live via Zoom; QR code to join on Zoom. Connect with BCM today: sign in and subscribe on YouTube at @BelieversCM, and follow Believers Choice Ministries on Facebook.'
FLY_GO='Grand Opening and Church Fellowship flyer. Celebrating the official launch of Believers Choice Ministries. Saturday, January 23, 2027, 12 PM to 3 PM, 5069 High Point Rd., Union City, GA. Food, fun, fellowship and a few surprises. Senior Pastor Derek Griffin and the BCM family invite you to join us as we begin this new journey in Christ Jesus. For more information, contact First Lady Lisa at 404-710-4484.'
FLY_XM="Christmas Holiday Fellowship flyer. BCM Leadership Team, you're invited. Saturday, December 19, 2026, 5:00 PM, at Pasta Bella Italian-American Family Grill. Hosted by the BCM Executive Board Team. December birthdays and anniversaries: join us as we celebrate our December honorees. See you there, and Merry Christmas to you all."
HOME_ALT='The new Believers Choice Ministries church building in Union City: a red brick chapel with a white gable entrance, a white cross on the roof, and a wide lawn framed by tall trees'
POSTS=[
 dict(slug='happy-new-year',kind='New Year Greeting',date='December 31, 2026',iso='2026-12-31',
  title='Happy New Year from Believers Choice Ministries!',h='Happy New Year from <em>Believers Choice Ministries!</em>',
  desc='May Christ fill your home with peace in 2027. Join us for our Grand Opening: Saturday, January 23, noon to 3 PM, Union City, GA.',
  img='img/couple.jpg',imgw=1145,imgh=1374,alt='First Lady Lisa Griffin and Pastor Derek Griffin of Believers Choice Ministries.',flyer=True,
  body=f'''<p class="lead">May Christ fill your home with peace in 2027. As we officially launch the first week of January, we welcome your prayers and support.</p>
<address class="facts"><b>Saturday, January 23, 2027</b><br>Noon to 3 PM<br>5069 High Point Road, Union City, GA</address>
<p>We&rsquo;d love for you to join us! If you&rsquo;d like to give, you&rsquo;re welcome to make a donation in person at our Grand Opening. Your presence is a gift in itself.</p>
<div class="row">{btn(MAP,"Get directions",True)}{btn("../../#pray-with-bcm","I&rsquo;ll pray with BCM",ext=False)}</div>
<h2>Ways to give</h2>
<div class="ways">
<div class="way"><h3>Givelify</h3><p>Give on our verified Believers Choice Ministries page.</p>{btn("https://www.givelify.com/donate/MTk0OTMxOQ==/selection","Give on Givelify",True)}</div>
<div class="way"><h3>Cash App</h3><p>Send to <b>$BCMoffering</b>.</p>{btn("https://cash.app/$BCMoffering","Open Cash App")}</div>
<div class="way"><h3>Zelle</h3><p>In your banking app, send to <b>info@<wbr>believerschoiceministries.org</b></p><button type="button" class="btn" data-copy="info@believerschoiceministries.org">Copy Zelle email</button><p style="margin:12px 0 0"><a href="https://www.zelle.com/get-started" target="_blank" rel="noopener">Find your bank on Zelle{NT}</a></p></div>
<div class="way"><h3>Mail a check</h3><p><b>75 Washington St., Unit 1004<br>Fairburn, GA 30213</b></p></div>
</div>
<p class="memo">Please confirm the recipient before sending your gift. Thank you for supporting our ministry!</p>
<p>Learn more about our ministry at <a href="../../">believerscm.org</a>.</p>'''),

 dict(slug='merry-christmas',kind='Christmas Greeting',date='December 25, 2026',iso='2026-12-25',
  title='Merry Christmas & Happy Holidays!',h='Merry Christmas &amp; <em>Happy Holidays!</em>',
  desc='A Christmas greeting from Pastor Derek and First Lady Lisa. Remember, Jesus is the greatest gift of all!',
  img='img/christmas-greeting-2026.jpg',imgw=640,imgh=960,alt='Pastor Derek and First Lady Lisa Griffin seated together by a fireplace and a Christmas tree. Merry Christmas and Happy Holidays from Pastor Derek and First Lady Lisa, Believers Choice Ministries.',flyer=True,video='video/christmas-greeting-2026.mp4',
  body='''<p class="lead">May the love, joy and peace of Jesus Christ fill your hearts and homes this Christmas season. Wishing you and your family a blessed, healthy and prosperous New Year!</p>
<p class="lead">Remember, Jesus is the greatest gift of all!</p>
<p>With Love &amp; Blessings,<br><b>Pastor Derek &amp; First Lady Lisa</b><br>Believers Choice Ministries (BCM)</p>'''),

 dict(slug='building-fund',kind='Building Fund',date='December 12, 2026',iso='2026-12-12',noindex=True,
  title='Help us build our new church home',h='Help us build our <em>new church home</em>',
  desc='Believers Choice Ministries has a new home in Union City, GA. A gift of $5, $10, or whatever you can give helps us open the doors on January 23.',
  img='img/new-home.jpg',imgw=1800,imgh=1200,alt=HOME_ALT,flyer=False,
  body=f'''<p class="lead">God has given Believers Choice Ministries its first church home, at 5069 Highpoint Rd in Union City, Georgia. Now we are asking our friends and family to help us finish the work and open the doors.</p>
<p>We know this is a hard season for many families. That is why no gift is too small. <b>$5, $10, $25, or whatever you can give</b> helps with the building, the grand opening on Saturday, January 23, and the ministry that will grow from this place.</p>
<ul class="amounts" aria-label="Suggested gifts"><li>$5</li><li>$10</li><li>$25</li><li>$50</li><li>Whatever you can</li></ul>
<h2>Ways to give</h2>
<div class="ways">
<div class="way"><h3>Givelify</h3><p>Give securely on our verified Givelify page.</p>{btn("https://www.givelify.com/donate/MTk0OTMxOQ==/selection","Give on Givelify",True)}</div>
<div class="way"><h3>Cash App</h3><p>Send to <b>$BCMoffering</b>.</p>{btn("https://cash.app/$BCMoffering","Open Cash App")}</div>
<div class="way"><h3>Zelle</h3><p>Send to <b>info@believerschoiceministries.org</b> from your bank&rsquo;s app.</p><button type="button" class="btn" data-copy="info@believerschoiceministries.org">Copy Zelle email</button></div>
<div class="way"><h3>Mail a check</h3><p>Payable to Believers Choice Ministries<br><b>75 Washington St., Unit 1004<br>Fairburn, GA 30213-3609</b></p></div>
</div>
<p class="memo">Please add <b>&ldquo;Building Fund&rdquo;</b> in the note or memo line so your gift goes to the new home.</p>
<p class="small">Believers Choice Ministries, Inc. is a church and tax-exempt nonprofit organization. Gifts are tax-deductible to the extent allowed by law. Gifts made by December 31 count toward 2026. Questions? Email <a href="mailto:info@believerschoiceministries.org">info@believerschoiceministries.org</a>.</p>
<p>&ldquo;Every man according as he purposeth in his heart, so let him give; not grudgingly, or of necessity: for God loveth a cheerful giver.&rdquo; <span class="ref">2 Corinthians 9:7 (KJV)</span></p>'''),
 dict(slug='grand-opening',kind='Event',date='December 12, 2026',iso='2026-12-12',
  title='Grand Opening & Church Fellowship',h='Grand Opening &amp; <em>Church Fellowship</em>',
  desc='Saturday, January 23, 2027, 12 to 3 PM at our new home, 5069 Highpoint Rd, Union City, GA. Food, fun, fellowship and a few surprises!',
  img='img/flyer-grand-opening.jpg',imgw=1024,imgh=1536,alt=FLY_GO,flyer=True,
  body=f'''<p class="lead">BCM family, we finally have our new church home in Union City, and we are celebrating the official launch of Believers Choice Ministries.</p>
<address class="facts"><b>Saturday, January 23, 2027</b><br>12:00 to 3:00 PM<br>5069 Highpoint Rd, Union City, GA 30291</address>
<p>Senior Pastor Derek Griffin and the BCM family invite you to celebrate with us as we begin this new journey in Christ Jesus. Expect food, fun, fellowship, and a few surprises. Bring your friends and family, and help us spread the word so everyone can share this special day.</p>
<p>Then come back the next morning. Our first worship service in the new church is <b>Sunday, January 24, at 10:00 AM</b>.</p>
<h2>Questions?</h2><p>Contact First Lady Lisa Griffin at <a href="tel:+14047104484">404-710-4484</a>.</p>
<div class="row">{btn(CAL,"Add to Google Calendar",True)}{btn(MAP,"Get directions")}</div>'''),
 dict(slug='christmas-fellowship',kind='Leadership Team',date='December 12, 2026',iso='2026-12-12',
  title='Christmas Holiday Fellowship',h='Christmas <em>Holiday Fellowship</em>',
  desc='BCM Leadership Team, you\'re invited! Saturday, December 19, 2026 at 5:00 PM at Pasta Bella. Hosted by the BCM Executive Board Team.',
  img='img/flyer-christmas-fellowship.jpg',imgw=1200,imgh=1500,alt=FLY_XM,flyer=True,
  body='''<p class="lead">BCM Leadership Team, you&rsquo;re invited! The BCM Executive Board Team is hosting our Christmas Holiday Fellowship.</p>
<address class="facts"><b>Saturday, December 19, 2026</b><br>5:00 PM<br>Pasta Bella Italian-American Family Grill</address>
<p>We will also celebrate our December birthdays and anniversaries together, so come ready to honor this month&rsquo;s honorees.</p>
<p>See you there, and Merry Christmas to you all!</p>'''),
 dict(slug='december-celebrations',kind='Celebrations',date='December 12, 2026',iso='2026-12-12',
  title='Celebrating our BCM family this December',h='Celebrating our BCM family <em>this December</em>',
  desc='Happy birthday to First Lady Lisa Griffin and Deacon Tony Roberts, and happy anniversary to Adrain and Sharele!',
  img='img/og-share.png',imgw=1200,imgh=630,alt='',flyer=False,
  body='''<p class="lead">This month we give thanks for the people who make this ministry a family.</p>
<ul class="honor"><li><span>Happy birthday</span><b>First Lady Lisa Griffin</b></li><li><span>Happy birthday</span><b>Deacon Tony Roberts</b></li><li><span>Happy anniversary</span><b>Adrain &amp; Sharele</b></li></ul>
<p>Please join us in celebrating them and lifting them up in prayer. Merry Christmas from Pastor Derek, First Lady Lisa, and the whole Believers Choice Ministries family.</p>'''),
 dict(slug='new-church-home',kind='Announcement',date='December 12, 2026',iso='2026-12-12',
  title='BCM has a new church home!',h='BCM has a new <em>church home!</em>',
  desc='God has opened a door. Believers Choice Ministries now has its first physical home at 5069 Highpoint Rd, Union City, GA.',
  img='img/new-home.jpg',imgw=1800,imgh=1200,alt=HOME_ALT,flyer=False,
  body=f'''<p class="lead">God has opened a door. Believers Choice Ministries now has its first physical home, in Union City, Georgia.</p>
<address class="facts"><b>5069 Highpoint Rd</b><br>Union City, GA 30291</address>
<p>This is the &ldquo;new thing&rdquo; we have been praying over since our first service. Thank you to everyone who gave, prayed, and worshipped with us online while we waited.</p>
<h2>Grand opening: Saturday, January 23</h2><p>Celebrate with us from 12 to 3 PM. <a href="../grand-opening/">See the grand opening details</a>.</p>
<h2>Until then, worship continues online</h2><p>Join us every Sunday at 10:00 AM ET on Zoom or YouTube. There are no services on December 27 or January 3; worship resumes online on Sunday, January 10. In-person worship begins Sunday, January 24, at 10:00 AM.</p>
<div class="row">{btn(MAP,"Get directions",True)}{btn("../../#give","Help lay the cornerstone",ext=False)}</div>'''),
 dict(slug='holiday-schedule',kind='Schedule',date='December 12, 2026',iso='2026-12-12',
  title='Holiday break: no Sunday services December 27 and January 3',h='Holiday break: no Sunday services <em>December 27 and January 3</em>',
  desc='Worship resumes online Sunday, January 10, 2027 at 10:00 AM ET, live on Zoom and YouTube.',
  img='img/flyer-holiday-break.jpg',imgw=1200,imgh=1500,alt=FLY_HB,flyer=True,
  body=f'''<p class="lead">Worship resumes online <b>Sunday, January 10, 2027 at 10:00 AM ET</b>, live on Zoom and YouTube.</p>
<p>Use the break to subscribe to our YouTube channel, <a href="{YT}" target="_blank" rel="noopener">@BelieversCM{NT}</a>, and follow Believers Choice Ministries on Facebook.</p>
<div class="row">{btn("../../#watch","How to watch",True,ext=False)}</div>'''),
]
TPL='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | Believers Choice Ministries</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Believers Choice Ministries">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/{img}">
<meta property="og:image:width" content="{imgw}">
<meta property="og:image:height" content="{imgh}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="../../img/favicon-64.png">
<link rel="apple-touch-icon" href="../../img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,500;1,6..96,500&family=Hanken+Grotesk:wght@400;600;700&display=swap">
<link rel="stylesheet" href="../post.css">
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="top"><a href="../../" class="brand"><img src="../../img/logo-light.png" alt="Believers Choice Ministries home" width="190" height="95"></a><nav aria-label="Site"><a href="../../#news">All news</a><a href="../../#watch">Watch live</a><a href="../../#give">Give</a></nav></header>
<main id="main">
<article aria-labelledby="t">
<p class="meta"><time datetime="{iso}">{date}</time> &middot; {kind}</p>
<h1 id="t">{h}</h1>
{figure}
{body}
<div class="share"><button type="button" class="btn" data-share>Share this post</button><button type="button" class="btn ghost" data-copylink>Copy link</button><p class="status" role="status" aria-live="polite"></p></div>
</article>
</main>
<footer><p>Believers Choice Ministries &middot; People | Purpose | Kingdom Impact &middot; Union City, Georgia</p><p><a href="mailto:info@believerschoiceministries.org">info@believerschoiceministries.org</a></p><p><a href="../../privacy/">Privacy &amp; text terms</a> &middot; <a href="../../accessibility/">Accessibility</a></p></footer>
<script>
(function(){{var url='{url}',title=document.title,st=document.querySelector('.status');
function say(t){{st.textContent=t;setTimeout(function(){{st.textContent=''}},4000)}}
function copy(){{if(navigator.clipboard)navigator.clipboard.writeText(url).then(function(){{say('Link copied. Paste it in a text, email, or post.')}},function(){{say('Copy failed. The link is '+url)}});else say('The link is '+url)}}
var s=document.querySelector('[data-share]');
if(!navigator.share)s.hidden=true;
s.addEventListener('click',function(){{navigator.share({{title:title,url:url}}).catch(function(){{}})}});
document.querySelector('[data-copylink]').addEventListener('click',copy);
document.querySelectorAll('[data-copy]').forEach(function(b){{b.addEventListener('click',function(){{var v=b.getAttribute('data-copy');if(navigator.clipboard)navigator.clipboard.writeText(v).then(function(){{say('Copied: '+v)}},function(){{say(v)}});else say(v)}})}});}})();
</script>
</body>
</html>
'''
for p in POSTS:
    url=f'{BASE}/news/{p["slug"]}/'
    if p['img']=='img/og-share.png': fig=''
    else:
        cls='flyer' if p['flyer'] else 'photo'
        fig=f'<figure class="{cls}"><img src="../../{p["img"]}" alt="{html.escape(p["alt"],quote=True)}" width="{p["imgw"]}" height="{p["imgh"]}"></figure>'
    if p.get('video'): fig=f'<figure class="flyer"><video controls playsinline preload="metadata" poster="../../{p["img"]}" width="{p["imgw"]}" height="{p["imgh"]}" aria-label="Video with music, 20 seconds. {html.escape(p["alt"],quote=True)}"><source src="../../{p["video"]}" type="video/mp4"><track kind="captions" srclang="en" label="English" src="../../{p["video"][:-4]}.vtt"></video></figure>'
    d=os.path.join(ROOT,'news',p['slug']); os.makedirs(d,exist_ok=True)
    out=TPL.format(BASE=BASE,url=url,figure=fig,robots=('<meta name="robots" content="noindex">\n' if p.get('noindex') else ''),title=html.escape(p['title']),desc=html.escape(p['desc'],quote=True),**{k:v for k,v in p.items() if k not in('title','desc','noindex','video')})
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(out)
print('built',len(POSTS))
