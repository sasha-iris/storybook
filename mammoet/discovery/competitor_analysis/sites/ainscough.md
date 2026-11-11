# Ainscough site card

- URL: https://www.ainscough.co.uk/
- Tier: regional competitor (client list, 20 Oct 2026)
- Client's own words about it (from `client_docs/Competitors, inspirational websites (1).pdf`): none. The PDF lists "Ainscough" with a link and no comment.
- Checked on: 2026-10-20, location of the request not recorded, logged out. Raw HTML fetched with curl (training site via WebFetch); no browser render, no screenshots.
- Reviewer: desk review (agent), spot-checked by:

## Snapshot

Ainscough Crane Hire is the UK's largest mobile crane hire company, single-country, with 30 depots. The site is a WordPress lead-generation site for UK crane hire and contract lifts: services first, a big mega menu, a depot finder and a guided quote tool. Content exists (468 news URLs in the sitemap on 8 Oct) but has stalled since April 2026.

## Top navigation (written out exactly as on the live site)

Utility bar: 0800 272 637 | Get a Quote

Main: Services | Crane Fleet & Specifications | Locations | Sectors | Media | About | Careers | Training | Contact

- Services: Contract Lift & Crane Hire, Heavy Cranes, Special Projects, Lifting Services for Wind Energy (each with 4 to 8 sub-items)
- Sectors: Infrastructure, Construction, Industrial Crane Hire, Petrochemical, Oil & Gas, Power Generation, Emergency Response, Marine, Mining, Utilities, Events, Railways, Commercial Projects
- Media: Case Studies, News, Blog, Videos
- Training: Lifting Operations Training Standards, National Vocational Qualifications (NVQs)

## Scores (0 absent, 1 basic, 2 good, 3 best in class)

| # | Dimension | Score | Evidence (URL + what is there) |
|---|---|---|---|
| D1 | IA and navigation | 2 | https://www.ainscough.co.uk/ : Services is the first menu item, Sectors fourth. Mega menu goes three levels deep (e.g. Services > Lifting Services for Wind Energy > Quayside Discharging). Fleet and Locations sit in the top bar. |
| D3 | Localisation | 0 | https://www.ainscough.co.uk/ : `lang="en"`, no hreflang, no selector. UK only, which fits its market. |
| D4 | Geo-relevant content | 1 | https://www.ainscough.co.uk/locations/aberdeen/ : depot page has an H1 "Contract Lift and crane hire services in Aberdeen", phone, address and a site survey form. Generic copy, no local projects, no named people. |
| D5 | Local rep routing | 2 | https://www.ainscough.co.uk/locations/ : regions (Scotland, North West, North East, South West, South East), a Google Maps embed and every depot with its own phone. Home > Locations > depot = 2 clicks. Contact form (https://www.ainscough.co.uk/contact/) asks for site address and postcode, so it can route by area (routing itself not visible). |
| D6 | Content-first storytelling | 1 | https://www.ainscough.co.uk/ : hero is an image slider ("Finding the right lifting solution for your needs", images uploaded 2023/04), then text tiles. https://www.ainscough.co.uk/videos/ shows 2 videos. |
| D7 | Freshness | 1 | https://www.ainscough.co.uk/news/ : newest item 15 April 2026 ("Ainscough Helps Transform Sellafield Skyline"). Page 1 shows 12 items from 3 July 2025 to 15 April 2026, about 1 a month, then nothing for 6 months. 38 pages of news. |
| D8 | Social-to-site | 1 | https://www.ainscough.co.uk/ footer: links to Facebook, X, LinkedIn, Instagram. No feeds or embedded posts. |
| D10 | Project library | 2 | https://www.ainscough.co.uk/case-studies/ : 14 case studies on page 1, sector filter with counts (Construction 1, Industrial 2, Infrastructure 12, Petrochemical, Oil & Gas 2, Power Generation 6), plus a crane-type tag (Mobile, Heavy). No region or date filter. |
| D12 | Equipment presentation | 2 | https://www.ainscough.co.uk/crane-fleet/ : 6 classes with tonnage bands (City & Small up to 45T, All Terrain 55T to 250T, Heavy 300T to 800T, Crawler 300T to 700T, Mobile Tower MK88 & 140, Heavy Haulage). Full specs are gated behind a "Crane Specification Guide" form. https://www.ainscough.co.uk/crane-fleet/all-terrain/ has no model list. A "Safe Lifting Calculator" is linked. |
| D13 | Proof | 2 | https://www.ainscough.co.uk/locations/aberdeen/ : ISO 9001, ISO 14001, OHSAS 18001, RISQS 5 star, RoSPA Silver, "Make the Safe Choice". Sustainability and Accreditations pages linked from the menu. |
| D15 | Satellite integration | 1 | Careers: job list on https://careers.ainscough.co.uk (linked). Training: see Client lens. https://www.ainscough.co.uk/training/ does not link to https://www.ainscoughtraining.co.uk/ and the training site does not link back. |

## Tasks (clicks from the homepage, desktop)

Clicks counted from the links in the page HTML, not clicked in a browser.

