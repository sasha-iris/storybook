# mammoet.com: site structure fact check

Checked 9 October 2026 against the live site (curl with a desktop Chrome user agent, plus a rendered browser tab for the JavaScript parts) and the Wayback Machine. Every claim below was re-checked from source; nothing was carried over from earlier research.

## Summary

| # | Statement | Verdict | Evidence |
|---|---|---|---|
| 1 | Main menu: "How we help" with 9 sectors x 3 sub-services; Case studies, Equipment, Resources, About us, Get in touch, English/Deutsch | CONFIRMED (with detail) | https://www.mammoet.com/ (server HTML) |
| 2 | Four core services reachable in the menu only under "About us" | CONFIRMED (with detail) | https://www.mammoet.com/ |
| 3 | Data centers offer exists but is missing from the sector menu | CONFIRMED | https://www.mammoet.com/industrial-solutions/data-centers/ |
| 4 | Homepage text and hero unchanged since at least January 2024 | CONFIRMED for hero and body copy; CORRECTED on "nothing changed" | Wayback snapshots 2024-01-04 to 2026-09-11 |
| 5 | No news feed, no social feed, video opens on Vimeo | PARTLY CORRECTED | https://www.mammoet.com/ |
| 6 | No publication date on news pages; about 1.7 items per month | CONFIRMED (no date); CORRECTED (about 1.6 per month) | https://www.mammoet.com/news/ |
| 7 | Kiruna page about 470 words, 5 photos, no video; YouTube film about 434,000 views | CORRECTED | see section 7 |
| 8 | No country or region selector, no French version, contact lists offices by country without a country URL | CONFIRMED, with one exception (/chile/) | https://www.mammoet.com/contact/ |
| 9 | Careers link goes to jobs.mammoet.com | CONFIRMED: Jibe (iCIMS) | https://jobs.mammoet.com/careers-home |

## 1. Main menu

The menu is in the server-rendered HTML of https://www.mammoet.com/.

- **How we help**, under the heading "Choose your sector", is grouped into four labels: Energy, Renewables, Infrastructure, Electricity.
  - Energy
    - Oil and gas: LNG plant construction, Refinery turnarounds, Refinery construction
    - Offshore: Riser pulling, Topside integration, Topside load-out
  - Renewables
    - Onshore wind: Wind turbine transport, Wind turbine installation, Wind turbine maintenance
    - Offshore wind: Jacket handling, Monopile marshaling, Turbine pre-assembly
  - Infrastructure
    - Civil engineering: Bridge installation, Prefabricated construction, Tunnel boring machine transport
    - Ports and shipyards: Container crane relocation, Ship engine replacement, Vessel launching
    - Mining and metals: Mine maintenance, Mine shutdowns, Mine transport
  - Electricity
    - Power grid: Generator transport, HRSG transport, Transformer transport
    - Nuclear power: Pressure vessel replacement, Nuclear decommissioning, Steam generator replacement
- That makes 9 sectors with exactly 3 sub-services each. Each sector also has its own overview link.
- The other top-level items are Case studies (/cases/), Equipment (/equipment/), Resources (/resources/), About us, Get In Touch (/contact/), a language switch (English / Deutsch, where Deutsch links to /de/) and a search button.
- Detail for the wording: the sectors sit under four group labels. The site writes "Get In Touch" with a capital I.

## 2. Core services in the menu

The menu's "About us" contains, in this order:

- About Mammoet
- Insights and news
- Careers
- **Core services** (a sub-group, with an overview link at /core-services/): Heavy Lifting, Heavy Transport, Crane rental services, Industrial Solutions
- Safety first
- Environment
- Ethics and compliance (Code of conduct, Privacy statement)
- "More from Mammoet": Mammoet Academy, Used Equipment for sale, Mammoet Store

No other menu branch links to the four services. The statement is correct, with three details:

- The services sit one level deeper, inside a "Core services" sub-group.
- "About Mammoet" is also in this list.
- Industrial Solutions first appears in the menu in the Wayback snapshot of 2025-11-04. It is absent on 2025-10-06. "Sustainability" was renamed "Environment" between the 2025-07-02 and 2025-08-03 snapshots.

## 3. Data centers

