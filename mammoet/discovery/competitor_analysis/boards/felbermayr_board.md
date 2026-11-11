# 5. Felbermayr - competitor board

Source: `sites/felbermayr.md` (desk review 20 Oct 2026, request location not recorded, logged out, raw HTML only, no browser render, no screenshots). Template: `_board_template.md`. Client's words: none. The client list names "Felbermayr" with a link and no comment.

## 1. Value proposition

| Question | Stickies |
|---|---|
| Who is the site for? | Clients of an Austrian family group in heavy transport, lifting and construction, mostly in Central and Eastern Europe. One domain, six languages, German first. ([home](https://www.felbermayr.cc/en)) |
| | Also job seekers (Careers in the main menu) and readers of the INFORMER magazine. |
| What problem or job does it solve? | Move, lift and build. 13 transport and lifting services sit next to 19 construction trades in one menu. |
| What value does a crane rental customer get? | Open spec tables with filters and a PDF per model, a "Start Rental Request" button on the homepage, and rental stations listed by country. ([specs](https://www.felbermayr.cc/en/downloads/technical-specifications)) |
| What value does a project customer get? | Little proof: 6 "Mission reports and project references", 2021 to 2025, that link to news articles. ([projects](https://www.felbermayr.cc/en/transport-and-lifting-technology/projects)) |
| What is its main competitive advantage, as the site tells it? | Breadth and presence: 106 locations in the finder, addresses in 17 countries, turnover and staff charts 2011 to 2025. H1 "Power in Motion". ([facts](https://www.felbermayr.cc/en/company/facts-and-figures)) |
| What does it try to do better than the alternatives? | Locations and open specs. A filterable location finder with named contacts per location, and crane specs anyone can read without a form. **So what:** both are on Mammoet's list, and Felbermayr already does them. |

## 2. User jobs and needs

| User type | Job | How the site handles it | Support |
|---|---|---|---|
| Crane rental customer | 1. Find the right crane near me | "Where can I rent cranes near me?" lists rental stations by country (13 in Austria, 7 in Germany, Romania / Slovakia), each linked to a location page. ([crane hire](https://www.felbermayr.cc/en/transport-and-lifting-technology/crane-hire)) | well supported |
| | 2. Check specs and availability | Open tables per crane class with max load, lift height, radius, axles and a PDF per model. Filter by type and load. No availability. Lives under "Downloads". | well supported (no availability) |
| | 3. Ask for a quote from the local branch | "Start Rental Request" 1 click from the homepage. Platforms go to a second site. Contact form has no routing field beyond country. | poorly supported |
| Project manager | 1. Find proof of a similar project in my region | 6 project references. News filters by text, date and business area, no country facet. | poorly supported |
| | 2. Understand the services and engineering | 13 transport services, incl. Engineered Solutions, in a flat menu. Depth of service pages not in the card. | not checked in depth |
| | 3. Reach the right person | Location page with address, phone, branch email, a named contact with role, email and vCard, and a route planner. 3 to 4 clicks. ([Klagenfurt](https://www.felbermayr.cc/en/company/sites/felbermayr-transport-und-hebetechnik-gmbh-co-kg-6)) | well supported |
| Used equipment buyer | 1. Find a unit with specs | No used-equipment link found. | not supported |
| | 2. Ask for a price or tech sheet | | not checked |
| Investor | 1. Find results, reports, governance | Family-owned, no IR. Facts and figures charts and a Governance item under Company. | poorly supported |

## 3. Experience / user journey

| Stage | Stickies | Screenshots to take |
|---|---|---|
| Arrive | H1 "Power in Motion", text intro, 3 news teasers, INFORMER magazine. No video in the homepage HTML. Two rental buttons, cranes and platforms. ([home](https://www.felbermayr.cc/en)) | Home, first screen ([EN](https://www.felbermayr.cc/en)) |
| | No geo or browser-language redirect: Accept-Language sk and de both got the German root. | |
| Orient | Menu behind a "Menu" button: Company, Transportation and lifting, Construction, News, Careers. Organised by business unit, no sector axis. Crane hire is item 5 of 13. | Menu open on Transportation and lifting |
| | 40+ flat items, transport next to construction trades. **So what:** shows how a broad group dilutes the heavy-lift story. | Menu open on Construction |
| Local relevance | Six languages on one domain (DE, EN, SK, RO, CZ, BG). No editions for Hungary, Poland, Croatia or the Netherlands, where it also has addresses. | Language switch open |
| | EN edition leaks German: "Zurück", "Historie", "Zur Ausgabe", "Rent cranes mieten in Linz". Each language shows its own news selection. | EN menu with "Zurück" and "Historie" |
| | Location finder with filters for business area, service, country, ZIP / city and keyword, 106 entries. The country dropdown lists every country in the world. | [Sites](https://www.felbermayr.cc/en/company/sites) with the country list open; [Klagenfurt](https://www.felbermayr.cc/en/company/sites/felbermayr-transport-und-hebetechnik-gmbh-co-kg-6) |
| Proof | 6 project references dated 28/04/2021 to 04/08/2025, linking to news. No country or equipment facet. | [Projects](https://www.felbermayr.cc/en/transport-and-lifting-technology/projects) |
| | English news: 9 items from 9 Mar to 3 Aug 2026. German news has a 13 Oct 2026 item that English lacks. | [News EN](https://www.felbermayr.cc/en/news); [News DE](https://www.felbermayr.cc/aktuell) |
| Equipment | Open spec tables per crane class and platform type, filters by type and load, PDF per model (e.g. LG 1750, 750 t). No photos noted, no link to projects. Filed under Downloads. **So what:** the best equipment data in this group; Mammoet can put it under services and add projects. | [Technical specifications](https://www.felbermayr.cc/en/downloads/technical-specifications) |
| Contact and enquiry | Two enquiry routes by equipment type: cranes on-domain, platforms on rent.felbermayr.cc. General contact form routes by country only. | [Contact](https://www.felbermayr.cc/en/contact); [Rental request](https://rent.felbermayr.cc/en/rent/rental-request) (do not submit) |
| After enquiry | Not checked (no form submitted). | |
| Search and AI | Solr search with tabs All, Locations, Contacts, News, General Content. "crawler crane" returned crane hire, a 1,000 t press item and wind logistics. Faceted, not AI. | [Search "crawler crane"](https://www.felbermayr.cc/en/search?q=crawler+crane) |

## 4. Features and relevance for Mammoet

| Feature | Relevance for Mammoet |
|---|---|
| Open spec tables with filters and a PDF per model | Adopt. Exactly what engineers want. Add photos and link each crane to projects. |
| Location page with named contact, vCard and route planner | Adopt. The literal answer to "lead visitors to the nearest office and contacts". |
| "Rent cranes near me" station list on the service page | Adopt. Connects a service to the nearest yard in one step. |
| Location finder with service, country and ZIP filters | Adapt. Strong base for the ABB-style map; limit the country list to real locations. |
| Search results grouped by Locations and Contacts | Adapt. A cheap first step toward guided search. |
| Six language editions with uneven content and German leaks | Avoid. Publish fewer languages, fully. |

## 5. Visual quality and design

Not filled yet: needs Sasha's screenshots. The desk review fetched raw HTML only, no browser render.

| Criterion | Stickies |
|---|---|
| Visual hierarchy | not checked |
| Typography | not checked |
| Content design | Mixed-language labels on the EN edition ("Historie", "Zurück", "Das Magazin der Felbermayr-Holding"). |
| Brand expression | not checked |
| UI consistency | not checked |
| Interaction details | Location map needs Google Maps cookie consent. Whether it works after consent: not checked. |
| Motion and micro-interactions | not checked |
| Overall perceived quality | not checked |

## 6. Questions after the analysis

| Question | Stickies |
|---|---|
| What does everyone already have, without which Mammoet would not be competitive? | A rental request 1 click from home. A location finder with phones. News on the homepage. |
| What does this competitor do especially well? | Open crane specs with filters and PDFs. Location pages with a named contact and vCard. "Rent cranes near me" on the service page. Search grouped by Locations and Contacts. |
| What does the market solve poorly? | Projects by country. Linking a crane to the projects it did. Language editions with the same content. |
| Where can Mammoet create a better experience? | Felbermayr-depth specs, but under the service, with photos, the projects each crane did and a quote to the nearest office. |

Open questions: request location for the review; whether any language edition has country-specific pages; certificates, safety and sustainability pages; training content; whether the map works after consent; visual and mobile quality.
