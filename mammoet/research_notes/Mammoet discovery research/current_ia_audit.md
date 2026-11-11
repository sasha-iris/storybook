# Current IA and UX audit: mammoet.com, academy.mammoet.com, usedequipment.mammoet.com (as observed 8 October 2026)

Method: live HTML fetched with curl on 2026-10-08; sitemap.xml and robots.txt parsed for all three hosts; client-rendered parts (contact wizard, case/news listings, used-equipment filters and quote form) inspected in a real browser; Google Tag Manager containers downloaded and searched for vendor tags; Wayback Machine snapshots of the homepage compared from Jan 2024 to Sep 2026. Counts marked "sitemap" are URL counts in sitemap.xml, not verified page-by-page. Nothing below is from the client brief unless stated.

## 1. Navigation: primary nav, mega menu, utility nav, footer

### Takeaway
The main site's top nav has six items. The only real mega menu is "How we help": 9 sectors in 5 groups, each with 3 sub-services, so 36 links. The company's actual service lines (Heavy lifting, Heavy transport, Crane rental, Industrial Solutions) sit three levels down under "About us", next to Ethics and compliance and the sister sites.

### Cited Findings
- Main-site primary navigation tree (English), extracted from homepage HTML — [mammoet.com](https://www.mammoet.com/):
  ```
  Mammoet (logo → /)
  ├── How we help  [mega menu, intro "Choose your sector"]
  │   ├── Energy
  │   │   ├── Oil and gas (/oil-and-gas/) → LNG plant construction · Refinery turnarounds · Refinery construction
  │   │   └── Offshore (/offshore/) → Riser pulling · Topside integration · Topside load-out
  │   ├── Renewables
  │   │   ├── Onshore wind (/onshore-wind/) → Wind turbine transport · Wind turbine installation · Wind turbine maintenance
  │   │   └── Offshore wind (/offshore-wind/) → Jacket handling · Monopile marshaling · Turbine pre-assembly
  │   ├── Infrastructure
  │   │   ├── Civil engineering (/civil-engineering/) → Bridge installation · Prefabricated construction · Tunnel boring machine transport
  │   │   ├── Ports and shipyards (/ports-shipyards/) → Container crane relocation · Ship engine replacement · Vessel launching
  │   │   └── Mining and metals (/mining/) → Mine maintenance · Mine shutdowns · Mine transport
  │   └── Electricity
  │       ├── Power grid (/power-grid/) → Generator transport · HRSG transport · Transformer transport
  │       └── Nuclear power (/nuclear-power/) → Pressure vessel replacement · Nuclear decommissioning · Steam generator replacement
  ├── Case studies (/cases/)
  ├── Equipment (/equipment/)
  ├── Resources (/resources/)
  ├── About us  [dropdown]
  │   ├── About Mammoet (/about-us/) → Insights and news (/news/) · Careers (jobs.mammoet.com)
  │   ├── Core services (/core-services/) → Heavy Lifting · Heavy Transport · Crane rental services · Industrial Solutions
  │   ├── Safety first (/safety-first/)
  │   ├── Environment (/environment/)
  │   ├── Ethics and compliance → Code of conduct · Privacy statement
  │   └── More from Mammoet → Mammoet Academy · Used Equipment for sale · Mammoet Store (store.mammoet.com)
  └── Get In Touch (/contact/)  [CTA button]
  Utility: language switch (English / Deutsch), header search overlay ("What are you looking for?" + "Popular Content")
  ```
  — [mammoet.com homepage](https://www.mammoet.com/)
- "Mining and metals" sits in the "Infrastructure" group of the mega menu. — [mammoet.com](https://www.mammoet.com/)
- Label inconsistency inside the menu: group links read "Onshore wind" but the landing link reads "Onshore Wind"; "Wind turbine installation" links to the slug `/wind-turbine-assembly/`; menu says "Mining and metals", slug is `/mining/`; menu says "LNG plant construction", page H1 is "LNG construction". — [mammoet.com](https://www.mammoet.com/), [LNG page](https://www.mammoet.com/oil-and-gas/lng-construction/)
- Footer (main site): logo; social icons for Facebook, Twitter, LinkedIn, YouTube, Instagram, TikTok; link list Mammoet Academy · Mammoet Store · Used Equipment · Careers · Contact · Insights & news · Anti-slavery statement (January 2026) · UK Gender Pay Gap Report (PDF) · Workers Welfare Statement (PDF); legal row Disclaimer · Terms and conditions · Privacy statement · Site map. — [mammoet.com](https://www.mammoet.com/)
- The German nav differs from the English one. Top level: "Wie wir helfen · Referenzen · Equipment · Über uns · Kontakt aufnehmen", with no "Resources" item. Under "Über uns" it adds "Kranarbeiten", "Engineering und Studien" and "Nachhaltigkeit". The sister-site link is misspelled "Gebrauchte Epquipment zu verkaufen". — [mammoet.com/de/](https://www.mammoet.com/de/)
- An HTML sitemap page holds 716 links. — [mammoet.com/sitemap/](https://www.mammoet.com/sitemap/)

### Inferences
- The IA is organised by sector. Visitors who think "I need a crane / a heavy transport / a rental" have to go to About us > Core services. That is two levels under a label that suggests corporate information.
- The 9×3 sector-service grid means each sector page and its three sub-pages repeat a similar pattern. That makes 36 near-template pages in English, and the German tree mirrors them.

### Gaps
- I did not record mega-menu hover/keyboard behaviour frame by frame. Only the HTML structure and a mobile hamburger check were done.

## 2. Page types / templates and how many of each

### Takeaway
The main-site sitemap lists 1,098 URLs: 758 English and 340 German. News (296 EN) and case studies (291 EN) make up about 77% of English URLs. The three sites together list about 1,205 URLs, well short of the ~2,000 pages in the brief. The difference is probably PDFs, media and pages left out of the sitemap, but I could not verify that.

### Cited Findings
- mammoet.com sitemap counts by first path segment (EN): news 296, cases 291, equipment 77, resources 14, industrial-solutions 7, about-us 5, each of 9 sectors 4 (hub + 3 services) = 36, environment 4, crane-rental 3, ethics-and-compliance 3, safety-first 2, core-services 2, heavy-lifting 1, heavy-transport 1, energy-transition 1, plus utility pages (contact, search, sitemap, disclaimer, terms, preference-center, unsubscribe/confirmation pages, 404). — [mammoet.com/sitemap.xml](https://www.mammoet.com/sitemap.xml)
- German (/de/) counts: referenzen (cases) 128, news 74, equipment 77, sector trees 9×4, plus about/legal pages, 340 in total. — [mammoet.com/sitemap.xml](https://www.mammoet.com/sitemap.xml)
- The sitemap's lastmod dates are mostly 2023 (877 URLs), with 102 in 2024, 70 in 2025 and 49 in 2026. The homepage lastmod is 2026-03-25. — [mammoet.com/sitemap.xml](https://www.mammoet.com/sitemap.xml)
- Templates seen, identified by CMS block class names (`block--*`):
  - Homepage: banner, sector, container/content/media, case-study scroller, contact. Example: [/](https://www.mammoet.com/)
  - Sector hub: banner, sector accordion, content/media blocks, case-study scroller, shared carousel, contact. About 490 words. Example: [/oil-and-gas/](https://www.mammoet.com/oil-and-gas/)
  - Sector service: banner, "servicescroll" to sibling services, content/media, carousel, contact. About 370 words. Example: [/oil-and-gas/lng-construction/](https://www.mammoet.com/oil-and-gas/lng-construction/)
  - Core service: about 400–850 words. Examples: [/heavy-lifting/](https://www.mammoet.com/heavy-lifting/), [/crane-rental/](https://www.mammoet.com/crane-rental/) (851 words, about 20 content blocks)
  - Case study: tag header (Sector / Expertise / Benefits / Location), body, media, 3 related teasers. About 830 words. Example: [/cases/record-breaking-dragline-relocation-achieved-using-spmts/](https://www.mammoet.com/cases/record-breaking-dragline-relocation-achieved-using-spmts/)
  - News article: the same template as a case study, with the same tag header. About 860 words. Example: [/news/first-kozvagohid-railway-bridge-installed-over-one-weekend/](https://www.mammoet.com/news/first-kozvagohid-railway-bridge-installed-over-one-weekend/)
  - Equipment detail: description accordion, downloads, related, contact. About 100 words. Example: [/equipment/cranes/mobile-cranes/rough-terrain-cranes/rt760e/](https://www.mammoet.com/equipment/cranes/mobile-cranes/rough-terrain-cranes/rt760e/)
  - Equipment listing: Vue `equipment-listing` component. [/equipment/](https://www.mammoet.com/equipment/)
  - Resource/article hub: teasers, "Piet explains" video series. [/resources/](https://www.mammoet.com/resources/)
  - Country/office pages (see §3)
  - Industrial Solutions mini-site with 6 sub-pages: [/industrial-solutions/data-centers/](https://www.mammoet.com/industrial-solutions/data-centers/)
  - Contact (single Vue wizard, 0 server-rendered words): [/contact/](https://www.mammoet.com/contact/)
- Equipment detail pages in the EN sitemap, by type: mobile cranes 19, crawler cranes 11, ring cranes 10, prime movers 7, jacking systems 6, auxiliary 4, lifting systems 4, skidding 2, and single pages for other types. — [mammoet.com/sitemap.xml](https://www.mammoet.com/sitemap.xml)
- Careers are not on mammoet.com. They live on jobs.mammoet.com, whose page source references iCIMS/Jibe. — [jobs.mammoet.com](https://jobs.mammoet.com/careers-home)
- Academy sitemap: 45 URLs. Used Equipment sitemap: 62 URLs. — [academy sitemap](https://academy.mammoet.com/sitemap.xml), [usedequipment sitemap](https://usedequipment.mammoet.com/sitemap.xml)

### Inferences
- News and case studies share one template and one tag taxonomy (Sector / Expertise / Benefit / Location), so they are structurally the same content type. That overlap is a candidate for merging into a single "Projects & stories" type.
- About 60% of the German case and news archive is missing compared with English (128 of 291 cases, 74 of 296 news). German is a partial translation.
- The mass 2023 lastmod probably reflects a platform migration or re-save, not editorial updates. That is an inference only.

### Gaps
- I did not check whether the ~2,000-page figure counts PDFs in /globalassets/, the two sister sites, store.mammoet.com or HubSpot pages. Google site: counts were not reliable through the search tool available.

## 3. Location / region handling and languages

### Takeaway
Localization is almost absent. The main site has English and German only, with no French, no country or region selector, and no Canadian section. Office data exists, but only inside the contact wizard (46 countries), and you cannot link to it by URL. A handful of local pages (Australia, Taiwan, UAE, Chile, Canada West crane rental) were built one by one, each in a different template, and most are not linked from the navigation.

### Cited Findings
- Languages: hreflang declares only `en` and `de`. The /fr/, /es/, /pt/, /ca/ and /en-ca/ paths all return 404. — [mammoet.com](https://www.mammoet.com/), [mammoet.com/fr/](https://www.mammoet.com/fr/)
- The Chile page is written in Spanish but served with `<html lang="en">`, carries no hreflang, and mixes English case-study titles into its Spanish copy. It embeds 8 LinkedIn post links and 6 YouTube videos. — [mammoet.com/chile/](https://www.mammoet.com/chile/)
- Country pages under About us: Australia (address list of 4 branches, phone, email, YouTube video), Taiwan and UAE. They are linked from About us under "Discover our local presence". — [about-us](https://www.mammoet.com/about-us/), [about-us/australia](https://www.mammoet.com/about-us/australia/)
- "/crane-rental/canada-western/" ("Mammoet Canada Western is available 24/7", 9 branches, fleet 3t–750t, Episerver form) and "/crane-rental/canada-west-crane-maintenance-request/" do not appear in the main nav. In the pages I checked they are linked only from the HTML sitemap. The crane rental page shows a "Crane rental Canada Western" image without a link. — [canada-western](https://www.mammoet.com/crane-rental/canada-western/), [crane-rental](https://www.mammoet.com/crane-rental/)
- The contact wizard's "Finding my nearest Mammoet location" path lists 46 countries: Algeria, Australia, Azerbaijan, Belgium, Brazil, Canada, Chile, China, Colombia, Denmark, Djibouti, Egypt, Finland, France, Germany, Ghana, India, Indonesia, Iraq, Italy, Japan, Kazakhstan, South Korea, Lithuania, Malaysia, Mexico, Mozambique, Netherlands, Nigeria, Oman, Philippines, Poland, Qatar, Romania, Saudi Arabia, Singapore, Slovakia, South Africa, Spain, Sweden, Thailand, Türkiye, UAE, UK, US, Vietnam. Taiwan is not in the list, although /about-us/taiwan/ exists. — [mammoet.com/contact/](https://www.mammoet.com/contact/)
- Choosing Canada lists 16 offices: Edmonton, Puslinch, Toronto, Montreal, North Bay, Sarnia, Sudbury, Calgary sales, Fort McMurray, Calgary, Bonnyville, Mammoet Haisla JV, Pincher Creek, Vancouver, Fort St. John, Grande Prairie. Each has tel:, mailto: (two shared inboxes: sales.edmonton@ and sales.canadaeast@) and a Google Maps link. The URL stays /contact/ throughout. — [mammoet.com/contact/](https://www.mammoet.com/contact/)
- The case-study listing has a Country filter alongside Sector, Expertise and Benefit, so "Canadian projects" can be filtered but have no landing URL. News has only Sector / Expertise / Benefit. — [cases](https://www.mammoet.com/cases/), [news](https://www.mammoet.com/news/)
- The main JS bundle calls endpoints including `/api/offices/locations?language=`, `/api/form/locations`, `/api/form/subjects` and `/api/localisation/`. This shows office data is held centrally. — [corporate.app.bundle.js](https://www.mammoet.com/Static/js/corporate.app.bundle.js)

### Inferences
- "Local first" could be built from data that already exists (the office API, the case Country tag). What is missing is URL-addressable country or region pages, plus language versions beyond DE.
- Canada has a Montreal office but no French content anywhere on the site.

### Gaps
- I did not test IP-based geolocation or redirects from Canadian or French IPs.

## 4. Contact and conversion paths; forms; HubSpot

### Takeaway
Every page ends in the same Vue contact wizard. It takes 3–4 clicks to reach a local office phone number, with no URL change along the way. Forms are Optimizely (Episerver) Forms on mammoet.com and the Academy, and ActiveCampaign on Used Equipment. I found no HubSpot pages, forms or tags on any of the three domains or in their GTM containers.

### Cited Findings
- Contact wizard, step 0 ("Talk to us today – What do you need help with?"):
  - A new or existing project → Step 1 of 3: Telephone / Email / LinkedIn / WhatsApp → Step 2 of 3: "I require [service] within [sector] happening in [country]" → "Show me who to talk to"
  - I have a general inquiry
  - Finding my nearest Mammoet location → country search-select → office cards
  - Careers with Mammoet

  — [mammoet.com/contact/](https://www.mammoet.com/contact/)
- Click count from the homepage to a local phone number: header "Get In Touch" (1) → "Finding my nearest Mammoet location" (2) → open the country select (3) → pick a country (4). Using the inline block at the bottom of the homepage it is 3 clicks after scrolling. — [mammoet.com](https://www.mammoet.com/)
- Page-level forms on local pages (Chile, Canada West, Canada West maintenance request) are `EPiServerForms`. — [chile](https://www.mammoet.com/chile/), [canada-western](https://www.mammoet.com/crane-rental/canada-western/)
- Main contact block uses Google reCAPTCHA v3. — [mammoet.com](https://www.mammoet.com/)
- Searches for "hubspot", "hsforms", "hs-scripts" and "hbspt" found no HubSpot markup in any fetched page on the three sites, and none in GTM-MBSNFSN (main), GTM-NCMS87R (Academy) or GTM-TX5XB34 (Used Equipment). — [GTM main](https://www.googletagmanager.com/gtm.js?id=GTM-MBSNFSN)
- Subdomains info., go., lp., landing., pages., learn., events. and hub.mammoet.com do not resolve. Wayback shows www2.mammoet.com only as a retired legacy Academy host (Global/MM Training Center assets), now NXDOMAIN. — [Wayback CDX](https://web.archive.org/cdx/search/cdx?url=mammoet.com&matchType=domain)
- Used Equipment "Request a quote" posts to `mammoet46308.activehosted.com/proc.php` (ActiveCampaign). Fields: company, full name, email, phone with country code, message, checkbox. — [Grove GMK 4080-1](https://usedequipment.mammoet.com/usedequipment/cranes/mobile-cranes/grove-gmk-4080-1/)
- Phone numbers on the main site appear only in office cards and on local pages. The main site has no global phone number in the header or footer. — [mammoet.com](https://www.mammoet.com/)

### Inferences
- The HubSpot landing pages mentioned in the brief are probably on a HubSpot-hosted domain the client did not expose publicly, or they are campaign-only (noindex). Ask the client for the HubSpot portal domain and the list of live landing pages.

### Gaps
- I did not see a HubSpot page, so I cannot say where they live or how many exist. I did not submit any forms.

## 5. Homepage: block structure, change frequency, media use

### Takeaway
The homepage has five static blocks and about 108 words of visible text. The text and hero images are identical in every Wayback snapshot from January 2024 to September 2026. It has no news, no social feed and no embedded video.

### Cited Findings
- Block order:
  1. Banner: H1 "Solutions for any heavy lifting or transport challenge", static PNG hero
  2. Sector block: "Choose your sector to see how we help", 9 sectors in 5 groups, single photo
  3. Container: "Enabling the energy transition" copy + "Find out how we do it" (/energy-transition/) + media block whose "Play Video" links out to vimeo.com/730239249
  4. Case-study scroller (Vue, filterable by Sector/Expertise/Benefit, "View all case studies")
  5. Contact wizard

  — [mammoet.com](https://www.mammoet.com/)
- Visible text hash, block list and hero image paths (`/siteassets/01-home/hero-banner/mammoet-heavy-lifting-and-transport2.png`, etc.) are identical in snapshots dated 2024-01-04, 2025-01-04, 2026-01-03, 2026-06-08 and 2026-09-11. — [Wayback 2024-01-04](https://web.archive.org/web/20240104143551/https://www.mammoet.com/), [Wayback 2026-09-11](https://web.archive.org/web/20260911082846/https://www.mammoet.com/)
- On a 375px viewport the homepage is about 4,960px tall (about 6 screens), with no horizontal overflow. — [mammoet.com](https://www.mammoet.com/)
- Social channels exist (Facebook, Twitter, LinkedIn, YouTube, Instagram, TikTok), but the homepage only links to them as footer icons. — [mammoet.com](https://www.mammoet.com/)
- Rich media exists elsewhere but is scattered: Chile page (6 YouTube + 8 LinkedIn posts), Australia (YouTube), Resources "Piet explains" explainer series. — [chile](https://www.mammoet.com/chile/), [resources](https://www.mammoet.com/resources/)

### Inferences
- The homepage has stayed frozen for at least 2.7 years while news is published 1–3 times a month (see §6). That gap is direct evidence for the "digital brochure" complaint.

### Gaps
- I did not decode the gzipped June 2023 Wayback capture, so the date of the last homepage redesign is unknown.

## 6. Content inventory signals and overlaps

### Takeaway
There are about 290 case studies and about 300 news items, in matching templates and taxonomy. News is published roughly 1–3 times a month, and articles show no visible date. Services overlap across four places: sector sub-services, Core services, Industrial Solutions, and the Equipment catalogue.

### Cited Findings
- The case-study listing paginates 12 per page across 25 pages (about 300), consistent with 291 sitemap URLs. — [cases](https://www.mammoet.com/cases/)
- The news listing has 25 pages of 12, and card titles are cut off with "...". — [news](https://www.mammoet.com/news/)
- The 11 most recent news items, by sitemap lastmod: 2026-09-28, 09-24, 09-22, 09-08, 08-31, 08-24, 07-29, 06-25, 05-04, 04-13, 03-20, about 1.7 per month. Article pages show no visible publication date (one shows a date in its body copy). — [sitemap.xml](https://www.mammoet.com/sitemap.xml), [example article](https://www.mammoet.com/news/mammoet-awarded-heavy-lift-scope-for-beccs-stockholm/)
- Pagination links are rendered as `/news/&Page=1` (no "?"). robots.txt disallows `*&Projects`, `*&Delivering` and `*&Addressing`. — [news](https://www.mammoet.com/news/), [robots.txt](https://www.mammoet.com/robots.txt)
- Overlaps:
  - "Heavy lifting" and "Heavy transport" exist as Core services and also as "Expertise" tags on cases.
  - "Crane rental services" (Core service) overlaps with the 77 equipment pages and the Canada West crane rental page.
  - "Industrial Solutions" is a 7-page sub-site under About us > Core services, with its own data-center vertical, a sector that is not in the mega menu.
  - "Environment" (/environment/) also answers at /sustainability/, which redirects there and is linked from About us.
  - "Energy transition" is a standalone page reachable only from the homepage.

  — [core-services](https://www.mammoet.com/core-services/), [industrial-solutions](https://www.mammoet.com/industrial-solutions/), [sustainability → environment](https://www.mammoet.com/sustainability/)
- Insight content is split between /news/ (labelled "Insights and news") and /resources/ (14 articles, "Insights and innovations"). — [news](https://www.mammoet.com/news/), [resources](https://www.mammoet.com/resources/)

### Inferences
- The site uses "Insights" in two places with two different meanings, and sector data centers sit outside the sector menu. Both are taxonomy decisions for the workshop.

### Gaps
- I counted no word totals across the full inventory. Per-page words were measured on about 20 sampled pages (100 to 860 words).

## 7. How the three sites link to each other

### Takeaway
The three sites are separate subdomains on the same Optimizely/Episerver stack, with different headers, footers, GTM containers and languages. They link to each other only through footer or "More from Mammoet" lists, and the Store is linked under two different domains.

### Cited Findings
- Main site to sisters: "About us > More from Mammoet" and the footer link to academy, usedequipment and store.mammoet.com. — [mammoet.com](https://www.mammoet.com/)
- Academy footer links to Mammoet.com, store.mammoet.com and Used Equipment, plus the main-site legal pages. — [academy](https://academy.mammoet.com/)
- Used Equipment footer, under "Other Mammoet websites": "Mammoet.com" links to a local `/corporate-home/` path, the Store link points to www.mammoetstore.com (not store.mammoet.com), and there is an Academy link. — [usedequipment](https://usedequipment.mammoet.com/)
- Separate GTM containers: GTM-MBSNFSN (main), GTM-NCMS87R (Academy), GTM-TX5XB34 (Used Equipment). — page source of each site
- Used Equipment links YouTube @MammoetHeavyLifting, while the main site links a /channel/ URL. Academy has its own Facebook, LinkedIn and Instagram accounts. — [usedequipment](https://usedequipment.mammoet.com/), [academy](https://academy.mammoet.com/)

### Inferences
- Visitors who cross between the sites get three navigation systems and three analytics properties.

### Gaps
- I did not check store.mammoet.com in detail (it returned HTTP 403 to curl).

## 8. Academy and Used Equipment sites

### Takeaway
The Academy is a Dutch-first site for the Hoogvliet (Rotterdam) training centre. It has 45 URLs, booking is handed off to an external Plusport dashboard, and some content is stale. Used Equipment is a small, active catalogue of about 58 machines, with category facets and an ActiveCampaign quote form. Its data has several inconsistencies.

### Cited Findings
- Academy navigation:
  - TCVT courses (5): Machinist mobiele kraan, Bijscholing, ECOL, Hijsbegeleider, Machinist verreiker, plus Bijscholing Keurmeester
  - SSVV courses (4)
  - Overige (other) courses (8)
  - Over ons: Academy, Trainers, Nieuws, Inschrijven, Disclaimer, Klachtenprocedure, Code 95, Algemene voorwaarden, COVID-19
  - Worldwide: About us, Locations, Americas, Middle East & Africa, United Kingdom

  — [academy.mammoet.com](https://academy.mammoet.com/)
- The language mix is inconsistent. Course pages are Dutch, "Worldwide" pages are English but keep Dutch UI strings ("Meer weten? Bel ons op"), and /en/ serves the Dutch homepage. The `<html>` tag has no lang attribute. — [academy UK](https://academy.mammoet.com/uk/), [academy /en/](https://academy.mammoet.com/en/)
- The Academy homepage renders placeholder text "Case Case Case Case Geen resultaten gevonden", and /nieuws/ shows "Geen resultaten gevonden" (no results). The newest news URLs in the sitemap are from 2021, and a COVID-19 page is still in the navigation. — [academy](https://academy.mammoet.com/), [nieuws](https://academy.mammoet.com/nieuws/), [covid-19](https://academy.mammoet.com/covid-19/)
- Course page structure: Inhoud (content) / Opleidingskosten (costs) / Inschrijven (enrol) / Contact. For example, "TCVT W4-01 Machinist mobiele kraan" costs EUR 10,600 and runs 25 days with max 4 per group. The page states the price is valid "tot 30 juni 2026", which had expired at the time of this audit. — [machinist-mobiele-kraan](https://academy.mammoet.com/machinist-mobiele-kraan/)
- Booking flow: the course page links "Data en beschikbaarheid" to the root of https://mammoet.plusportdashboard.com/ (not to a course-specific page). Alternatively, enrolment is by email listing name, VCA number, Code 95 and billing details. Payment is by iDEAL or invoice. — [inschrijvingen](https://academy.mammoet.com/inschrijvingen/), [course page](https://academy.mammoet.com/machinist-mobiele-kraan/)
- The Academy contact form is an Episerver form with a country list of 19 that still includes "Russia". — [academy contact](https://academy.mammoet.com/contact/)
- Training locations: Hoogvliet NL, Teesside UK and Rosharon TX USA, plus MEA training delivered on site. — [locations](https://academy.mammoet.com/locations/)
- Used Equipment structure:
  - Categories: Used Mobile Cranes (17), Trucks (10), Trailers (10), Other (10), Crawlers (9), SPMTs (2)
  - Pages: FAQ, About us, New Stock Alert (weekly Tuesday email, "before it goes public on Thursday"), Contact (Schiedam NL, +31 88 650 2310)
  - Sitemap lastmod 2026-10-02

  — [usedequipment](https://usedequipment.mammoet.com/), [new-stock-alert](https://usedequipment.mammoet.com/new-stock-alert/)
- Listing filters (mobile cranes): Capacity, Year of construction, Brand, Type, Country, plus "Show all filters", in the URL path /usedequipment/cranes/mobile-cranes/. The facet counts add up to 27 while the category label says 17, and several "(SOLD)" machines are still listed. — [mobile cranes](https://usedequipment.mammoet.com/usedequipment/cranes/mobile-cranes/)
- Prices are formatted inconsistently on the same page: "€289.000,00", "€ 1,500,000 EUR", "$145,000.00 USD", "CAD $60,000.00", "$132.500,00 USD". — [usedequipment](https://usedequipment.mammoet.com/), [mobile cranes](https://usedequipment.mammoet.com/usedequipment/cranes/mobile-cranes/)
- Product page: description, spec table, terms note, "Download full specs PDF", Request a quote form (ActiveCampaign), and phone. — [Grove GMK 4080-1](https://usedequipment.mammoet.com/usedequipment/cranes/mobile-cranes/grove-gmk-4080-1/)

### Inferences
- The Academy markets mainly to Dutch customers, while its "Worldwide" section describes internal staff training, so the site mixes two audiences.

### Gaps
- I did not explore the Plusport booking UI itself, which is a third-party system.

## 9. Observable UX and accessibility issues

### Takeaway
The main problems are buried service lines, orphaned local pages, a wizard you cannot link to, no dates on news, stale or broken content on the Academy, and blocked pinch-zoom on all three sites.

### Cited Findings
- All three sites set `user-scalable=no` in the viewport meta, which blocks pinch-zoom (a WCAG 1.4.4 risk). — [mammoet.com](https://www.mammoet.com/), [academy](https://academy.mammoet.com/), [usedequipment](https://usedequipment.mammoet.com/)
- The mobile hamburger button on the main site has no accessible name (empty text and no aria-label). — [mammoet.com](https://www.mammoet.com/)
- The case-study "Filter" control is a generic element, not a button, in the accessibility tree. — [cases](https://www.mammoet.com/cases/)
- Every homepage image has `alt=""`, including the hero and sector images. On the Academy, 5 of 7 images have no alt attribute at all. — [mammoet.com](https://www.mammoet.com/), [academy](https://academy.mammoet.com/)
- Several headings are empty: `<h2>`/`<h3>` containing only a non-breaking space on crane-rental, canada-western, chile, data-centers and industrial-solutions. Oil and gas renders an H3 ("Sector:") before its H1. — [crane-rental](https://www.mammoet.com/crane-rental/), [oil-and-gas](https://www.mammoet.com/oil-and-gas/)
- The HTML sitemap links to 404s: /cases/year-round-construction-in-the-artic/ and /news/spmt-transport-arctic-lng-2-contract/. — [sitemap page](https://www.mammoet.com/sitemap/)
- Thin and long pages sit side by side: Equipment detail is about 100 words, while Crane rental is 851 words in about 20 content blocks. — [rt760e](https://www.mammoet.com/equipment/cranes/mobile-cranes/rough-terrain-cranes/rt760e/), [crane-rental](https://www.mammoet.com/crane-rental/)
- In the contact flow, the chosen country or office is never reflected in the URL. — [contact](https://www.mammoet.com/contact/)
- The homepage video leaves the site for vimeo.com. — [mammoet.com](https://www.mammoet.com/)

### Inferences
- These are point checks, not a full WCAG audit. A full audit should be scoped separately.

### Gaps
- I did not test keyboard order through the mega menu or the wizard, and ran no contrast measurements.

## 10. Tech observations

### Takeaway
All three sites run on Optimizely (Episerver) CMS with Episerver Find search and Episerver Forms, plus Vue components, OneTrust consent, GTM and a sizeable ad and tracking stack. I found no HubSpot on the public sites.

### Cited Findings
- Main site:
  - Episerver Find script `dl.episerver.net/13.6.1/epi-util/find.js`, `/find_v2/` API, robots.txt disallows `/*episerver*`, forms with class `EPiServerForms`
  - Vue app (`#vueApp`, components such as `casestudy-scroller` and `contact`), slick-carousel
  - Azure Application Insights

  — [mammoet.com](https://www.mammoet.com/), [robots.txt](https://www.mammoet.com/robots.txt)
- Consent: OneTrust (cdn.cookielaw.org, `onetrust-consent-sdk`), with Google Consent Mode defaults set to `ad_storage` and `analytics_storage` denied. — [mammoet.com](https://www.mammoet.com/)
- Scripts loaded in a browser session on /contact/: LinkedIn Insight (snap.licdn.com), TikTok pixel, Leadinfo, Facebook pixel, Bing UET, Google Ads (doubleclick), GTM, reCAPTCHA. GTM-MBSNFSN also references Microsoft Clarity, GA4 IDs G-VL5EV3818Z and G-DS8NXG85LR, a legacy UA- tag and Google Ads AW-379911465. — [mammoet.com/contact/](https://www.mammoet.com/contact/), [GTM-MBSNFSN](https://www.googletagmanager.com/gtm.js?id=GTM-MBSNFSN)
- The Used Equipment GTM has the same vendor set plus GA4 G-PYYGYRECH6 and AW-10786886922. The Academy GTM is lighter (GA4 G-YZSG4E0JC9, OneTrust, YouTube). — [GTM-TX5XB34](https://www.googletagmanager.com/gtm.js?id=GTM-TX5XB34), [GTM-NCMS87R](https://www.googletagmanager.com/gtm.js?id=GTM-NCMS87R)
- The Academy and Used Equipment also load Episerver scripts. — page source of each site

### Inferences
- Leadinfo (B2B visitor identification) plus LinkedIn and ads pixels suggest that marketing ops already run account-based tracking outside HubSpot. Confirm how HubSpot connects to these tools.

### Gaps
- I did not verify which consent state was active when the trackers loaded, because the OneTrust banner did not show in the browser profile used. Possible causes are an earlier consent in that profile or geolocation.