- URL: https://www.mammoet.com/industrial-solutions/data-centers/ (HTTP 200). The page title reads "Data center installation and heavy lifting | Mammoet", and the H1 reads "Simplifying Data Center Projects".
- It has 5 sub-pages: /How-we-help/, /safety/, /services/, /equipment/ and /use-cases/, all under /industrial-solutions/data-centers/. All are in the sitemap, with lastmod dates of 2026-04-09 to 2026-04-14.
- It is not in the sector menu, and the homepage HTML contains no link to it (0 occurrences of "data-centers").
- The only way in is from the /industrial-solutions/ page: "Data center & Semiconductor" and "Go to data center homepage".
- US spelling: /data-centres/ and /data-centers/ at the root both return 404.

## 4. Homepage changes, January 2024 to today

Method:
- The CDX API (from=2024, status 200, collapse=digest) returned 273 captures, from 20240104143551 to 20260911082846.
- I downloaded one snapshot per month (33 in total, raw `id_` versions), extracted the visible text and links, and compared them with the live page of 9 October 2026.

**Unchanged in every snapshot, word for word:**
- Hero headline "SOLUTIONS For ANY HEAVY LIFTING OR TRANSPORT CHALLENGE"
- Subline "We help the world to grow safely and efficiently, moving towards a sustainable future."
- The sector block
- The "Enabling the energy transition" text, including the "200 years" line
- The video link https://vimeo.com/730239249
- The hero image file /siteassets/01-home/hero-banner/mammoet-heavy-lifting-and-transport2.png

I checked the body text from the headline down to "Play Video" for 2024-01, 2025-01, 2026-01 and 2026-09, and each one is identical to the live page.

**What did change (menu and footer only):**

| When (first snapshot showing it) | Change |
|---|---|
| 2024-05-02 | Footer: "UK Gender Pay Gap Report 2023" link added |
| 2024-08-02 | Footer: "Anti-slavery statement" becomes "2024 Anti-slavery statement" |
| 2025-01-04 | Footer: copyright 2024 becomes 2025 |
| 2025-02-01 | Footer: "Anti-slavery statement (January 2025)" |
| 2025-05-13 | Footer: "Workers Welfare Statement" PDF added |
| 2025-08-03 | Menu: "Sustainability" (/sustainability/) becomes "Environment" (/environment/) |
| 2025-11-04 | Menu: "Industrial Solutions" added under Core services. Footer: gender pay gap report becomes the 2024 version |
| 2026-01-03 | Footer: copyright 2026 |
| 2026-02-04 | Footer: "Anti-slavery statement (January 2026)" |
| 2026-04-11 | Footer: link renamed "UK Gender Pay Gap Report" (no year) |
| 2026-07-31 | Menu: "Cookie statement" removed from Ethics and compliance |

There was also a front-end change between 2024-11 and 2024-12: image query parameters moved from webp/width=800 to width=760/610, which looks like a build or CDN change. The image files themselves stayed the same.

**One thing the static snapshots do not show:** the homepage has a "View our case studies" carousel. It is rendered by JavaScript from /api/casestudy with no filter and page size 4, so it always shows the 4 newest case studies. On 9 October 2026 these were:
- BW Maromba rig leg extension (2026-08)
- Munin deliveries to Aibel (2026-08)
- Saudi Aramco refinery turnaround (sitemap lastmod 2026-08-25)
- Pittsburgh Commercial Street Bridge (2026-07)

So these 4 tiles change on their own, and "has not changed" holds only for the hero and the authored copy.

## 5. Feeds and video

- **News feed: none.** The rendered homepage contains 0 links to /news/ inside main.
- **Social feed: none.** The footer has six icon links (Facebook, Twitter/X, LinkedIn, YouTube, Instagram, TikTok), and no feed is embedded. The only iframes on the page are reCAPTCHA and, after a click, the video.
- **There is a dynamic case-study carousel** (see 4). If the claim is "nothing on the homepage updates itself", it is wrong.
- **Video: corrected.** The button is `<a href="https://vimeo.com/730239249" data-lity>`. Lity is a lightbox script, and it is in /Static/js/corporate.ui.bundle.js. In a rendered tab, clicking the button keeps the URL at https://www.mammoet.com/ and opens an overlay with the iframe https://player.vimeo.com/video/730239249?autoplay=1. The video plays on the page in a pop-up Vimeo player. The visitor is only sent to vimeo.com when JavaScript is off.

## 6. News dates and cadence

