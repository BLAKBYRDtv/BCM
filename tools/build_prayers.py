"""Builds the Daily Prayer page, the catalog and one shareable page per prayer.
Data: tools/daily-prayers-draft.json. Switches: tools/prayers-status.json
  live       false = hidden: nothing on the site links to it, pages are noindex and marked as a preview
             true  = home page spot, menu and footer links appear; catalog fills in day by day (Eastern time)
  approved   dates Pastor Derek approved, e.g. ["2027-01-04"]; "all" for every one. Only approved days are listed when live
  count_code GoatCounter site code; blank = no counting
Run: python3 tools/build_prayers.py
"""
import json, os, re
from datetime import date
from html import escape as e
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
rows = json.load(open('tools/daily-prayers-draft.json')); S = json.load(open('tools/prayers-status.json'))
LIVE, OK, CODE = S['live'], S['approved'], S['count_code']
assert re.fullmatch(r'[a-z0-9-]*', CODE)
ok = lambda d: OK == 'all' or d in OK
SITE = 'https://believerscm.org/'
def long(d): x = date.fromisoformat(d); return x.strftime('%A, %B ') + f'{x.day}, {x.year}'
def dl(d): return long(d).rsplit(',',1)[0]
def short(d): x = date.fromisoformat(d); return x.strftime('%a, %b ') + str(x.day)

