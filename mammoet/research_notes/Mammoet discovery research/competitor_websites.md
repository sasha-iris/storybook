# Competitor websites: UX and information architecture scan (October 2026)

Method note: pages were fetched on 2026-10-08 with WebFetch and with curl (a desktop browser user agent, link and heading extraction). The fetching machine's IP resolved to Ukraine (ipinfo.io returned `UA`), which matters for the geo-IP observation on Sarens below. Several sites block automated fetches (Collett 403, Enerpac product pages 403, Fagioli redirects away), so those profiles are thinner and say so. JavaScript-rendered widgets (maps, product finders, some filters) are not visible in raw HTML; where a filter was only seen as a `<select>` in markup, that is stated.

## Q1. Is the competitor set still right in October 2026?

### Takeaway
Two names on the brief have changed status: Fagioli no longer has its own website (fagioli.com redirects into CEVA Logistics after CEVA bought it in 2026), and ALE's domain did not respond. Deep South Crane & Rigging is a relevant US heavy-lift player worth adding as a light reference; it is the only US competitor found with a Spanish language version.

### Cited Findings
- fagioli.com returns `301 Moved Permanently` to `https://www.cevalogistics.com/en/what-we-do/project-logistics/site-operations` (observed 2026-10-08). The target page itself returned 403 to automated fetches. — [fagioli.com](https://www.fagioli.com/)
- CEVA completed the purchase of Fagioli; CEVA's own press release is the primary source. Search summaries date completion to 31 March 2026, with about 450 employees joining CEVA. A Breakbulk exhibitor listing says April 2026, which conflicts. — [CEVA press release](https://www.cevalogistics.com/en/news-and-media/newsroom/press-release/ceva-completes-purchase-of-global-project-logistics-specialist-fagioli); [FreightWaves](https://www.freightwaves.com/news/ceva-snaps-up-record-setting-heavy-haul-firm-fagioli); [India Sea Trade News, July 2026](https://indiaseatradenews.com/ceva-logistics-wraps-up-fagioli-acquisition/)
- Barnhart's Locations page sends Canadian visitors off-site: "View Canadian Locations" links to `https://ncsg.com`. — [Barnhart locations](https://www.barnhartcrane.com/locations/)
- Deep South Crane & Rigging (deepsouthcrane.com) publishes `hreflang` alternates for `es` (`/es`) and `en` (`/en`), with nav: Capabilities (services: Daily Lifting, Capital Projects, Relocation & Decommissioning, Heavy Haul, Heavy Lift; industries: Heavy Industrial), Equipment (Cranes, VersaCrane fleet, downloadable 2026 equipment list PDF), Projects (`/resources/projects`), Company (About, Locations), Careers (Career Opportunities, Job Openings, Apprenticeships, "Heavy Hitters"), Contact. — [deepsouthcrane.com](https://deepsouthcrane.com/)
- `https://www.ale-heavylift.com/` and `https://ale-heavylift.com/` returned no HTTP response (curl status 000) on 2026-10-08. — [ale-heavylift.com](https://www.ale-heavylift.com/)

### Inferences
- Fagioli should move from "competitor website" to "competitor brand absorbed into a logistics group": there is no Fagioli site to benchmark. CEVA's site is a freight-forwarding IA, not a heavy-lift showcase, which itself is a signal (project heavy lift becoming a sub-page of a logistics portal).
- Barnhart's handoff of Canada to a separate brand (NCSG) means no US competitor serves a Canadian visitor with Canadian content on its own domain. This is directly relevant to the client's "Canadian visitors see Canadian projects" goal.

### Gaps
- ALE's current web presence and corporate status could not be confirmed in this pass (domain unresponsive). Treat as unverified; check manually before the workshop.
- Esta / Scheuerle-type transport firms were not profiled; Scheuerle and Goldhofer are OEMs rather than service competitors, and Barnhart already lists Goldhofer SPMT/PST units as its own fleet ([Barnhart equipment](https://www.barnhartcrane.com/equipment/)). Not judged relevant for an IA benchmark.

---

## Q2. Sarens (sarens.com), closest global peer

### Takeaway
Sarens has the most complete global IA of the set (Services, Markets, Equipment, 59 country contact pages, a dated news/project stream) and shows observable geo-IP personalisation of the header contact, but the content model is shallow: markets are anchors on one page, projects filter only by month and year, and country pages are contact cards, not local hubs.

### Cited Findings
- Primary navigation: About (Our Story; Mission & Code of Conduct; Safety, Health, Environment & Quality; ESG; News; Projects; Creators & Explorers; Sarens Women+; Awards), Services (Project Solutions; Equipment Rental & Transport; Wind Transport, Crane & Installation; Industrial Services & Construction; Equipment For Sale; Sarens Academy Training Centres), Markets (Civil Infrastructure; General Industry; Oil, Gas & Petrochemical; Nuclear Energy; Power - Thermal; Power - Renewables; Mining & Metals; Onshore Wind; Offshore Wind), Equipment (Sarens Giant Cranes; Hydraulic Cranes; Lattice Boom Cranes; Heavy Lifting Tower Cranes; Trucks & Trailers; Heavy-Duty Modular Trailers; SPMT; Gantries; Jacking Systems; Strand Jacks; Skidding; Barges; Twin Barges; Modular Barges; Material Handling Equipment; Equipment Data), Jobs (`jobs.sarens.com`), Shop (`sarensshop.com`), Get Your Brochures, Contact. — [sarens.com](https://www.sarens.com/)
- Markets are not pages: every Markets child is an anchor on one page (e.g. `markets.htm#nuclear-energy`). — [sarens.com](https://www.sarens.com/markets.htm)
- Geo-IP: fetched from a Ukrainian IP, the header showed Ukrainian phone numbers (+38 044 580 24 35, +38 067 352 64 00) and a named Ukraine contact's email at `sarens.com.ua`. The markup contains a country overlay (`country_new`, `countrymobile` classes repeated ~58 times). — [sarens.com](https://www.sarens.com/)
- Homepage order: header with local contact and six social icons (Facebook, X, YouTube, Instagram, LinkedIn, TikTok); hero; five brand-value YouTube films ("Brilliant Solutions", "Love for Tradition", "Dedication to Safety", "Global Spirit", "Zeal for Excellence"); News (3 items + "View all news"); "Global Office Locations" (list of 59 countries, Algeria to Zambia, each to `/contact/{country}.htm`); "Creators & Explorers" self-hosted MP4 (`/media/movies/creators-and-explorers.mp4`); Projects (3 items + "View all projects"); "Sarens Women+" MP4; footer with Media Center (Heavyweight News, Press Releases, Sarens in the Media, Picture of the Month, Movies), Investors, Equipment for Sale categories. — [sarens.com](https://www.sarens.com/)
- Freshness: news archive dates include 05/10/2026, 25/09/2026, 23/09/2026, 22/09/2026 and several on 07/09/2026; homepage news items include an SPMT load-out in Szczecin, six consecutive RoSPA Gold awards in the UK, and Advantis Sarens launching in Sri Lanka. — [Sarens news](https://www.sarens.com/about/news.htm)
- Projects page: a flat chronological card grid (30+ items: Antwerp bridge, Kennedy Space Center stacking, offshore wind marshalling in the Netherlands, Ontario generator installation, Taiwan offshore wind, etc.). The only filter controls in the markup are `month` and `year` selects (years 2011 to 2026). No industry, service or region filter. — [Sarens projects](https://www.sarens.com/about/projects.htm)
- Country page example (Canada): a "Contact" block with a country dropdown and `info.canada@sarens.com`, plus "Get in touch" form. No Canadian projects or people surfaced on the page. — [Sarens Canada](https://www.sarens.com/contact/canada.htm)
- Equipment Data: one page with jump links by type (Rigging Equipment, Hydraulic Cranes, Giant Cranes, Lattice Boom Cranes, Construction Cranes, Tower Systems, Jacking & Skidding Systems, Transport, Barges). — [Sarens equipment data](https://www.sarens.com/equipment/equipment-data.htm)
- Sitemap: 876 URLs, 664 of them under `/media`; `lastmod` values are all 2019-09-27, so the sitemap is not maintained. — [sarens.com/sitemap.xml](https://www.sarens.com/sitemap.xml)
- The site served a certificate chain that WebFetch could not verify ("unable to verify the first certificate"); curl with verification disabled worked. — [sarens.com](https://www.sarens.com/)
- Careers are off-domain (`jobs.sarens.com`); Academy is off-domain (`academy.sarens.com`). — [sarens.com](https://www.sarens.com/)
- Mammoet baseline for comparison: mammoet.com offers `en` and `de` hreflang only; nav exposes a sector picker ("Choose your sector": Oil and gas, Offshore, Onshore Wind, Offshore Wind, Civil engineering, Ports and shipyards, Mining and metals, Power grid, Nuclear power, each with 3 application children), Case studies, Equipment, Resources, About, Insights and news, Careers (off-domain `jobs.mammoet.com`), Core services (Heavy Lifting, Heavy Transport, Crane rental services, Industrial Solutions). — [mammoet.com](https://www.mammoet.com/)

### Inferences
- Sarens already does the cheapest version of "local first": swap the header phone/email by IP. It stops there; the rest of the homepage is identical globally.
- Sarens' strongest content asset is brand video (values films, Women+, Creators & Explorers) plus a dated news cadence of several posts a month. Its weakest is findability: no way to see "projects in Canada" or "nuclear projects".
- Mammoet's sector-to-application IA (sector > 3 applications) is already richer than Sarens' anchor-only Markets; this is a strength to keep.

### Gaps
- Geo-IP behaviour was observed from one country only (Ukraine). Whether a Canadian or US IP gets the respective local contacts was not tested.
- Individual project page format (fields, galleries, related content) was not inspected.

---

## Q3. US players: Bigge, Maxim, Barnhart, ALL, Lampson

### Takeaway
US sites are built around branch networks and rental transactions, not global project storytelling. Barnhart has the best local conversion pattern (every branch has its own page, directions and a pre-filled quote link). Maxim has the most mature rental funnel and careers segmentation. ALL has the cleanest Rent / Buy / Parts split and the only industry-filtered case studies. None combines local branches with local projects.

### Cited Findings

Bigge Crane and Rigging (bigge.com)
- Header nav is thin: About Bigge (Why Bigge?, Safety, News, Media Gallery), Locations, Contact, Careers, search. Task-based IA lives in the footer: Crane Rental ("Rent a Crane by Location", "Rent a Crane by Type", "Crane Rental Rates", Industries Served), Crane Library ("Crane Information Library", "Crane Load Charts"), Crane Sales (New & Used, Sell Your Crane, Crane Financing), Services. — [bigge.com](https://www.bigge.com/)
- Homepage leads with three phone CTAs by intent: Sales (713) 595-1071, Rental (713) 595-1077, Parts (713) 244-5271; then rental copy, sales inventory link, careers block, "20+ Crane Rental Locations Across the U.S.A.", "Bigge in Action" (3 project stories), and 21 industry links (e.g. Wind Turbine, Datacenter Construction, Telecommunications). No dated news on the homepage, no explicit quote button. — [bigge.com](https://www.bigge.com/)
- Locations page groups branches by region headings: Northern California, Southern California, Pacific Northwest, Gulf Coast, Rocky Mountain, Midwest, Southeast, Florida. — [Bigge locations](https://www.bigge.com/locations/)
- Load charts hub exists at `/crane-charts/`. — [Bigge crane charts](https://www.bigge.com/crane-charts/)

Maxim Crane Works (maximcrane.com)
- Nav: Rent (10 crane-type pages + "Request A Quote"), For Sale (`marketplace.maximcrane.com`), Load Charts (by category), Services (Engineering, Engineered Rigging, Heavy Hauling, Maintenance, National Accounts Program, Operated & Maintained Rentals, Project Management), Industries (Commercial Construction, Industrial, Infrastructure), About (Safety, ISO, Investor Relations, ESG, Press Room, Careers), Locations, Careers. Utility bar: Client Services (Agreements, Credit Application, Payment Portal), Resources (Blog, Case Studies, Testimonials, Press Room), Shop, Contact. — [maximcrane.com](https://www.maximcrane.com/)
- Homepage: "Towering Ambition? We Have a Crane For That." hero, eight crane-category cards each with a capacity range (e.g. Crawler 30–2,535 tons, All-Terrain 40–900 tons), "50+ locations" map, Shop Maxim Gear, used inventory, testimonials, "Ready to rent? Get a Quote Today!". Phone 877-MAX-LIFT in header and footer. — [maximcrane.com](https://www.maximcrane.com/)
- Two quote URLs for the same task (`/get-a-quote/` and `/rental-inquiry/`). — [maximcrane.com](https://www.maximcrane.com/)
- Careers segmented by audience: Why Maxim, Benefits, Field & Operations, Office & Corporate, Military & Veteran. — [maximcrane.com](https://www.maximcrane.com/careers/)
- Case studies page lists ~18 named projects (Mercedes-Benz Stadium, Lucas Oil Stadium, Boston Logan International Airport, Intel Fab 42, Caney River Wind Farm, Nashville CMA Fest 2025, etc.); no filter controls found in the markup. — [Maxim case studies](https://www.maximcrane.com/case-study/)

Barnhart Crane & Rigging (barnhartcrane.com)
- Nav: Lift, Transport, Industries, Locations, Videos, Contact; utility: Blog, Careers (off-domain `barnhartcareers.com`), About. Footer adds News, Surplus, Equipment, Projects. — [barnhartcrane.com](https://www.barnhartcrane.com/)
- Homepage: H1 "BARNHART CRANE+RIGGING", "MINDS OVER MATTER", service tiles (Proof Load Testing, Remove and Replace Equipment, Storage Solutions), "Over 70 Branches Across NORTH AMERICA" with "FIND A BRANCH", "Featured Videos" (4 items from an on-site video library), "How Can We Help?" with "GET A QUOTE". — [barnhartcrane.com](https://www.barnhartcrane.com/)
- Locations: 71 branches, each with "VIEW BRANCH INFO" (own page, e.g. `/decatur-alabama/`), "GET DIRECTIONS" (Google Maps from "My Location"), and "GET A QUOTE" pre-filled with the branch (`/branch-quote-request/?Branch=002 Decatur, AL`). — [Barnhart locations](https://www.barnhartcrane.com/locations/)
- Projects: 155 project pages listed alphabetically by job type ("Absorber Vessel Transport", "Bridge Girder Set", "Chiller Installation"...), no filter in the markup, and titles are generic with duplicates suffixed `-1`. — [Barnhart projects](https://www.barnhartcrane.com/projects/)
- Equipment: ~34 cards (CC 1600 to CC 8800, LR 1700, Demag TC3000, gantries, strand jacks, Goldhofer SPMT/PST, barging) with a Category / Sub-Category filter (Heavy Lift Cranes, Operated Cranes, Rigging Systems, Transportation Systems...). — [Barnhart equipment](https://www.barnhartcrane.com/equipment/)
- Header carries a "Notice of Data Security Incident" link. — [barnhartcrane.com](https://www.barnhartcrane.com/)

ALL Erection & Crane Rental (allcrane.com)
- Nav: Rent (Rent from Us; All Equipment for Rent: Cranes, Boom Trucks, Aerial Lifts, Material Handlers; Specialized Transport & Hauling; Rental Equipment Guide; Get a Quote), Buy (parallel structure + Load Charts & Product Guides + Get a Quote), Parts, Find a Branch, Company (About, History, Contact, Why ALL?, Careers), Resources (FAQ, Load Charts & Product Guides, Industry Solutions, Case Studies, News, Lift Line, Crane Type Library, Component and Attachment Library), Apparel. — [allcrane.com](https://www.allcrane.com/)
- Homepage hero rotates a "Video Case Study: ALL the Moving Parts" and the "Lift Line Summer 2026" digital magazine; a "How can we help you?" tabbed chooser (Rent Equipment / Buy New or Used Equipment / Find Parts) with crane-type deep links; three recent case studies; newsletter "Stay Up to Date"; phone "US: 800-232-4100". — [allcrane.com](https://www.allcrane.com/)
- Case studies have a "Filter by Industry" dropdown: Commercial Construction, Emergency & Disaster, HVAC & Facility Maintenance, Maritime & Dock, Plants and Processing, Power Generation, Refinery & Petrochemical, Roads and Bridges, Sports & Entertainment, Telecommunications, Unique Picks, Wind Energy. Titles are editorial ("WON'T YOU BE MY NEIGHBOR", "PASSING THE BATON"). — [ALL case studies](https://www.allcrane.com/resources/case-study)
- Find a Branch is a keyword search with state shortcuts (Alabama, Florida, Georgia, Illinois, Indiana, Louisiana, Michigan, North Carolina, Ohio, Pennsylvania, South Carolina, Tennessee, West Virginia) as `?k=` queries. — [ALL find a branch](https://www.allcrane.com/find-a-branch)
- Rental fleet pages go by type into search results (`/rent/all-equipment-for-rent/search/lattice-crawler-cranes`). — [ALL crane rental](https://www.allcrane.com/rent/all-equipment-for-rent/cranes)

Lampson International (lampsoncrane.com)
- Nav: Company (History, President's Message, Our Team, Industry Connections, Careers), Equipment (Transi-Lift LTL-350/500 to LTL-3000, Conventional Cranes, Millennium, Crawler Transporters, Hydraulic Platforms, Dynamic Compactors, Attachments), Services (10 items incl. Engineering, Heavy Lifting, Heavy Transportation, Marine, Steel Mat Rental, Load Testing), Projects, News, Contact; phone and email in header; LinkedIn only. — [lampsoncrane.com](https://www.lampsoncrane.com/)
- Homepage "Latest Projects" has filter tabs by service/equipment (All, Custom Rigging, Engineering, Heavy Lifting, Heavy Transportation, Self Propelled Trailer, Transi-Lift) over 12 projects across US and Australia (Plant Vogtle, Snowy 2.0, Loy Yang). — [lampsoncrane.com](https://www.lampsoncrane.com/)
- News is current (posts dated 21, 22 and 23 September 2026, e.g. "The Transi-Lift LTL-3000 heads to Japan"), but the footer still reads "Copyright 2020" and homepage service cards use URLs that differ from the nav's service URLs. No quote CTA; "Contact Us" only. — [lampsoncrane.com](https://www.lampsoncrane.com/)

### Inferences
- The US pattern is "branch network + rental funnel": phone numbers by intent (Bigge), crane-type cards with capacity ranges (Maxim), Rent/Buy/Parts tabs (ALL), branch-scoped quote (Barnhart). Mammoet competes with these firms on large lifts but should not copy the commodity-rental funnel; the transferable piece is the branch-scoped contact and quote.
- Barnhart's `?Branch=` quote parameter is the most concrete precedent for the client's "connect visitors to local representatives" goal: the location is carried into the form, so sales routing is automatic.
- Project content in the US set is either a long undifferentiated list (Barnhart 155, Maxim ~18) or filtered by one dimension only (ALL by industry, Lampson by service). Nobody filters by location.

### Gaps
- Branch detail pages (Barnhart, Bigge) were not opened, so it is unknown whether they show local projects, local staff or local fleet.
- Quote form fields and length were not inspected for any competitor (forms are often third-party embeds, e.g. Barnhart allows `barnhart.formstack.com` in its consent config).
- Geo-IP behaviour on US sites was not testable from a non-US IP.

---

## Q4. Collett & Sons, Enerpac Heavy Lifting Technology, Liebherr (reference)

### Takeaway
Collett is a UK service-catalogue site with a deep, flat service menu and a single project video; Enerpac could not be inspected beyond its regional homepage; Liebherr is the localization benchmark (40+ country/language variants with matching URLs) and the equipment benchmark (applications-led crane family pages plus a lift-planning tool), though its product listings are JS-rendered.

### Cited Findings
- Collett live site returns 403 to automated fetches; the Wayback snapshot of 2026-05-01 shows nav: Transport (Heavy Transport, General Haulage, Crane Vehicles, Pilot Cars & Permits, Freight Forwarding, Abnormal Loads), Warehousing & Storage, Heavy Lift (Crane Hire & Contract Lift, Engineering & Project Management, Jacking & Skidding, SPMT), Marine (Shipping Agency, Vessel Chartering, Ports & Stevedores), Consulting (Swept Path Analysis, Test Drives, Traffic Management Plans, Route Access Surveys, Visual Route Inspections, Topographical Surveys), Compliance, News, About Us, Sectors, Careers, Contact Us. — [Collett via Wayback, May 2026](https://web.archive.org/web/20260501015635/https://www.collett.co.uk/)
- Collett homepage: H1 "Welcome to Collett Transport Group", service blocks, "Check Out Our Latest Project Video" (YouTube embed), five social follow links (LinkedIn, Facebook, X, Instagram, YouTube). No case-study section in the nav; project stories appear in trade press rather than on site. — [Collett via Wayback](https://web.archive.org/web/20260501015635/https://www.collett.co.uk/); [Heavy Lift & Project Forwarding articles](https://www.heavyliftpfi.com/collett-and-sons/85.tag?page=1)
- Enerpac: `enerpac.com/en-us/` loads with title "Enerpac | North America | POWERFUL SOLUTIONS. GLOBAL FORCE." (regional site); the heavy-lifting-technology URLs tried returned 403/404. — [enerpac.com/en-us](https://www.enerpac.com/en-us/)
- Liebherr publishes 40+ `hreflang` variants of the group start page (e.g. `en-us`, `en-ca`, `en-gb`, `de-at`, `ja-jp`, `ko-kr`, `pl-pl`, `es-co`, `fr-be`, `ru-kz`), and the Mobile and Crawler Cranes section has 20+ matching country variants including `en-ca` and `en-us`. — [Liebherr group](https://www.liebherr.com/en-int/group/start-page-3935069); [Liebherr mobile and crawler cranes](https://www.liebherr.com/en-int/mobile-and-crawler-cranes/mobile-and-crawler-cranes-5387629)
- Liebherr crane section: families by type (LTM, LTC, LTF, LRT, LG, MK; LR, LR battery-powered, LTR), special-mission cranes (military, fire brigade), zero-emission story, News, Used cranes, Contact; crawler page organised by Applications (Civil construction, Industrial, Petrochemical and power plants, Wind energy, Port and floating, Deep foundation), Safety, Technology, "Crane Planner 2.0", Featured products, Contact us. — [Liebherr crawler cranes](https://www.liebherr.com/en-int/mobile-and-crawler-cranes/crawler-cranes/lr-crawler-cranes/lr-information-5387336)

### Inferences
- Liebherr shows that country variants can carry the same IA with local content and contacts; it is the right reference for how mammoet.com could do `/en-ca/` style local editions rather than the current `en`/`de` split.
- Liebherr's "Applications" framing on equipment pages (what the crane is used for) maps well onto Mammoet's sector > application model; equipment pages could link to the applications and cases where that machine was used.
- Enerpac's heavy-lifting arm is a component supplier (gantries, jack-ups, skidding) more than a service competitor; low priority for the IA benchmark.

### Gaps
- Enerpac HLT navigation, project pages and dealer locator could not be observed (403). Trade-press project examples found were 2016-2018 and are not evidence of the current site ([Cranesy](https://www.cranesy.com/enerpac-demonstrates-latest-industrial-lifting-developments/)).
- Liebherr product detail pages (data sheets, load charts, filters) are JS-rendered and were not inspected; Crane Planner 2.0's functionality was not verified beyond its label.
- Collett's live (October 2026) site could not be fetched; notes rely on the May 2026 snapshot.

---

## Q5. Cross-competitor pattern table

### Takeaway
Every competitor organises around services and equipment; only Sarens and Mammoet expose a full global office network; nobody connects geography to projects; filtering of projects is one-dimensional at best.

### Cited Findings

| Competitor | Navigation model | Localization | Project filtering | Homepage dynamism | Conversion path | Equipment catalog | Notable idea |
|---|---|---|---|---|---|---|---|
| Sarens ([site](https://www.sarens.com/)) | About / Services / Markets / Equipment / Jobs / Shop / Contact; Markets are anchors on one page | 59 country contact pages; geo-IP swaps header phone/email (observed for UA); English only | Month and year only | High: news several times a month (latest 05/10/2026), 3 projects, brand films, MP4 loops, 6 social channels | Country contact page with form + email; no quote CTA | Category pages + one "Equipment Data" page | IP-based local contact in header |
| Bigge ([site](https://www.bigge.com/)) | Thin header; task IA in footer (Rent by Location / by Type, Load Charts, Sales) | 20+ US branches grouped by region; no language | None observed; 3 "Bigge in Action" stories + 21 industry pages | Low: no dated news on homepage | Three intent-specific phone numbers | Load charts hub, crane information library, sales inventory | "Rent a crane by location" as a first-class path |
| Maxim ([site](https://www.maximcrane.com/)) | Rent / For Sale / Load Charts / Services / Industries / About / Locations / Careers | 50+ US locations map; no language | None observed (~18 case studies) | Medium: shop, used inventory, testimonials | "Get a Quote" everywhere (two URLs), 877-MAX-LIFT | Crane-type cards with capacity range; load charts by category | Careers split by audience incl. veterans |
| Barnhart ([site](https://www.barnhartcrane.com/)) | Lift / Transport / Industries / Locations / Videos / Contact | 71 branch pages; Canada handed off to ncsg.com | None observed; 155 alphabetical jobs | Medium: featured video library | Branch card: page + directions + quote pre-filled with branch | Filterable by category and sub-category | `?Branch=` pre-filled quote per location |
| ALL ([site](https://www.allcrane.com/)) | Rent / Buy / Parts / Find a Branch / Company / Resources | Branch search by state; no language | By industry (12 values) | Medium: video case study, seasonal magazine, newsletter | "Get a Quote" in Rent and Buy; US phone | Rent and Buy searches by crane type; load charts and product guides | Rent / Buy / Parts intent chooser on homepage |
| Lampson ([site](https://www.lampsoncrane.com/)) | Company / Equipment / Services / Projects / News / Contact | Single HQ; no language | Tabs by service/equipment (7) | Medium: news dated Sept 2026; stale footer | Contact page and phone only | Model pages for Transi-Lift range | Proprietary crane range as hero product |
| Deep South ([site](https://deepsouthcrane.com/)) | Capabilities / Equipment / Projects / Company / Careers / Contact | English + Spanish versions | Not inspected | Not inspected | Contact; brochure and equipment PDFs | Equipment by type + downloadable 2026 list | Bilingual site in the US market |
| Collett ([May 2026 snapshot](https://web.archive.org/web/20260501015635/https://www.collett.co.uk/)) | Deep service menu (Transport, Storage, Heavy Lift, Marine, Consulting) | UK only | No case-study section | Low: one project video embed | Contact Us | Service pages, no catalog | Consulting services (swept path, route surveys) as products |
| Fagioli ([redirect](https://www.fagioli.com/)) | Absorbed into CEVA Logistics site | n/a | n/a | n/a | n/a | n/a | Brand disappeared into a logistics portal |
| Enerpac HLT ([site](https://www.enerpac.com/en-us/)) | Regional product site (North America variant) | Regional sites | Not observable | Not observable | Not observable | Not observable | n/a |
| Liebherr, OEM reference ([site](https://www.liebherr.com/en-int/mobile-and-crawler-cranes/mobile-and-crawler-cranes-5387629)) | Product families by crane type; applications on family pages | 40+ country/language editions with parallel URLs | n/a (news, not projects) | Medium: news stream on section page | Contact, used cranes | Families, applications, Crane Planner 2.0 | Country editions with identical IA |
| Mammoet today, baseline ([site](https://www.mammoet.com/)) | Sector > application, Core services, Case studies, Equipment, Resources | `en` and `de` only | Not inspected in this pass | Not inspected in this pass | Not inspected in this pass | Equipment section | Sector picker with 3 applications each |

### Inferences
- Patterns: (1) services and equipment are the backbone everywhere; (2) "markets/industries" exist but are thin (Sarens anchors, Maxim 3 items, Barnhart one page); (3) locations are lists of addresses, not content hubs; (4) projects are a chronological or alphabetical dump; (5) careers are usually off-domain (Sarens, Barnhart, Mammoet).
- Differences: US firms optimise for the transaction (phone, quote, rental type); Sarens optimises for brand and reach (videos, 59 countries, social); Liebherr optimises for localization at scale.

### Gaps
- Social-to-site landing pages (campaign pages, UTM-tagged landers) were not visible for any competitor apart from Maxim's UTM-tagged marketplace link; no competitor landing pages were found to benchmark the "seamless transition from social media" goal.

---

## Q6. Opportunities for Mammoet (gaps no competitor fills well)

### Takeaway
The open space is the intersection of geography and proof: nobody lets a visitor see "projects near me, by my industry, with the person who ran them", and nobody gives a social-media visitor a project-specific landing that continues the story.

### Cited Findings
- No competitor filters projects by country or region; the best filters are Sarens by month/year, ALL by industry, Lampson by service. — [Sarens projects](https://www.sarens.com/about/projects.htm); [ALL case studies](https://www.allcrane.com/resources/case-study); [Lampson](https://www.lampsoncrane.com/)
- Sarens' country pages and Barnhart's branch list carry contact data only; Barnhart routes Canada to another domain. — [Sarens Canada](https://www.sarens.com/contact/canada.htm); [Barnhart locations](https://www.barnhartcrane.com/locations/)
- Geo-IP is used by Sarens only for the header contact. — [sarens.com](https://www.sarens.com/)
- Barnhart's branch-scoped quote is the only routing of a lead to a location. — [Barnhart locations](https://www.barnhartcrane.com/locations/)
- Only Liebherr runs country editions; among service providers, only Deep South offers a second language. — [Liebherr](https://www.liebherr.com/en-int/group/start-page-3935069); [Deep South](https://deepsouthcrane.com/)

### Inferences
1. Location-aware project feed: default the homepage and case-study list to the visitor's country or region (geo-IP, editable), then global highlights. No competitor does this; Sarens has the content volume but not the facet.
2. Multi-facet project index: filter by region, sector, application, service and equipment at once, using Mammoet's existing sector > application taxonomy as the spine. Best competitor offers one facet.
3. Country pages as hubs, not contact cards: local projects, named local representatives, local fleet/yard, local news, local jobs on one page. Sarens (contact card) and Barnhart (address card) set a low bar.
4. Lead routing by location, Barnhart-style but global: carry country/branch into the enquiry so it reaches the right local office without a "select your region" step.
5. Project pages that work as social landing pages: one spectacular project per URL, video-first, short copy, a "similar projects near you" rail and a local contact. Sarens has the video and social reach but sends traffic to generic news posts; nobody has designed for the social arrival.
6. Equipment linked to proof: each equipment page shows the projects it was used on (Liebherr's applications framing, Barnhart's category filter), instead of spec pages that dead-end.
7. Freshness signals with less copy: Sarens and Lampson show dated posts weekly; Mammoet can show a dated, filterable project/news stream instead of long static pages, matching the "fewer pages, less copy, dynamic" brief.
8. Language beyond EN/DE where the market needs it (e.g. French for Canada, Spanish for the Americas), following Liebherr's parallel-URL model; no heavy-lift service competitor except Deep South (Spanish) does this.
9. Keep careers on-domain or at least visually continuous; most competitors break the experience by sending candidates to a separate jobs portal (Sarens, Barnhart, Mammoet today). Maxim's audience-split careers pages are the model to borrow.

### Gaps
- Opportunities 1 to 5 assume Mammoet has project metadata (country, sector, equipment) for its case-study archive; this was not checked.
- Competitor analytics, traffic sources and social referral volumes are not public and were not estimated.
