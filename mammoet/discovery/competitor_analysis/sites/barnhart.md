# Barnhart site card

- URL: https://www.barnhartcrane.com/
- Tier: regional competitor (client list, 20 Oct 2026)
- Client's own words about it (from `client_docs/Competitors, inspirational websites (1).pdf`): none. The PDF lists "Barnhart" with a link and no comment.
- Checked on: 2026-10-20, from Kyiv Oblast, Ukraine (per ipinfo.io), logged out. Raw HTML fetched with curl. Blog page also rendered in a browser. No geo-IP behaviour for US or Canadian visitors could be observed.
- Reviewer: desk review (agent), spot-checked by:

## Snapshot

Barnhart Crane & Rigging is a family-owned US heavy lift and heavy haul firm from Memphis (founded 1969, per https://www.barnhartcrane.com/about/). It runs 71 branch cards on its Locations page, 62 in the US and 9 in Western Canada (ex-NCSG). The site is a branch network and services site: lift, transport, a video library and a quote funnel. It is US English only.

## Top navigation (written out exactly as on the live site)

Utility row: Blog | Careers | About | Notice of Data Security Incident

Main row: Lift | Transport | Industries | Locations | Videos | Contact

Footer: Lift | Transport | Industries | Locations | Contact, then ABOUT | CAREERS | NEWS | SURPLUS | EQUIPMENT | PROJECTS | PRIVACY POLICY | COOKIE POLICY | MODERN SLAVERY DISCLOSURE

## Scores (0 absent, 1 basic, 2 good, 3 best in class)

| # | Dimension | Score | Evidence (URL + what is there) |
|---|---|---|---|
| D1 | IA and navigation: organising axis, depth | 2 | https://www.barnhartcrane.com/ : services lead the menu (Lift, Transport), Industries is third. https://www.barnhartcrane.com/lift/ lists Crane Service, Heavy Lift Cranes, Innovative Rigging, Machinery Moving, and its "Get a Quote" carries the service (`/crane-services-quote/?interest=Service:Crane And Rigging Services`). Projects, Equipment, News and Surplus live only in the footer. |
| D3 | Localisation | 0 | https://www.barnhartcrane.com/ : `lang="en"`, no hreflang, no language or country selector. No French for the Canadian branches. |
| D4 | Geo-relevant content | 1 | https://www.barnhartcrane.com/decatur-alabama/ : branch history (opened 1992), areas served (15 towns in AL and TN), local yard fleet list (all terrain cranes to 365 tons, 500-ton gantry, six-line Goldhofer PSTe). https://www.barnhartcrane.com/edmonton-alberta/ : two generic paragraphs, Indigenous partnerships block, three service cards. No local projects or named people on either page. A local Edmonton story exists (https://www.barnhartcrane.com/video-352-tires-and-745-kilometres-heavy-haul-through-edmonton/) but the Edmonton branch page does not link to it. |
| D5 | Local rep routing | 2 (was 3, recalibrated 20 Oct: rubric 3 needs a named rep; Barnhart routes to a branch, no person) | https://www.barnhartcrane.com/locations/ : 71 cards, each with VIEW BRANCH INFO, GET DIRECTIONS and GET A QUOTE (`/branch-quote-request/?Branch=002 Decatur, AL`). Branch pages carry the same link (Decatur `?Branch=002 Decatur, AL`; Edmonton `?Branch=C011 - Edmonton, AB`). The Formstack form (https://barnhart.formstack.com/forms/branch_quote_form) has a field labelled "Branch" with `"hidden":true`, filled from the URL. Address search, "Find Me" and a Mapbox map on the Locations page. No named person. |
| D6 | Content-first storytelling | 2 | https://www.barnhartcrane.com/videos/ : 128 videos on site (Wistia player), filter by category (e.g. Customer Success Stories, Remove And Replace) and by industry (e.g. Wind, Nuclear, Data Centers). Homepage shows 4 "Featured Videos". Project pages are short text only (https://www.barnhartcrane.com/bowl-mill-remove-and-replace-arizona/). |
| D7 | Freshness | 1 | https://www.barnhartcrane.com/blog/ : latest post 13 Jul 2026; before that 29 Apr 2026 and 10 Feb 2026. One post a month at most in the archive. Nothing in the last 3 months. The footer NEWS link (`/news/`) redirects to `/blog/`. |
| D8 | Social-to-site | 1 | https://www.barnhartcrane.com/ footer: links to Facebook, Twitter, YouTube, LinkedIn. https://www.barnhartcrane.com/blog/ sidebar: a Facebook "like box" plugin with `stream=false` (page badge, no posts). No feeds of posts. |
| D10 | Project library | 1 | https://www.barnhartcrane.com/projects/ : 155 entries, alphabetical by job type ("Absorber Vessel Transport" ... ), duplicates such as two "Bridge Girder Set". No filter, no date. Project pages have prev/next links only. |
| D12 | Equipment presentation | 1 | https://www.barnhartcrane.com/equipment/ : 34 cards with Category and Sub-Category filters. Detail page https://www.barnhartcrane.com/cc8800/ has one sentence ("nominal capacity of 1600 tons"), no specs, no load chart, no link to projects or quote. |
| D13 | Proof | 2 | https://www.barnhartcrane.com/about/safety/ (also /safety/): "Target Zero", Risk Based Safety and the TSP plan explained. About submenu has Awards (https://www.barnhartcrane.com/about/accolades/). Footer links a Modern Slavery Disclosure PDF. No certifications or sustainability data seen. |
| D15 | Satellite integration | 1 | Careers off-domain at http://www.barnhartcareers.com/. Surplus on-domain with type filter (https://www.barnhartcrane.com/surplus/). Canada partly on a second domain: https://ncsg.com/ is "Barnhart - NCSG Crane & Heavy Haul" and links back to barnhartcrane.com branch pages. |

## Tasks (clicks from the homepage, desktop)

Clicks counted from links in the page HTML, not clicked through in a browser.

| Task | Clicks | Path | Notes |
|---|---|---|---|
| T1 Find a recent project in a given country and a local contact | Contact: 2. Local project: not possible | Home > Locations > VIEW BRANCH INFO (e.g. Edmonton) | Branch page gives address, phone and quote. It has no local projects. Projects list has no country or region filter. |
| T3 Request a quote or talk to someone about a lift / crane rental | 1 (general) or 2 (branch) | Home > GET A QUOTE (`/crane-services-quote/`), or Home > Locations > GET A QUOTE (branch pre-filled) | Contact page also splits into Crane & Rigging, Heavy Transport, Major Project and General Information forms (https://www.barnhartcrane.com/contact/). |
| T4 See what they did recently | 1 | Home > Blog | Latest post 13 Jul 2026. Videos (1 click) are undated in the list. |

## Client lens (what Mammoet asked for, 19-20 Oct)

- Services first (crane rental, project services) vs sectors first: services first. Lift and Transport are the first two menu items, Industries third (https://www.barnhartcrane.com/).
- "Never let the user get lost" (wayfinding, what-do-you-need entry points): mixed. Good: every quote link carries its context (service or branch). Bad: Canada sends people in a loop. Locations has "View Canadian Locations" to https://ncsg.com, ncsg.com links back to barnhartcrane.com branch pages, and the Edmonton branch page has "View Branch Details" to https://ncsg.com/location/edmonton/, an NCSG-branded page whose phone link dials 306-757-5993 while it shows (780) 960-6300.
- Location-aware suggestion (Kiwa-style banner) or country selector: none seen. "Find Me" on the Locations page only (https://www.barnhartcrane.com/locations/).
- Social content on the site: no feeds. Facebook like box without posts on the blog. Video library is on-site, not embedded from social.
- Equipment page: filterable list, but detail pages are one line (https://www.barnhartcrane.com/cc8800/). Below what the client wants.
- Office map / locations: Mapbox map, address or ZIP search, "Find Me", 71 cards with directions and quote (https://www.barnhartcrane.com/locations/). Closest to the ABB idea among the three sites reviewed here.
- Site search (AI or guided): no site search box seen in the header HTML.
- Investors / financial info: none. Family-owned company; no investor page seen.

## Patterns to take (adopt / adapt / avoid)

| Pattern | Where (URL) | Adopt / adapt / avoid | Why, in one line |
|---|---|---|---|
| Branch carried into the quote form as a hidden field | https://www.barnhartcrane.com/locations/ and https://barnhart.formstack.com/forms/branch_quote_form | adopt | Lead reaches the right office without the visitor choosing one. |
| Service carried into the quote form (`?interest=Service:...`) | https://www.barnhartcrane.com/lift/ | adopt | Same routing logic for services, fits "services first". |
| Branch page with local fleet and areas served | https://www.barnhartcrane.com/decatur-alabama/ | adapt | Good base; add local projects, a named rep and local video. |
| Video library with category and industry filters | https://www.barnhartcrane.com/videos/ | adapt | Strong content asset; link it to branch and equipment pages. |
| Two domains for one country, with loops | https://ncsg.com/ and https://www.barnhartcrane.com/edmonton-alberta/ | avoid | Visitor gets lost and sees an old brand with a wrong phone link. |
| One-line equipment detail pages | https://www.barnhartcrane.com/cc8800/ | avoid | No specs, no proof, dead end. |

## What changed since our 8-9 Oct research

- Confirmed: branch pages, not only the Locations page, pass the branch into the quote form. Decatur and Edmonton both link to `/branch-quote-request/?Branch=...`. The Formstack "Branch" field is still hidden from the visitor. Our verification note (competitors_social.md 8b) holds.
- Correction to our notes: Canada is still split across two domains. Our NA notes said Canada "is no longer fully handed off". True for ncsg.com's home links, but the Locations page still says "View Canadian Locations" to ncsg.com, and the Edmonton branch page now links out to an NCSG-branded page (not mentioned in our notes; we cannot say when it was added).
- New in this check: ncsg.com says "Over 60 Branches" while barnhartcrane.com says "Over 70" and lists 71.
- Unchanged: latest blog post still 13 Jul 2026, so no new post in the 12 weeks since our notes. `/news/` now redirects to `/blog/` (our notes cited `/news/`).
- New detail: the video library holds 128 videos with category and industry filters; we had not counted it before.
- Unchanged: 155 projects, 34 equipment cards, careers off-domain, no French, no hreflang.

## Not verified

- Behaviour for a visitor in the US or Canada (geo-IP redirect or banner). We fetched from Ukraine.
- Whether the header has dropdown menus or a search rendered by JavaScript. Only the server HTML was read for the homepage.
- Whether submitted branch quotes are really routed to the branch (we did not submit any form).
- Social follower counts and posting cadence (not re-checked today; see competitors_social.md).
- Mobile layout.
- Dates of videos in the library (list is undated; one video page shows "0 Views").
