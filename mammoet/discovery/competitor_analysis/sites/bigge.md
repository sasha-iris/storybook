# Bigge site card

- URL: https://www.bigge.com/
- Tier: regional competitor (client list, 20 Oct 2026)
- Client's own words about it (from `client_docs/Competitors, inspirational websites (1).pdf`): none. The PDF lists "Bigge" with a link and no comment.
- Checked on: 2026-10-20, from Kyiv Oblast, Ukraine (per ipinfo.io), logged out. Raw HTML fetched with curl. Much of the site renders with JavaScript, so news, search, equipment, contact and the quote modal were read in a browser. Non-essential cookies declined.
- Reviewer: desk review (agent), spot-checked by:

## Snapshot

Bigge Crane and Rigging Co. is a US crane rental and sales company headquartered in San Leandro, CA, in business for over 110 years (homepage). It lists 21 US branches and no Canadian ones. The site is a rental and sales funnel: phone numbers by intent, a large searchable fleet inventory with load charts, and 21 industry pages. Engineered heavy lift is mentioned but not shown as a service area.

## Top navigation (written out exactly as on the live site)

Header row: [search box "Search manufacturer, model, or keyword"] | Company | Locations | Contact | Careers | Sales: (713) 595-1071 | Rentals: (713) 595-1077

Second row: Crane Sales | Crane Rental | Parts & Service | Crane Charts | Tower Crane & Hoist | Industries Served | Crane Safety

Company menu: About Bigge | Why Bigge? | Safety | News | Media Gallery

## Scores (0 absent, 1 basic, 2 good, 3 best in class)