def page(path, up, title, desc, img, body, live, wh=(1080, 1350), alt=''):
    os.makedirs(path, exist_ok=True)
    url = SITE + path + '/'
    robots = '' if live else '<meta name="robots" content="noindex">\n'
    draft = '' if live else '<p class="draft">Preview. Waiting for Pastor Derek&rsquo;s approval, so please don&rsquo;t share this yet.</p>\n'
    open(path + '/index.html', 'w').write(f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | Believers Choice Ministries</title>
<meta name="description" content="{e(desc)}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Believers Choice Ministries">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{img}?v=3">
<meta property="og:image:width" content="{wh[0]}">
<meta property="og:image:height" content="{wh[1]}">
<meta property="og:image:alt" content="{e(alt or title)}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{up}img/favicon-64.png">
<link rel="apple-touch-icon" href="{up}img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,500;1,6..96,500&family=Hanken+Grotesk:wght@400;600;700&display=swap">
<link rel="stylesheet" href="{up}news/post.css">
<link rel="stylesheet" href="{up}daily-prayer/prayer.css?v=1">
</head>
<body data-live="{int(live)}" data-count="{CODE if live else ''}">
<a class="skip" href="#main">Skip to main content</a>
<header class="top"><a href="{up}" class="brand"><img src="{up}img/logo-light.png" alt="Believers Choice Ministries home" width="190" height="95"></a><nav aria-label="Site"><a href="{up}daily-prayer/">Daily prayer</a><a href="{up}#watch">Watch live</a><a href="{up}#give">Give</a></nav></header>
<main id="main" class="wide">
{draft}{body}
<section class="home-call" aria-labelledby="hc"><h2 id="hc">Worship with us</h2><p>Sundays at 10:00 AM ET, <span data-until="2027-01-23T20:00:00Z">live on Zoom and YouTube</span><span data-from="2027-01-23T20:00:00Z" hidden>in Union City and live on our website</span>. All are welcome.</p><div class="row" style="margin-top:14px"><a class="btn gold" href="{up}#watch">Worship live</a><a class="btn" href="{up}#connect">Send a prayer request</a><a class="btn" href="{up}">Visit our website</a></div></section>
</main>
<footer><p>Believers Choice Ministries &middot; People | Purpose | Kingdom Impact &middot; Union City, Georgia</p><p><a href="mailto:info@believerschoiceministries.org">info@believerschoiceministries.org</a></p><p><a href="{up}privacy/">Privacy &amp; text terms</a> &middot; <a href="{up}accessibility/">Accessibility</a></p></footer>
<script src="{up}daily-prayer/prayer.js?v=4"></script>
</body>
</html>
''')

def acts(d, t, href):
    return f'''<div class="acts" data-actions data-day="{d}" data-title="{e(t)}"><button type="button" class="btn" data-share>Share this prayer</button><a class="btn" data-text href="sms:?&amp;body=">Text it</a><button type="button" class="btn" data-copylink>Copy link</button><a class="btn" data-dl href="{href}" download>Save the picture</a></div>'''
STATUS = '<p class="status small" role="status" aria-live="polite"></p>'

os.makedirs('img/prayers/small', exist_ok=True)
for r in rows:
    s, o = f"img/prayers/BCM-Daily-Prayer-{r['date']}.jpg", f"img/prayers/small/{r['date']}.jpg"
    if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(s):
        Image.open(s).resize((400, 500), Image.LANCZOS).save(o, quality=80, optimize=True, progressive=True)

listed = [r for r in rows if not LIVE or ok(r['date'])]
for r in rows:
    d, t = r['date'], r['title']; live = LIVE and ok(d); card = f'img/prayers/BCM-Daily-Prayer-{d}.jpg'
    i = listed.index(r) if r in listed else -1
    pn = ''
    if i > 0: x = listed[i-1]; pn += f'<a data-goto="{x["date"]}" href="../{x["date"]}/">&larr; {short(x["date"])}: {e(x["title"])}</a>'
    pn += '<a href="../">All daily prayers</a>'
    if 0 <= i < len(listed)-1: x = listed[i+1]; pn += f'<a data-goto="{x["date"]}" href="../{x["date"]}/">{short(x["date"])}: {e(x["title"])} &rarr;</a>'
    occ = f'<p class="occ">{e(r["occasion"])}</p>' if r.get('occasion') else ''
    alt = f"Daily prayer card for {long(d)}: {t}. {r['verse']} {r['ref']}, KJV."
    page(f'daily-prayer/{d}', '../../', f'Daily Prayer: {t}', f"{long(d)}. {r['verse']} {r['ref']} (KJV)", card, f'''<article class="one" data-one="{d}" aria-labelledby="t">
<img src="../../{card}?v=3" alt="{e(alt)}" width="1080" height="1350">
<div><p class="meta">Daily prayer &middot; <time datetime="{d}">{long(d)}</time></p>{occ}
<h1 id="t">{e(t)}</h1>
<blockquote><p>&ldquo;{e(r['verse'])}&rdquo;</p><cite>{r['ref']} (KJV)</cite></blockquote>
<p class="prayer">{e(r['prayer'])}</p>
{acts(d, t, '../../' + card)}{STATUS}</div>
</article>
<nav class="pn" aria-label="More daily prayers">{pn}</nav>''', live, alt=alt)

months = {}
for r in reversed(listed): months.setdefault(date.fromisoformat(r['date']).strftime('%B %Y'), []).append(r)
cat = ''
for m, rs in months.items():
    cat += f'<section class="month"><h3>{m}</h3><ul class="grid">\n' + ''.join(f'''<li data-d="{r['date']}" data-find="{e(' '.join([r['title'], r['ref'], r['verse'], r['prayer'], r.get('occasion') or '', long(r['date'])]).lower())}"><a href="{r['date']}/"><img src="../img/prayers/small/{r['date']}.jpg?v=3" alt="" width="400" height="500" loading="lazy"><span>{short(r['date'])}</span><b>{e(r['title'])}</b></a></li>\n''' for r in rs) + '</ul></section>\n'
data = json.dumps([dict(d=r['date'], l=long(r['date']), t=r['title'], r=r['ref'], v=r['verse'], p=r['prayer']) for r in listed], ensure_ascii=False).replace('<', '\\u003c')
f = listed[0] if listed else rows[0]
page('daily-prayer', '../', 'Daily Prayer', 'A short prayer and a Bible verse for every day, from Believers Choice Ministries.', 'img/prayers/BCM-Daily-Prayer-%s.jpg' % f['date'], f'''<h1>Daily <em>Prayer</em></h1>
<p class="lead">A short prayer and a verse for every day. Read it, pray it, and send it to someone who needs it.</p>
<p id="soon" class="lead" hidden>Our first daily prayer goes up {dl(f["date"])}. Come back then, and every morning after.</p>
<section class="one" id="today" aria-labelledby="t" hidden>
<img src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==" alt="" width="1080" height="1350">
<div><p class="meta"><span data-label>Today&rsquo;s prayer</span> &middot; <time></time></p>
<h2 id="t">Daily prayer</h2>
<blockquote><p></p><cite></cite></blockquote>
<p class="prayer"></p>
{acts('', '', '#main')}{STATUS}</div>
</section>
<section id="catalog" aria-labelledby="c"><div class="cat-top"><h2 id="c">All prayers</h2><div class="find"><label for="find">Find a prayer (try peace, family, Psalm)</label><input id="find" type="search" autocomplete="off"></div></div>
<p class="small" id="found" role="status" aria-live="polite"></p>
<p id="none" hidden>No prayers match that word. Try another one.</p>
{cat}</section>
<script type="application/json" id="prayers">{data}</script>''', LIVE)
json.dump(dict(live=LIVE, days=[dict(d=r['date'], l=long(r['date']), t=r['title'], v=r['verse'], r=r['ref']) for r in listed] if LIVE else []), open('daily-prayer/today.json', 'w'), ensure_ascii=False)
print('live' if LIVE else 'hidden', len(rows), 'prayer pages,', len(listed), 'in catalog')
