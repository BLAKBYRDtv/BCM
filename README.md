# Believers Choice Ministries website

Launch site for Believers Choice Ministries, Inc. (Union City, Georgia).
Plain HTML, CSS and JavaScript. No build step.

## Run locally
    python3 -m http.server 8000
then open http://localhost:8000

## Brand identity
`brand/index.html` is the brand presentation (animated logo, colors, fonts, templates) with downloads in `brand/downloads/`. Open it at `/brand/` on the live site.

## Structure
- `index.html`: all pages (hash-routed: #home, #story, #pastor, #first-lady, #ministries, #discipleship, #watch (Watch Live, also #live), #news, #events, #community, #give, #connect). News posts have their own anchors, e.g. #news-new-home
- `broadcast/`: private (noindex) checklist for going live from Zoom to YouTube

## Live services
- Sundays 10:00 AM ET. Zoom: https://zoom.us/j/95136215552. YouTube: @BelieversCM (channel UCF-4Ymmv69XJU2h-Jk0tjYQ)
- Watch Live embeds the channel's live stream; Zoom's "Live on YouTube" sends the service there
- Skipped Sundays: edit `SKIP` at the top of `js/app.js`
- `css/style.css`, `js/app.js`
- `img/`: optimized photos and logo

## Before launch
- Confirm the contact email domain matches the church domain (info@believerschoiceministries.org)
- Confirm ministry descriptions with Pastor Derek
- Set `og:image` in `index.html` to the full URL of `img/og-share.png` once the domain is live (link previews need an absolute address)
- Phone number is intentionally left off until the church confirms it

## Motion & 3D layer
- `src/scene.js` is the Three.js scene (gold cross, rays, motes). Bundle it into `js/scene.js` with esbuild:
  `esbuild src/scene.js --bundle --minify --format=iife --target=es2019 --outfile=js/scene.js` (three installed via npm; alias `three/addons` to `three/examples/jsm`).
- `js/motion.js` drives Lenis smooth scroll, GSAP ScrollTrigger choreography and scene presets. GSAP, ScrollTrigger, SplitText and Lenis are vendored in `js/vendor/`.
- Falls back to the plain site for reduced-motion and no-WebGL visitors.

## Launch message (Dec 31, 2026)
- Home section `#launch` (burgundy on cream). `data-until` / `data-from` attributes swap the Grand Opening copy for the "Come grow with us" copy by themselves on Jan 23, 2027 at 3 PM ET (`dated()` in `js/app.js`)
- `#pray-with-bcm` and `#ask-membership` forms open the visitor's email app with the message written (`data-mailform`)
- When `css/style.css` or `js/app.js` changes, raise the `?v=` number in `index.html` so returning visitors get the new files
