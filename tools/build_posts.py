import os, html
import pathlib; ROOT=str(pathlib.Path(__file__).resolve().parents[1]); BASE='https://blakbyrdtv.github.io/BCM'
NT='<span class="sr-only"> (opens in a new tab)</span>'
MAP='https://www.google.com/maps/search/?api=1&amp;query=5069%20Highpoint%20Rd%2C%20Union%20City%2C%20GA%2030291'
CAL='https://calendar.google.com/calendar/render?action=TEMPLATE&amp;text=BCM%20Grand%20Opening%20%26%20Church%20Fellowship&amp;dates=20270123T170000Z/20270123T200000Z&amp;location=5069%20Highpoint%20Rd%2C%20Union%20City%2C%20GA%2030291&amp;details=Food%2C%20fun%2C%20fellowship%20and%20a%20few%20surprises.%20Questions%3A%20First%20Lady%20Lisa%2C%20404-710-4484.'
YT='https://www.youtube.com/@BelieversCM'
def btn(href,label,gold=False,ext=True):
    return f'<a class="btn{" gold" if gold else ""}" href="{href}"'+(' target="_blank" rel="noopener"' if ext else '')+f'>{label}{NT if ext else ""}</a>'
FLY_GO='Grand Opening and Church Fellowship flyer. Celebrating the official launch of Believers Choice Ministries. Saturday, January 23, 2027, 12 PM to 3 PM, 5069 High Point Rd., Union City, GA. Food, fun, fellowship and a few surprises. Senior Pastor Derek Griffin and the BCM family invite you to join us as we begin this new journey in Christ Jesus. For more information, contact First Lady Lisa at 404-710-4484.'
FLY_XM="Christmas Holiday Fellowship flyer. BCM Leadership Team, you're invited. Saturday, December 19, 2026, 5:00 PM, at Pasta Bella Italian-American Family Grill. Hosted by the BCM Executive Board Team. December birthdays and anniversaries: join us as we celebrate our December honorees. See you there, and Merry Christmas to you all."
HOME_ALT='The new Believers Choice Ministries church building in Union City: a red brick chapel with a white gable entrance, a white cross on the roof, and a wide lawn framed by tall trees'
POSTS=[
 dict(slug='grand-opening',kind='Event',date='December 12, 2026',iso='2026-12-12',
  title='Grand Opening & Church Fellowship',h='Grand Opening &amp; <em>Church Fellowship</em>',
  desc='Saturday, January 23, 2027, 12 to 3 PM at our new home, 5069 Highpoint Rd, Union City, GA. Food, fun, fellowship and a few surprises!',
  img='img/flyer-grand-opening.jpg',imgw=1024,imgh=1536,alt=FLY_GO,flyer=True,
  body=f'''<p class="lead">BCM family, we finally have our new church home in Union City, and we are celebrating the official launch of Believers Choice Ministries.</p>
<address class="facts"><b>Saturday, January 23, 2027</b><br>12:00 to 3:00 PM<br>5069 Highpoint Rd, Union City, GA 30291</address>
<p>Senior Pastor Derek Griffin and the BCM family invite you to celebrate with us as we begin this new journey in Christ Jesus. Expect food, fun, fellowship, and a few surprises. Bring your friends and family, and help us spread the word so everyone can share this special day.</p>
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
  img='img/new-home.jpg',imgw=810,imgh=256,alt=HOME_ALT,flyer=False,
  body=f'''<p class="lead">God has opened a door. Believers Choice Ministries now has its first physical home, in Union City, Georgia.</p>
<address class="facts"><b>5069 Highpoint Rd</b><br>Union City, GA 30291</address>
<p>This is the &ldquo;new thing&rdquo; we have been praying over since our first service. Thank you to everyone who gave, prayed, and worshipped with us online while we waited.</p>
<h2>Grand opening: Saturday, January 23</h2><p>Celebrate with us from 12 to 3 PM. <a href="../grand-opening/">See the grand opening details</a>.</p>
<h2>Until then, worship continues online</h2><p>Join us every Sunday at 10:00 AM ET on Zoom or YouTube. There are no services on December 27 or January 3; worship resumes online on Sunday, January 10.</p>
<div class="row">{btn(MAP,"Get directions",True)}{btn("../../#give","Help lay the cornerstone",ext=False)}</div>'''),
 dict(slug='holiday-schedule',kind='Schedule',date='December 12, 2026',iso='2026-12-12',
  title='Holiday break: no Sunday services December 27 and January 3',h='Holiday break: no Sunday services <em>December 27 and January 3</em>',
  desc='Worship resumes online Sunday, January 10, 2027 at 10:00 AM ET, live on Zoom and YouTube.',
  img='img/og-share.png',imgw=1200,imgh=630,alt='',flyer=False,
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
<link rel="canonical" href="{url}">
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
<header class="top"><a href="../../" class="brand"><img src="../../img/logo-full.png" alt="Believers Choice Ministries home" width="150"></a><nav aria-label="Site"><a href="../../#news">All news</a><a href="../../#watch">Watch live</a><a href="../../#give">Give</a></nav></header>
<main id="main">
<article aria-labelledby="t">
<p class="meta"><time datetime="{iso}">{date}</time> &middot; {kind}</p>
<h1 id="t">{h}</h1>
{figure}
{body}
<div class="share"><button type="button" class="btn" data-share>Share this post</button><button type="button" class="btn ghost" data-copylink>Copy link</button><p class="status" role="status" aria-live="polite"></p></div>
</article>
</main>
<footer><p>Believers Choice Ministries &middot; People | Purpose | Kingdom Impact &middot; Union City, Georgia</p><p><a href="mailto:info@believerschoiceministries.org">info@believerschoiceministries.org</a></p></footer>
<script>
(function(){{var url='{url}',title=document.title,st=document.querySelector('.status');
function say(t){{st.textContent=t;setTimeout(function(){{st.textContent=''}},4000)}}
function copy(){{if(navigator.clipboard)navigator.clipboard.writeText(url).then(function(){{say('Link copied. Paste it in a text, email, or post.')}},function(){{say('Copy failed. The link is '+url)}});else say('The link is '+url)}}
var s=document.querySelector('[data-share]');
if(!navigator.share)s.hidden=true;
s.addEventListener('click',function(){{navigator.share({{title:title,url:url}}).catch(function(){{}})}});
document.querySelector('[data-copylink]').addEventListener('click',copy);}})();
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
    d=os.path.join(ROOT,'news',p['slug']); os.makedirs(d,exist_ok=True)
    out=TPL.format(BASE=BASE,url=url,figure=fig,title=html.escape(p['title']),desc=html.escape(p['desc'],quote=True),**{k:v for k,v in p.items() if k not in('title','desc')})
    open(os.path.join(d,'index.html'),'w',encoding='utf-8').write(out)
print('built',len(POSTS))