| # | Dimension | Score | Evidence (URL + what is there) |
|---|---|---|---|
| D1 | IA and navigation: organising axis, depth | 2 | https://www.bigge.com/ : transaction axis (Sales, Rental, Parts & Service, Charts), Industries Served sixth. Homepage leads with three intent cards: "Call Crane Sales", "Call Crane Rental", "Call Our Parts Team". Footer adds Rent a Crane by Location, by Type, Crane Rental Rates. Clear for rental buyers. No "project services" or engineered lift entry. |
| D3 | Localisation | 0 | https://www.bigge.com/ : `lang="en-US"`, no hreflang, no language or country selector. US only. |
| D4 | Geo-relevant content | 1 | https://www.bigge.com/crane-rental/houston-tx/ : Google map embed, address, phone, "Areas Served" (12 towns), branch description, loading hours, equipment types for rent. No local projects, no named people. |
| D5 | Local rep routing | 1 | Branch pages list a local phone (Houston 713-352-6832). The branch "Request a Quote" opens a modal "Request a Rental Quote" with Job Site City and State fields; no branch field was in the form DOM (https://www.bigge.com/crane-rental/houston-tx/). https://www.bigge.com/contact/ splits by intent (Rental, Sales, Parts, Something Else), each with a central 713 number. |
| D6 | Content-first storytelling | 1 | https://www.bigge.com/ : hero carousel ("New Liebherr All-Terrain Cranes, 12-Month LPO Program", "Request a Quote") and three "Bigge in Action" stories, all from Jun to Aug 2024. Stories are text with photos. Media Gallery is a historical photo archive (https://www.bigge.com/media-gallery/). |
| D7 | Freshness | 1 | https://www.bigge.com/news-media/ (rendered): latest item 28 Sep 2026 (ACT 100 press release). The next one is 17 Jul 2025. Latest "Cranes at Work" story 9 Aug 2024 (https://www.bigge.com/news-media/cranes-at-work/). One item in the last 14 months. |
| D8 | Social-to-site | 1 | https://www.bigge.com/ footer: links to Facebook, LinkedIn, Instagram, YouTube. No embeds or feeds seen. |
| D10 | Project library | 1 | https://www.bigge.com/news-media/ : categories Company News (53), Crane Industry Insights (14), Cranes at Work (76), Operational Excellence (8), Press Releases (32), Safety on the Job (19). The intro says you can browse "by story topic, location, crane type, or industry"; we saw only the topic categories. |
| D12 | Equipment presentation | 2 (was 3, recalibrated 20 Oct: rubric 3 needs links from equipment to projects; none) | https://www.bigge.com/crane-rental/crawler-cranes/ : 42 crawler listings, filters for Equipment Type, Capacity (ton range) and Manufacturer, card or list view. Detail https://www.bigge.com/crane-rental/cranes/liebherr-lr-11000/ : max capacity 1200 US tons, boom 59-551 ft, 6 winches, "Request Rental Quote", "View 2 Available For Sale", load chart link, phone, "Report an inaccuracy". No link to projects. Load charts hub at https://www.bigge.com/crane-charts/. |
| D13 | Proof | 1 | https://www.bigge.com/why-bigge/safety/ : safety framed as a core value. News has a 6 May 2025 press release on the SC&RA Crane & Rigging Group Safety Award. The header banner links out to cranesafety.org (`/thru/?url=https://cranesafety.org`) and the footer to opensourcecranesafety.org. No certifications or sustainability data seen. |
| D15 | Satellite integration | 2 | Careers on-domain (https://www.bigge.com/careers/). Used crane sales, parts, financing and "Sell Your Crane" all inside bigge.com (footer). Open Source Crane Safety is an external site (https://opensourcecranesafety.org). |

## Tasks (clicks from the homepage, desktop)

| Task | Clicks | Path | Notes |
|---|---|---|---|
| T1 Find a recent project in a given country and a local contact | Contact: 2. Local project: not found | Home > Locations > Learn More (e.g. Houston) | Branch page has no projects. News has no location filter that we could see. US only. |
| T3 Request a quote or talk to someone about a lift / crane rental | 1 | Home > hero "Request a Quote", or tap a phone number in the header | Quote modal asks for job site city and state, project details, contact. |
| T4 See what they did recently | 2 | Home > Company > News | Latest 28 Sep 2026, then a 14-month gap. |

## Client lens (what Mammoet asked for, 19-20 Oct)

- Services first (crane rental, project services) vs sectors first: rental and sales first, sectors second (https://www.bigge.com/). Crane rental is "bigger and bolder" here, but project services are not a visible area.
- "Never let the user get lost" (wayfinding, what-do-you-need entry points): good for rental. Three intent cards with phone numbers on the homepage; Contact splits by intent; most pages we opened (home, locations, search, load charts) end with "Can't find what you're looking for?" and a phone number.
- Location-aware suggestion (Kiwa-style banner) or country selector: none seen.
- Social content on the site: links only, no feeds.
- Equipment page: the strongest of the three regional sites. Faceted inventory, specs, load charts, rent and buy cross-links (https://www.bigge.com/crane-rental/crawler-cranes/). It does not link machines to projects.
- Office map / locations: https://www.bigge.com/locations/ groups 21 branches by region (Northern California ... Florida) with a map. In our session the map stayed on "Loading map..." after we declined cookies. Branch pages embed a Google map.
- Site search (AI or guided): keyword search with facets. "LR 1300" returned 74 results, filterable by Attachments for Sale (21), Cranes for Sale (2), Crane Information (23), General Page (28) (https://www.bigge.com/search/?q=LR+1300). Not AI. Useful precedent for equipment-led search.
- Investors / financial info: none seen. Privately held.

## Patterns to take (adopt / adapt / avoid)

| Pattern | Where (URL) | Adopt / adapt / avoid | Why, in one line |
|---|---|---|---|
| Faceted fleet inventory with capacity range filter and spec cards | https://www.bigge.com/crane-rental/crawler-cranes/ | adopt | Best equipment browsing in this group; the client wants a better equipment page. |
| Equipment detail with quote, load chart and "for sale" cross-link | https://www.bigge.com/crane-rental/cranes/liebherr-lr-11000/ | adapt | Add "projects this crane did" to beat it. |
| Faceted keyword search across inventory, charts and pages | https://www.bigge.com/search/?q=LR+1300 | adapt | A base for guided or AI search on equipment. |
| Intent entry points (rent, buy, parts) with phone numbers | https://www.bigge.com/ and https://www.bigge.com/contact/ | adapt | Clear "what do you need" start; Mammoet would use crane rental and project services. |
| Branch quote without branch context | https://www.bigge.com/crane-rental/houston-tx/ | avoid | The local page loses the local routing at the moment of conversion. |
| Undated "Bigge in Action" stories from 2024 on the homepage | https://www.bigge.com/ | avoid | Old stories on the homepage signal a dormant site. |

## What changed since our 8-9 Oct research

- Navigation: our earlier notes described a thin header with task IA in the footer. The rendered site has a second header row (Crane Sales, Crane Rental, Parts & Service, Crane Charts, Tower Crane & Hoist, Industries Served, Crane Safety) and a keyword search box. We cannot tell if this is new or was missed because our notes used raw HTML.
- Quote: earlier notes said "no explicit quote button" on the homepage. Today the hero carousel has "Request a Quote".
- Freshness: our NA notes said news dates were "not measurable". In a rendered browser they are visible: one item since July 2025 (28 Sep 2026), and the newest project story is from 9 Aug 2024.
- Unchanged: 21 US branches grouped by region, no Canada, no French, 21 industry links, three intent phone numbers.

## Not verified

- Whether the branch quote modal sends the branch with the request (no branch field in the DOM; we did not submit).
- Whether the Locations map renders for visitors who accept cookies or browse from the US.
- Location, crane type and industry filters on News, which the page text promises.
- Total fleet count across all types (we only opened crawler cranes).
- Behaviour for a US visitor (geo-IP). Fetched from Ukraine.
- Social follower counts and posting cadence (not re-checked today; see competitors_social.md).
- Mobile layout.