| Task | Clicks | Path | Notes |
|---|---|---|---|
| T1 Find a recent project in a given country and a local contact | 1 to 2 for a project, 2 for a contact | Media > Case Studies; Locations > depot | UK only. No region filter on cases, so "near me" projects need reading titles. Depot pages show no projects. |
| T3 Request a quote or talk to someone about a lift / crane rental | 0 to 1 | Homepage quick form (name, email, phone, weight of item); or "Get a Quote" to https://portal.ainscough.co.uk/cranehire | The portal is a guided wizard: "Are you looking for a contract lift? Yes No", then "Do you know the type of crane required?", with an explainer at each step. |
| T4 See what they did recently | 1 | Media > News | Newest item is 15 April 2026. |

## Client lens (what Mammoet asked for, 19–20 Oct)

- Services first vs sectors first: services first. Services is menu item one; the homepage tiles lead with Contract Lift Hire & Crane Hire and Special Projects. Sectors come later. This is the order Mammoet wants.
- "Never let the user get lost": good on entry points. A phone number and "Get a Quote" sit on every page, and the quote portal asks plain questions with "What is a contract lift?" help. The mega menu is long (40+ links).
- Location-aware suggestion or country selector: none. A depot finder by region instead.
- Social content on the site: footer links only.
- Equipment page: classes and tonnage bands, specs behind a form. Worse than Felbermayr's open spec tables.
- Office map / locations: Google Maps embed plus a regional list of 30 depots with phones (https://www.ainscough.co.uk/locations/).
- Site search (AI or guided): WordPress search works (https://www.ainscough.co.uk/?s=crawler returns blog guides). Whether a search box is shown in the header was not checked. The guided quote portal is the stronger pattern.
- Investors / financial info: none found.
- Training / academy: the main site has a Training menu item and page (https://www.ainscough.co.uk/training/) that names an "Ainscough Crane Hire Skills Academy" at the Stockton-on-Tees depot, with phone 01257 478303 and training@ainscough.co.uk. Its counters ("Training Courses Available", "Training Days", "Training Hours") are 0 in the HTML, with data-count values 12, 4000 and 24000 (likely animated by script; not seen rendered). It has no course dates and no booking. The separate site https://www.ainscoughtraining.co.uk/ sells CPCS courses in Leyland and Central London with dates and seats (e.g. CPCS A61 Appointed Person, 2 to 6 Nov 2026, availability 7), "Book Now", and phone 01772 623591. Neither site links to the other. This is the same split Mammoet has, and it is a weakness: two phone numbers, two locations named, no shared booking.

## Patterns to take (adopt / adapt / avoid)

| Pattern | Where (URL) | Adopt / adapt / avoid | Why, in one line |
|---|---|---|---|
| Guided quote wizard with plain-language questions | https://portal.ainscough.co.uk/cranehire | adapt | A ready answer to "never let the user get lost" and guided search for crane rental. |
| Phone and Get a Quote on every page | https://www.ainscough.co.uk/ | adopt | The fastest path to a person, always visible. |
| Depot finder: map plus region list with per-depot phone | https://www.ainscough.co.uk/locations/ | adapt | Close to the ABB map brief; Mammoet needs it per country, with people. |
| Case studies with sector filter and counts | https://www.ainscough.co.uk/case-studies/ | adapt | Add country and service facets, which Ainscough lacks. |
| Specs gated behind a form | https://www.ainscough.co.uk/crane-fleet/ | avoid | Engineers want load charts now; a form is friction. |
| Academy disconnected from the main brand | https://www.ainscough.co.uk/training/ vs https://www.ainscoughtraining.co.uk/ | avoid | Two sites, two numbers, no links between them. |
| Mixed fleet claims | "400+ cranes" on https://www.ainscough.co.uk/ vs "more than 300 cranes" on https://www.ainscough.co.uk/crane-fleet/all-terrain/ | avoid | Inconsistent numbers cost trust. |

## What changed since our 8–9 Oct research

- Navigation matches our 8 Oct notes (Services, Crane Fleet, Locations, Sectors, Media, Careers, Training). The live site also has About and Contact in the bar.
- New finding: the quote portal is a guided step-by-step wizard, not only a form.
- New finding: the main site's Training page names a Skills Academy in Stockton-on-Tees, while the training site sells courses in Leyland and London. Our satellite notes said the training site "does not mention Ainscough Crane Hire"; that still holds, and the main site does not link to it either.
- Training site reviews now read "Based on 1034 reviews" (1,025 in our notes) and "850+ Fantastic Reviews" (unchanged).
- News: the newest dated item is 15 April 2026. Our 8 Oct notes counted sitemap URLs only (468 news) and did not find a date.

## Not verified

- Visual design, motion and mobile layout (no browser render).
- Whether a site search box is visible in the header (search URL works).
- Whether the contact form routes by postcode to a depot (only the fields are visible).
- Content of the Accreditations, Sustainability and Videos detail pages.
- Ainscough LinkedIn and Instagram counts today (28,983 and 2,916 are from 8 Oct).
- Training site booking flow (not walked through, as in our earlier notes).
