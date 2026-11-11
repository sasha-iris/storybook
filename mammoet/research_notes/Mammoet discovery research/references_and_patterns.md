# Reference websites and UX/IA patterns for the Mammoet redesign (mammoet.com, Academy, Used Equipment)

Research date: 2026-10-08. Every site marked "verified" was fetched on this date and the description reflects what the fetch returned. Sites that blocked automated fetching (403, timeouts, certificate errors) are listed under Gaps for each question and must be checked by hand before the workshop.

## Baseline: what Mammoet has today (for contrast in the workshop)

### Takeaway
mammoet.com today is a sector-led brochure: hero slogan, a sector chooser and one energy-transition video block, with no projects, news or local content on the homepage. The two satellites are thin and separate, and the Academy is Dutch-first with no catalogue filters or online booking.

### Cited Findings
- Main nav: How we help (sectors grouped as Energy, Renewables, Infrastructure, Electricity), Case studies, Equipment, Resources, About us, Get in touch; language selector shows English and German (/de/) only ([mammoet.com](https://www.mammoet.com/)).
- Homepage has a hero ("Solutions for any heavy lifting or transport challenge"), a "Choose your sector" block and an energy-transition video block. There is no projects or news module beyond an "Insights and news" link ([mammoet.com](https://www.mammoet.com/)).
- Satellites linked in the footer: academy.mammoet.com, usedequipment.mammoet.com, store.mammoet.com, jobs.mammoet.com ([mammoet.com](https://www.mammoet.com/)).
- Academy: opens in Dutch (nl), courses grouped only through the menu (TCVT, SSVV, Other), no filters by location, language or type, no date calendar, no prices; "Direct inschrijven" links to seven featured courses, otherwise phone/email/contact form; a "Case" area holds four placeholder entries ([academy.mammoet.com](https://academy.mammoet.com/)).
- Used Equipment: six category tiles with counts (Mobile cranes 17, Trucks 10, Trailers 10, Other 10, Crawlers 9, SPMTs 2, so 58 listings in total), "New arrivals", "Deal of the month" (Sennebogen 5500SL at EUR 525,000), "Most popular"; no visible filter or sort controls; cards carry reference no., brand, model, capacity, year, price or "Price on request", country/location; enquiry is phone or email to a Schiedam address ([usedequipment.mammoet.com](https://usedequipment.mammoet.com/)).

### Inferences
- The gap to the client's vision is large on three axes at once: no fresh content on the homepage, no local layer (only EN/DE language), no shared project library feeding the sector pages.
- Used Equipment has 58 items. That is too few for marketplace-grade faceted search; category tiles plus 3 to 4 filters (type, capacity, year, location) and a sticky enquiry form are enough.

### Gaps
- Case studies page on mammoet.com was not fetched, so the current number of case studies and their filters are unknown.

## 1. Audi F1 digital presence and other F1 team sites

### Takeaway
The Audi Revolut F1 Team homepage (audif1.com) is a race-weekend "front page": the hero, gallery, schedule, weather and shop modules are all re-skinned for the current Grand Prix, and a countdown to the next session sits in the hero. McLaren does the same with an "Up next" schedule list but no timer. Neither embeds live social feeds; social is handled as curated image tiles and footer links.

### Cited Findings
- Audi F1 header is minimal: logo, profile icon, burger menu; the full nav lives in the footer (Team, Races, Audi R26, Official Store, Careers, Corporate, News & Media) ([audif1.com](https://www.audif1.com/)).
- Audi F1 homepage section order on 2026-10-08 (17 sections): (1) hero "R17 Singapore Grand Prix", "Follow the GP" button and a countdown to FP1 in "hrs / mins / secs"; (2) Singapore campaign: collectible Team Cards with raffle; (3) Singapore livery promo; (4) Las Vegas VIP raffle; (5) race card for Singapore (9 to 11 October 2026) with circuit map; (6) gallery of about 24 Singapore images in a lightbox; (7) weekend schedule Fri/Sat/Sun; (8) Marina Bay weather widget, hourly and 7-day; (9) shop video for the adidas Singapore collection; (10) the car (R26) and a road car (RS 5); (11) Revolut card sign-up with a regional-availability disclaimer; (12) "News & Media: On Track. In Focus." grid of about 50 cards grouped by race weekend; (13) Audi and partner statements; (14) Team "We are ready"; (15) Careers video; (16) Instagram grid as static image tiles with "Follow us on Instagram"; (17) footer with six social networks and partner logos ([audif1.com](https://www.audif1.com/)).
- Audi F1 shows no language or region selector; news cards carry no visible publication dates ([audif1.com](https://www.audif1.com/)).
- McLaren Racing nav: News, Formula 1, IndyCar, Endurance, Heritage, More, Store, Racing Club; the Formula 1 mega menu carries a "Next race" card for Singapore (Round 17) ([mclaren.com/racing](https://www.mclaren.com/racing/)).
- McLaren "Up next" module lists the next seven races with dates (Singapore 9 to 11 Oct to Abu Dhabi 4 to 6 Dec), no countdown timer; "Latest news" is a four-card carousel and "Celebrating our heritage" a carousel of about 15 evergreen stories; no visible filters, tags, dates or social embeds ([mclaren.com/racing](https://www.mclaren.com/racing/)).

### Inferences
- The pattern worth borrowing is the "event-driven front page": one current event (for Mammoet, a live project milestone or a trade show) re-skins the top three modules, while the rest of the page is stable evergreen content. That gives a "frequently updated" feel with a small editorial effort.
- Mammoet translation of the Audi modules: hero + countdown (next big lift, next trade show, next Academy course start); event gallery (photos from site); schedule (project milestones or show dates); "news grouped by event" (stories grouped by project); careers; social tiles.
- Weather widget, raffles and merch are fan-engagement devices and do not transfer to a B2B buyer. Say this in the workshop so the reference is not copied literally.
- Social-to-site: both F1 teams send people outward to social rather than embedding feeds. For the reverse direction (social post to site), the useful pattern is a dedicated landing URL per campaign or project, which the section library can produce. Audi's "Follow the GP" hero button is that kind of destination.
- Countdowns only work when there is a hard, public date. For Mammoet, use them for trade shows, webinars and Academy course starts, not for client projects whose dates are confidential or slip.

### Gaps
- williamsf1.com could not be fetched (page exceeded 10 MB), so Williams is not verified.
- Update cadence for Audi F1 could not be measured because cards carry no dates. Snapshot evidence only: the weekend content was live for the current race.
- No public write-up from Audi or its agency describing the CMS or editorial workflow was found in this pass.
- How audif1.com behaves when no race weekend is on (off-season hero) was not observed.

## 2. B2B industrial/engineering sites: project storytelling, filtering, localization

### Takeaway
Boskalis has the clearest filterable project library in the peer set (137 projects with market, activity, period, continent and country facets with counts). Vestas shows a lightweight "Choose your site" pattern with a handful of country sites. Most peers verified here have no project content on the homepage, which leaves room for Mammoet to stand out.

### Cited Findings
- Boskalis projects overview: 137 projects, 23 pages; facets Market (Offshore energy 59, Ports 48, Infra 42, Other 7), Activity (Dredging & inland infra 82, Offshore energy 48, Salvage 7), Period (5 bands from 1990 to 2020), Continent (6) and Country (about 60, with counts); sort by relevance or alphabet; no keyword search and no map; a "Project highlights" row of four large cards above the grid ([boskalis.com/projects](https://www.boskalis.com/projects)).
- Boskalis nav: About us, Activities, Markets, Sustainability, Careers; utility links Download center, Press, Contact, language switch (Nederlands); Projects sits under About us ([boskalis.com/projects](https://www.boskalis.com/projects)).
- Vestas homepage: product hero, feature promos, mission, four solution cards, thought leadership, latest news with "See all", annual report, key figures (+207 GW installed, 88 countries), sustainability, careers, blog teaser; no projects module; header "Choose your site" lists Global plus DE, CN, JP, US, CA sites ([vestas.com](https://www.vestas.com/en/)).

### Inferences
- Boskalis is the reference for the "one project library" idea, and also a warning: the period facet stops at 2020 and Projects is buried under About us, so the library reads as an archive rather than fresh content. Mammoet should put projects in the main nav and on the homepage, sorted newest first.
- Facets with counts are a good model for Mammoet (sector, service, region, country, year). Adding a "near me" default (pre-filter by the visitor's country, with a visible chip to clear it) is the step Boskalis does not take, and it delivers "local first, global second".
- Vestas shows that a global company can run only a few country sites (5) and keep the rest global. That is a realistic scope for Mammoet: global English plus a small set of regional editions rather than 40 country sites.

### Gaps
- Van Oord projects page returned almost no content (only the label "Cutter suction dredgers"), so its filters were not verified.
- DEME projects URL (deme-group.com/projects) returned 404; the correct path was not found in this pass.
- ABB (timeout), Maersk (header overflow), Sarens (certificate error) could not be fetched.
- Not checked for lack of budget: Siemens Energy, Liebherr corporate, Caterpillar, Ørsted, Bechtel, Fluor, Heerema, Allseas, Saipem. They should not be quoted in the workshop until someone has checked them by hand.

## 3. Localization patterns (geo-IP, selectors, local contacts, hreflang, French for Canada)

### Takeaway
Google's own guidance settles the main decision: do not auto-redirect or swap content by IP. Give each locale its own URL (subdirectories such as /en-ca/ and /fr-ca/), connect them with hreflang, and let people choose on every page. "Local first" should be delivered as a dismissible suggestion and a pre-applied, removable filter, not as a forced redirect.

### Cited Findings
- Google: "Avoid automatically redirecting users from one language version of a site to a different language version of a site" and "Don't use IP analysis to adapt your content"; IP analysis is unreliable and can stop crawlers from finding all variants ([Google Search Central](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)).
- Google: use separate URLs per language and hreflang annotations (in markup, HTTP headers or sitemaps); hreflang also acts as a geotargeting signal; subdirectories (example.com/de/) are easy and low-maintenance, URL parameters are "not recommended" ([Google Search Central](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)).
- Google cites "a Canadian business with English and French versions" as the case for separate language URLs; each page should use one language for content and navigation; regional duplicates in one language need rel=canonical plus hreflang ([Google Search Central](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)).
- Google recommends showing links "on all pages for users to select their region and/or language of choice" ([Google Search Central](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)).
- Shopify UX guidance: if there is both a country and a language selector, place them together; users look in the header or footer, often for a globe icon ([Shopify dev docs](https://shopify.dev/themes/internationalization/country-language-ux)).
- Industry guidance: IP geolocation "is not an exact science", so any auto-redirect must be overridable; label languages in their own language and avoid flags for languages ([Toppan Digital](https://toppandigital.com/us/blog-us/best-practice-for-country-language-selectors-on-international-websites)).
- When an equivalent page exists in the other language the selector should link to it, otherwise to that locale's home page (AVEVA's documented rule) ([AVEVA](https://www.aveva.com/es-es/governance/language-selector/)).
- Vestas: header "Choose your site" with Global plus five country sites, including Canada ([vestas.com](https://www.vestas.com/en/)).
- Mammoet Academy already has regional pages (Americas, Middle East & Africa, UK) under "Worldwide" but no addresses or venues ([academy.mammoet.com](https://academy.mammoet.com/)).

### Inferences
- Recommended pattern for Mammoet, built from the cited rules:
  1. URL per locale: /en/ (global), /en-us/, /en-ca/, /fr-ca/, /de/ and so on, with hreflang pairs and x-default on /en/.
  2. On first visit, read the IP only to show a dismissible banner ("You seem to be in Canada. View Mammoet Canada in English or French?"). Never redirect. Remember the choice in a cookie.
  3. Header: one globe control that opens a combined region + language picker (Shopify rule), languages written in their own names, no flags for languages.
  4. Locale homepages are the global homepage plus three local slots: "Projects near you" (project library pre-filtered by country, with a "see all worldwide" link), "Your local team" (named representatives with photo, role, phone, email), "Nearest office / yard" (address, map link). Everything else is inherited from global, which keeps translation work small.
  5. French for Canada: a full fr-CA locale (not machine-translated boilerplate around English content, which Google flags as a poor experience). Quebec's language law (Bill 96) puts extra pressure on French for Quebec visitors; legal review is needed (not researched here).
- Since IP-based content changes are discouraged, "Projects near you" on the global /en/ page should be client-side and personalised only after the banner choice, or limited to the locale URLs, so that crawlers always see the same content.

### Gaps
- Nielsen Norman Group and Baymard articles on country selectors were not found in this search pass; no NN/g or Baymard claims are included.
- Maersk local-information pages (a likely strong "nearest office" example) and ABB's country selector could not be fetched.
- Bill 96 / Charter of the French Language requirements for websites were not researched; flag for legal.

## 4. Content-first IA patterns (hub-and-spoke, shared tags, single project library, social, newsroom)

### Takeaway
The verified references converge on one structure: a small set of hubs (sectors, services, projects, news) linked by shared tags, with one project library feeding every sector and service page through filtered lists. F1 sites show the "freshness" layer (event-driven front page, news grouped by event); Boskalis shows the library with faceted filters.

### Cited Findings
- Audi F1 groups its ~50 news cards by race weekend rather than by date or category ([audif1.com](https://www.audif1.com/)).
- McLaren separates time-bound "Latest news" from an evergreen "Heritage" carousel on the same page; categories exist only as URL paths (/formula-1/, /heritage/), not visible tags ([mclaren.com/racing](https://www.mclaren.com/racing/)).
- Boskalis facets (market, activity, period, continent, country) with counts across 137 projects ([boskalis.com/projects](https://www.boskalis.com/projects)).
- Vestas splits its media area into Company News, Press Office, Blog, Social Media, Images, Videos, and previews only news and blog on the homepage ([vestas.com](https://www.vestas.com/en/)).
- Audi F1's social presence on the homepage is a static Instagram image grid plus footer links to six networks, not a live feed ([audif1.com](https://www.audif1.com/)); McLaren shows no social module at all ([mclaren.com/racing](https://www.mclaren.com/racing/)).

### Inferences
- Proposed Mammoet IA (fewer pages): Home, Sectors (4 hubs), Services (4 core services), Projects (one library), Equipment, News & stories, About/Careers, Contact (local). Each sector and service page is mostly a filtered view of Projects + Stories by tag, plus a short intro and a local contact block, so there is far less copy to write.
- Shared tag taxonomy for all content types: sector, service, equipment type, country, region, year. Projects, stories, equipment and people (representatives) all carry country, which makes "local first" a filter, not a separate site.
- "Stories grouped by project" (the Audi grouping by race weekend) suits Mammoet: one project page collects milestone updates over time (mobilisation, lift day, completion), giving recurring fresh content from a single project.
- Social done well = curated tiles that link to a site page about the same story, and a campaign landing URL used in the social post. Social done poorly = an unmoderated live embed (third-party scripts, cookie consent blocking, empty states, off-brand posts). Neither F1 team embeds live feeds, which supports the curated approach.

### Gaps
- No verified example of a B2B industrial newsroom with project-grouped stories was fetched; Maersk, DEME and Van Oord newsrooms were not reachable.
- No agency case study write-up (Awwwards, Siteinspire) for an industrial brand was retrieved in this pass.

## 5. Modular section-based design systems in a headless CMS

### Takeaway
Payload's Blocks field is designed for exactly this: a page is an ordered list of blocks chosen from a defined set, and blocks defined once can be reused across collections by reference. A cap of about 50 sections is enforced by what is registered in the config, and per-page limits are set with min/max rows.

### Cited Findings
- Payload: "blocks let you mix and match different content types in any order"; typical blocks include Quote, CallToAction, Slider, Gallery; each block is stored with a blockType ([Payload docs](https://payloadcms.com/docs/fields/blocks)).
- Payload example layout field uses minRows 1 and maxRows 20 ([Payload docs](https://payloadcms.com/docs/fields/blocks)).
- Blocks can be defined once in the top-level config and referenced by slug with blockReferences; referenced blocks cannot be extended per collection and their access control runs once without collection data ([Payload docs](https://payloadcms.com/docs/fields/blocks)).
- filterOptions can restrict which blocks are allowed in a field; a disallowed block present on save raises a validation error ([Payload docs](https://payloadcms.com/docs/fields/blocks)).

### Inferences
- Use filterOptions/allowed-block lists per page type so marketers cannot put, say, an equipment spec table on a careers page. This keeps a 50-block library safe for self-service landing pages.
- Suggested inventory grouped for the workshop (names are proposals, not sourced): Heroes (static, video, event + countdown, project); Navigation aids (anchor bar, breadcrumb); Content (rich text, two-column text + media, key figures, quote, timeline/milestones, FAQ, downloads); Lists fed by queries (project grid filtered by tag, story grid, "projects near you", equipment grid, course list, people/representatives, office locator); Media (gallery, video, before/after); Conversion (CTA band, contact form, enquiry form, newsletter, event registration); Social (curated social tiles); Trust (client logos, certifications, safety stats). That is roughly 35 to 40, leaving headroom under the cap.
- Query-fed list blocks (filtered by tag + locale) are what lets marketers build a landing page in minutes without writing project copy again.

### Gaps
- No published benchmark for "typical number of sections in a corporate B2B site" was found; the 35 to 40 estimate above is mine.
- Payload's localization (field-level locales, fallback locale) was not fetched in this pass and should be confirmed for the fr-CA plan.

## 6. Used equipment marketplaces and training academies

### Takeaway
The big marketplaces (Ritchie Bros/RB Global, Mascus) blocked automated fetching, and the Liebherr used-machines URL tried returned 404, so no external reference in this category is verified yet. Mammoet's own satellites are documented above; their gaps (no filters, no online enquiry form, no course calendar or booking) are the brief.

### Cited Findings
- Mammoet Used Equipment: 58 listings, category tiles, no filters, contact by phone/email only ([usedequipment.mammoet.com](https://usedequipment.mammoet.com/)).
- Mammoet Academy: Dutch default, menu-only grouping, no calendar, no prices, no online booking form on the landing page ([academy.mammoet.com](https://academy.mammoet.com/)).

### Inferences
- Used equipment: listing page = category tiles + 3 to 4 filters + cards with photo, key specs (capacity, year, hours/mileage), price or "on request", location; detail page = gallery, spec table, downloadable datasheet, sticky enquiry form that pre-fills the reference number, a named sales contact. These can all be sections from the shared library, so the satellite can live inside the same Payload instance.
- Academy: course catalogue with filters (course type, location, language, certificate), a course detail page with "next dates" list (the countdown block fits here: "next start in 12 days"), price, and a booking/enquiry form per date. Regional pages become filtered views by location, matching the main site's locale model.

### Gaps
- Ritchie Bros (rbauction.com, 403), Mascus (403), Sarens (certificate error), Liebherr used machines (404 at /en-int/used-machines) were not verified. Someone must open them by hand and take screenshots before the workshop.
- No external training-academy reference (e.g. Liebherr training, crane operator schools with online booking) was fetched.

## Shortlist: top 10 references for Mammoet

### Takeaway
Seven references are verified on 2026-10-08; three are recommended but need a manual check before being shown.

### Cited Findings
1. Audi F1 homepage, hero with countdown + race-weekend modules: the clearest example of an event-driven, frequently refreshed front page; screenshot the hero and the "On Track. In Focus." grid ([audif1.com](https://www.audif1.com/)).
2. Audi F1 footer and burger nav: shows how few navigation items a content-first site needs when the homepage does the work ([audif1.com](https://www.audif1.com/)).
3. McLaren Racing "Up next" list and Formula 1 mega-menu "Next race" card: a date-driven module without a timer, safer for project dates that move; screenshot the mega menu ([mclaren.com/racing](https://www.mclaren.com/racing/)).
4. McLaren "Latest news" vs "Heritage" carousels: fresh and evergreen content side by side, a model for Mammoet's 200-year legacy plus live projects ([mclaren.com/racing](https://www.mclaren.com/racing/)).
5. Boskalis project library: a single filterable library with faceted counts by market, activity, period, continent and country; the direct model for replacing many sector pages ([boskalis.com/projects](https://www.boskalis.com/projects)).
6. Vestas "Choose your site": a global site with only five country editions including Canada, a realistic scope for "local first" ([vestas.com](https://www.vestas.com/en/)).
7. Google Search Central, multi-regional sites: the rule set that rules out IP redirects and sets the /fr-ca/ + hreflang structure; show it as the "why" behind the banner pattern ([Google](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)).
8. Shopify country/language selector UX guidelines: one combined region + language picker in the header, globe icon ([Shopify](https://shopify.dev/themes/internationalization/country-language-ux)).
9. Payload Blocks field docs: proof that the capped section library and marketer-built landing pages are native to the chosen CMS ([Payload](https://payloadcms.com/docs/fields/blocks)).
10. Mammoet's own Used Equipment and Academy sites as "before" screens: they show exactly what the redesign fixes (no filters, no booking, Dutch-only Academy) ([usedequipment.mammoet.com](https://usedequipment.mammoet.com/), [academy.mammoet.com](https://academy.mammoet.com/)).

### Inferences
- To replace items 8 to 10 with industry peers after a manual check: Ritchie Bros (marketplace search and auction calendar), Maersk local information pages (country contacts), Van Oord or DEME projects (project storytelling).

### Gaps
- Screenshots were not captured in this pass; the descriptions above say which part of each page to screenshot.
- Williams F1, Van Oord, DEME, ABB, Maersk, Sarens, Ritchie Bros, Mascus and Liebherr used machines all need a manual browser check, since automated fetching failed for each.
