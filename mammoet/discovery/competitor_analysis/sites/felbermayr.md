# Felbermayr site card

- URL: https://www.felbermayr.cc/en
- Tier: regional competitor (client list, 20 Oct 2026)
- Client's own words about it (from `client_docs/Competitors, inspirational websites (1).pdf`): none. The PDF lists "Felbermayr" with a link and no comment.
- Checked on: 2026-10-20, location of the request not recorded, logged out. Raw HTML fetched with curl; no browser render, no screenshots.
- Reviewer: desk review (agent), spot-checked by:

## Snapshot

Felbermayr is an Austrian family-owned group (Wels) in heavy transport, lifting and construction, active mostly in Central and Eastern Europe. The site (TYPO3, Solr search) is a group site that puts transport and lifting next to about 20 construction trades. It is German-first, with five more language editions, and is strong on locations and open equipment specs.

## Top navigation (written out exactly as on the live site)

Header: Search | language switch (DE, EN, SK, RO, CZ, BG) | Menu

Menu: Company | Transportation and lifting | Construction | News | Careers

- Company: Sites, Historie [German word on the EN site], Facts and figures, Executive Board, Organigram, Management, Governance, 360-degree-tour
- Transportation and lifting: Road, Rail transport/ITB, Projects, Machinery transport, Crane hire, Work platforms/fork lifts, Installation/move in, Engineered Solutions, Port operations, Warehousing, Ship transportation/RoRo, River and sea shipping, Container transport
- Construction: 19 items (general contractor through Building acoustics)
- Careers: Jobs in the team of possibilities, Application process, Working at Felbermayr, Apprenticeship and training

## Scores (0 absent, 1 basic, 2 good, 3 best in class)

| # | Dimension | Score | Evidence (URL + what is there) |
|---|---|---|---|
| D1 | IA and navigation | 1 | https://www.felbermayr.cc/en : organised by business unit (transport and lifting vs construction), then by service. 13 transport services sit flat next to 19 construction trades. No sector axis. Crane hire is item 5 of 13. |
| D3 | Localisation | 2 | https://www.felbermayr.cc/en : hreflang de-DE (x-default), en-US, sk-SK, ro-RO, cs-CZ, bg-BG on one domain with path prefixes (/, /en/, /sk/, /ro/, /cz/, /bg/). No country sites, no geo or browser-language redirect (Accept-Language sk and de both got the German root, HTTP 200, no redirect). Parity is partial: see Client lens. |
| D4 | Geo-relevant content | 2 | https://www.felbermayr.cc/en/transport-and-lifting-technology/crane-hire : "Where can I rent cranes near me?" with rental stations by country (13 in Austria, 7 in Germany, Romania/Slovakia), each linked to a location page. No country pages with local projects. |
| D5 | Local rep routing | 3 | https://www.felbermayr.cc/en/company/sites : location finder with filters for business area, service, country, ZIP/city and keyword; 106 entries with phone numbers. https://www.felbermayr.cc/en/company/sites/felbermayr-transport-und-hebetechnik-gmbh-co-kg-6 (Klagenfurt): address, phone, branch email, a named contact person with role, email and vCard, and a route planner. |
| D6 | Content-first storytelling | 1 | https://www.felbermayr.cc/en : H1 "Power in Motion", text intro, 3 news teasers, INFORMER magazine. No video or iframe element in the homepage HTML. |
| D7 | Freshness | 2 | https://www.felbermayr.cc/en/news : newest EN item 03/08/2026 ("Lanzendorf site continues to grow"); 9 EN items from 9 Mar to 3 Aug 2026. https://www.felbermayr.cc/aktuell : newest DE item 13/10/2026 ("Preisgekrönte Ingenieurskunst im Herzen Berlins"), not in English. |
| D8 | Social-to-site | 1 | https://www.felbermayr.cc/en header and footer: links to Facebook, YouTube, LinkedIn, Instagram. No feeds or embeds. |
| D10 | Project library | 1 | https://www.felbermayr.cc/en/transport-and-lifting-technology/projects : 6 "Mission reports and project references", dated 28/04/2021 to 04/08/2025, linking to news articles. News list has text, date range and business-area filters (https://www.felbermayr.cc/en/news), no country or equipment facet. |
| D12 | Equipment presentation | 2 (was 3, recalibrated 20 Oct: rubric 3 needs links from equipment to projects; none) | https://www.felbermayr.cc/en/downloads/technical-specifications : open tables per crane class (mobile folding, crawler, rough terrain, telescopic, lattice boom, loading) and per platform type, with max load, lift height, radius, axles and a PDF datasheet per model (e.g. LG 1750, 750 t). Filter by type and load capacity. No link from a crane to projects. |
| D13 | Proof | 1 | https://www.felbermayr.cc/en footer: Quality management and Accessibility Declaration pages linked. https://www.felbermayr.cc/en/company/facts-and-figures : turnover and staff charts 2011 to 2025. Certificates and safety data not checked. |
| D15 | Satellite integration | 1 | https://www.felbermayr.cc/en : "Felbermayr websites" footer lists rent.felbermayr.cc plus 16 group company domains. Work-platform rental runs on https://rent.felbermayr.cc/en/rent/rental-request. Training appears only as "Apprenticeship and training" under Careers. No used-equipment link found. |

## Tasks (clicks from the homepage, desktop)

Clicks counted from the links in the page HTML, not clicked in a browser. Menu items are behind a "Menu" button, which adds one click.