- **No date on the page: confirmed.**
  - The sample article https://www.mammoet.com/news/first-kozvagohid-railway-bridge-installed-over-one-weekend/ shows tags (Sector, Expertise, Benefits, Location) but no date.
  - It has no `article:published_time` and no JSON-LD date. Its og:type is "case study", even though it is a news URL.
  - The listing at https://www.mammoet.com/news/ also shows no dates.
- **Where a date does exist:** the listing is rendered by JavaScript from POST /api/news, and every item carries a hidden `dateCreated` field. The API reports Total = 295 items, which matches the 295 /news/ URLs in sitemap.xml.
- **Do not use sitemap lastmod as a publication date.** On 2025-11-19, 12 old articles got a lastmod in one bulk edit.
- **Cadence, by API `dateCreated`, for 9 Oct 2025 to 9 Oct 2026: 19 items, about 1.6 per month.**
  - 2026 (16): Sep 28, Sep 24, Sep 22, Sep 5, Aug 31, Aug 25, Jul 23, Jun 5, May 4, Apr 13, Mar 26, Mar 20, Feb 16, Feb 5, Jan 22, Jan 9
  - 2025 (3): Nov 3, Oct 28, Oct 23
  - There were no items in December 2025, and none from 4 November 2025 to 8 January 2026.
- Corrected wording: "19 news items in the last 12 months, about 1.6 a month, with a two-month gap over the turn of the year."

## 7. Kiruna

- **Site page:** https://www.mammoet.com/news/mammoet-successfully-relocates-kiruna-church/
  - It is a news item, not a /cases/ page. No Kiruna URL exists under /cases/ in the sitemap.
  - Title: "Mammoet successfully relocates historic Kiruna Church in one piece". Its `dateCreated` is 2025-08-20.
  - **Words:** 417 for the article body (standfirst through the closing quote). Adding the title and the tag labels brings it to 442. Not 470.
  - **Photos:** 4 unique images (mmt-kirunachurch-16 as the hero, plus -5, -19 and -14). Not 5.
  - **Video:** none embedded and none linked. The only YouTube links on the page are the footer social icons.
- **YouTube film:** https://www.youtube.com/watch?v=F-BxtmrMD-8, "We took this church FOR A WALK...", on the Mammoet channel.
  - Published 2026-07-31, length 15:07.
  - **435,335 views on 9 Oct 2026**, from the `viewCount` value on the watch page.
  - It went up about a year after the site article and is not linked from it.
  - The channel also has at least 5 Kiruna Shorts, at about 2,000 to 5,400 views each.
- Corrected wording: "Our Kiruna page is about 420 words and 4 photos, with no video. Our own 15-minute Kiruna film on YouTube has 435,000 views and the page doesn't link to it."

## 8. Countries and languages

- **The header has no country or region selector.** The only switch is English / Deutsch. hreflang lists only en and de.
- **Language probes:** /fr/, /nl/, /es/, /zh/, /us/ and /en-us/ all return 404. /de/ returns 200, and /en/ redirects 302 to /.
- **Contact page** (https://www.mammoet.com/contact/):
  - It is rendered by JavaScript. The visitor picks "Finding my nearest Mammoet location", then "SELECT LOCATION", a list of **46 countries** from Algeria to Vietnam.
  - Choosing a country shows an office card (phone, email, address, Google Maps link). The URL stays /contact/, so there is no shareable country URL.
- **Exception:** a country landing page exists at https://www.mammoet.com/chile/ (HTTP 200, title "Mammoet Chile").
  - It is written in Spanish ("Soluciones para izaje y transporte pesado desde 2012") but marked `lang="en"`.
  - It is in sitemap.xml (lastmod 2025-11-18).
  - It is linked from neither the homepage, the contact page nor any news article.
- Corrected wording: "No country or region selector and no French version. Contact picks one of 46 countries without changing the URL. The only country page, a Spanish page for Chile, isn't linked from anywhere."

## 9. Careers

- The menu link https://jobs.mammoet.com/careers-home/ (the footer uses /careers-home) returns 200.
- DNS: `jobs.mammoet.com` is a CNAME to `jobs.mammoet.com.jibeapply.com`.
- The page source references Jibe more than 400 times, plus iCIMS strings: "iCIMS System ID", the privacy@icims.com notice, and the iCIMS privacy link.
- Platform: **Jibe**, iCIMS's candidate-experience front end, with iCIMS as the applicant tracking system behind it.