| Task | Clicks | Path | Notes |
|---|---|---|---|
| T1 Find a recent project in a given country and a local contact | 3 for a project, 3 to 4 for a contact | Menu > Transportation and lifting > Projects; Menu > Company > Sites > filter country > location | No country filter on projects or news. The Sites country dropdown lists every country in the world (Andorra, Afghanistan...), not the 17 where we counted addresses. |
| T3 Request a quote or talk to someone about a lift / crane rental | 1 | Homepage "Start Rental Request" (cranes, on-domain) or second button for platforms, forklifts and mini cranes (rent.felbermayr.cc) | Two enquiry routes split by equipment type. General contact form at https://www.felbermayr.cc/en/contact has no routing field beyond country. |
| T4 See what they did recently | 0 | Homepage "Latest news and information" (3 items) | In English, newest is 3 Aug 2026. |

## Client lens (what Mammoet asked for, 19–20 Oct)

- Services first vs sectors first: services first, but buried. The first level is the business unit, and crane hire is one of 13 transport items. No sector entry point.
- "Never let the user get lost": mixed. Clear rental CTAs on the homepage, but a hamburger menu with 40+ flat items and mixed-language labels.
- Location-aware suggestion or country selector: language switcher only. No location detection, no country suggestion. Languages follow the countries with yards (Slovakia, Romania, Czech Republic, Bulgaria) but there are no editions for Hungary, Poland, Croatia or the Netherlands, where it also has addresses.
- How the many languages and countries are handled: one domain, six language paths, one shared location database. Each language homepage shows its own news selection (SK and BG homepages lead with the May 2026 Robl item; EN leads with July and August 2026 items; DE has a 13 Oct 2026 item that EN lacks). The EN edition leaks German: "Zurück" in the menu, "Historie", "Das Magazin der Felbermayr-Holding", "Zur Ausgabe", "Rent cranes mieten in Linz", and the Thaur and Zvolen station links go to German URLs (/unternehmen/standorte/...). Countries are handled by the location finder, not by country pages.
- Social content on the site: links only.
- Equipment page: the best in this group. Open spec tables with filters and per-model PDFs (https://www.felbermayr.cc/en/downloads/technical-specifications). It lives under "Downloads", not under services.
- Office map / locations: filterable location finder with map (map needs Google Maps cookie consent) and per-location pages with named contacts and route planner (https://www.felbermayr.cc/en/company/sites).
- Site search (AI or guided): Solr search with result tabs All, Locations, Contacts, News, General Content (https://www.felbermayr.cc/en/search?q=crawler+crane returned crane hire, a 1,000 t crawler crane press item and wind logistics). Not AI, but faceted.
- Investors / financial info: family-owned, no IR. Facts and figures page charts turnover and employees 2011 to 2025.

## Patterns to take (adopt / adapt / avoid)

| Pattern | Where (URL) | Adopt / adapt / avoid | Why, in one line |
|---|---|---|---|
| Open spec tables with filters and model PDFs | https://www.felbermayr.cc/en/downloads/technical-specifications | adopt | Exactly what engineers want; Mammoet should add photos and link each crane to projects. |
| Location finder with service, country and ZIP filters | https://www.felbermayr.cc/en/company/sites | adapt | Strong base for the ABB-style map; limit the country list to real locations. |
| Location page with named contact, vCard and route | https://www.felbermayr.cc/en/company/sites/felbermayr-transport-und-hebetechnik-gmbh-co-kg-6 | adopt | The literal answer to "lead visitors to the nearest office and contacts". |
| "Rent cranes near me" station list on the service page | https://www.felbermayr.cc/en/transport-and-lifting-technology/crane-hire | adopt | Connects a service to the nearest yard in one step. |
| Search results grouped by Locations and Contacts | https://www.felbermayr.cc/en/search?q=crawler+crane | adapt | A cheap first step toward guided search. |
| Language editions with uneven content and German leaks | https://www.felbermayr.cc/en | avoid | A partly translated edition looks careless; publish fewer languages, fully. |
| Construction and heavy lift in one flat menu | https://www.felbermayr.cc/en | avoid | Dilutes the heavy-lift story. |

## What changed since our 8–9 Oct research

- Projects page now exists in English (https://www.felbermayr.cc/en/transport-and-lifting-technology/projects, HTTP 200, 6 items). Our notes said it existed only in DE, SK and CZ.
- German news has a new item dated 13 Oct 2026; English still ends at 3 Aug 2026, the same as our 8 Oct count.
- Footer group list: 16 group domains plus rent.felbermayr.cc. Robl Spezialtiefbau is now listed (acquisition news 29 May 2026). The EN footer does not list Dorn Lift (our note listed it, from the German homepage), but Dorn Lift is in the Sites finder. Our notes listed a Shop link (on the German site); no shop link appears in the EN homepage HTML today.
- Countries: we counted addresses in 17 countries on the Sites page (Austria 45 entries, Germany 34, then Slovakia, Romania, Netherlands and others). This matches the "17 countries" figure and does not support the "21 countries" note in our earlier file.
- Languages unchanged: six, confirmed by hreflang.

## Not verified

- Visual design, motion and mobile layout (no browser render; our 8 Oct note on yellow-on-blue type is not rechecked).
- Whether any language edition has a country-specific contact or page beyond translation (only SK and BG homepages were read).
- Certificates, safety and sustainability pages (Quality management page not opened).
- Apprenticeship and training page content; any academy or used-equipment site.
- Social counts today (LinkedIn 12,666 and YouTube 5.89K are from 8 to 9 Oct).
- Whether the location map works after consent.
