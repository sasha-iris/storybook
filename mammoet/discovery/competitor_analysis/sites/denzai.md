# DENZAI: site card

- URL: https://www.denzai.group/en/
- Tier: regional competitor (client list, 20 Oct 2026)
- Client's own words about it (from `client_docs/Competitors, inspirational websites (1).pdf`): none. Listed by name only, as item 4 under "Regional competitors".
- Checked on: 2026-10-20, from Ukraine (request IP geolocates to UA), logged out. Server-rendered WordPress HTML, fetched with curl.
- Reviewer: desk review (agent), spot-checked by: 

## Snapshot

Who they are, from their own site:

- DENZAI is a Japanese family-run heavy lifting, heavy transport, wind farm construction and wind O&M group. Holding company: DENZAI K.K., Tokyo, set up in 2015. Its roots go back to Muroran, Hokkaido, in 1972.
- Scale: "1,324 (Consolidated, as of end of June 2026)" employees and capital stock of JPY 3,000,000,000 ([Company Profile](https://www.denzai.group/en/company/about-us/)).
- Offices: the counters on [DENZAI in Numbers](https://www.denzai.group/en/company/number-of-denzai/) are set to 29 offices in Japan, 16 overseas and 14 countries. The countries listed are Japan, Singapore, Taiwan, Bangladesh, Vietnam, South Korea, India, Thailand, Philippines, Saudi Arabia, USA, Ukraine, Indonesia and Poland.
- Fleet claims: "Japan's largest crawler crane (2,500 tons)", introduced in 2024, and a 5,000-ton crane planned "by 2029" ([Engineered Heavy Lifting](https://www.denzai.group/en/business/heavy-lifting/)).
- In the Gulf it has DENZAI Arabia Co. Ltd. in Al Jubail, KSA ([Network](https://www.denzai.group/en/company/offices/)).

The site serves both the Japanese home market and the overseas group.

## Top navigation (written out exactly as on the live site)

JP / EN | About Us | Solutions | Equipment | News | Careers | Inquiry | Connect

- About Us: Company Profile, DENZAI in Numbers, CSR, Brochures, Code of Conduct, Network
- Solutions: Engineered Heavy Lifting, Specialized Heavy Transportation, Wind Farm Construction, Wind Farm O&M, Bridge Construction & Removal, Plant Engineering, Global Projects
- Equipment: Mobile Crane, Crawler Crane, Rough Terrain Crane, SPMT, Multi Modular Trailer, Blade Lifter, Jack-Up System, Concrete Pump
- Connect: X, Instagram, facebook, Youtube, LinkedIn, TikTok

Source: menu in the HTML of https://www.denzai.group/en/.

## Scores (0 absent, 1 basic, 2 good, 3 best in class)

Every row needs evidence: a URL and what was seen there. No evidence = "not checked", never a guess.

| # | Dimension | Score | Evidence (URL + what is there) |
|---|---|---|---|
| D1 | IA and navigation: organising axis (services / sectors / audiences), depth | 2 | Services first. "Solutions" lists 7 service lines and is the first block on the homepage. There is no sector menu ([home](https://www.denzai.group/en/), [Solutions](https://www.denzai.group/en/business/)). Two levels deep. "Global Projects" sits in the services menu as if it were a service ([Global Projects](https://www.denzai.group/en/business/international-project/)). |
| D3 | Localisation: languages, country sites, selector, per-locale URLs | 1 | Japanese at `/` (`lang="ja"`) and English at `/en/`. Both have hreflang tags (ja, en-US). The EN page declares `lang="en_US"`, an underscore form that is not a valid language tag. Only 2 languages for 14 countries: no Arabic, even with an office in Saudi Arabia. Group companies have their own subdomains, for example kawabatajuki.denzai.group/en/ and kashima.denzai.group/en/ ([Network](https://www.denzai.group/en/company/offices/)). |
| D4 | Geo-relevant content: country pages with local projects, people | 1 | No country pages. Country stories appear only as news, for example "DENZAI Bangladesh Ltd. Completes Heavy Lifting and Transportation Works at KAFCO Plant" (2026.10.06) and "DENZAI Philippines Inc. To Supply Equipment for the Tanay Wind Power Project" (2026.07.17) ([News](https://www.denzai.group/en/news/)). Local managing directors are named in news items (Kazakhstan, America). |
| D5 | Local rep routing: clicks from home to a named local contact; form routing | 1 | The [Network](https://www.denzai.group/en/company/offices/) page lists 32 entities (14 in Japan, 18 overseas) with address and phone, on two inline SVG maps (Japan, overseas). Each "Contact" link is a mailto with the entity name pre-filled in the subject. But all overseas entities share one inbox (inquiry.global@denzai.group). The [Inquiry](https://www.denzai.group/en/contact/input/) form has only Name, Company Name, Email and Inquiry, with no country or service field. No named sales contact. |
| D6 | Content-first storytelling: video and photo on site, story structure | 2 | The homepage hero is an image slider plus one YouTube embed, "Our Commitment to Excellence". The Heavy Lifting page has a "Watch" block with 2 YouTube embeds. One long case study, [S-OIL Shaheen](https://www.denzai.group/en/cases/s-oil-shaheen/), has a fact header (Sector, Location, Expertise, Benefits), key numbers ("127 oversized components", "more than 60 major lifts", "153,520 working hours without a single lost-time injury") and a quote from a named MD. |
| D7 | Freshness: latest dated item, items a month | 2 | Latest item is dated 2026.10.19. Six items from 1 to 19 October, five in September. The archive runs to "Page 1 of 12" ([News](https://www.denzai.group/en/news/)). Most items are "Notice" (events, offices, appointments). Fewer are project press releases. |
| D8 | Social-to-site: social feeds or posts embedded, links back | 1 | The "Connect" menu links to 6 channels (X, Instagram, Facebook, YouTube, LinkedIn, TikTok @denzai_crane). Country entities link their own Facebook and Instagram on [Network](https://www.denzai.group/en/company/offices/) (Vietnam, India, Philippines, America). YouTube videos are embedded. No feed or post embeds found. |
| D10 | Project library: count, facets (sector, service, country, equipment) | 1 | The [cases index](https://www.denzai.group/en/cases/) is empty: it shows only the heading "CASES". One case page found, S-OIL Shaheen, linked from Heavy Lifting. Service pages carry "Recent Projects" as text lists, for example 5 on [Heavy Lifting](https://www.denzai.group/en/business/heavy-lifting/) and 3 on [Global Projects](https://www.denzai.group/en/business/international-project/). The case page shows facets, but nothing lets you filter by them. |
| D12 | Equipment presentation: fleet, specs, link to projects, filters | 2 | [Equipment search](https://www.denzai.group/en/equipment/search/?category=Crawler+Crane&manufacturer=&business=) is a fleet table of about 400 rows (402 `<tr>` in the HTML). Each row has Category, Capacity, Model, Manufacturer, owning Company and, for some, a "Product Brochure" PDF. Filters: Category, Manufacturer (29 brands) and Company (18 entities). You can see which unit sits in which country entity, for example DENZAI Arabia owns a Sany SCC2500A 250t crawler. No photos per unit and no links to projects. The static HTML showed all categories even with category=Crawler+Crane in the URL, so the filter probably runs in JavaScript (not tested). |
| D13 | Proof: safety, sustainability, certifications | 2 | [Safety and Health](https://www.denzai.group/en/company/about-us/safety/) states goals and objectives. [Company Profile](https://www.denzai.group/en/company/about-us/) links policy PDFs (safety, environment, human rights, quality) and ISO 9001, 14001 and 45001 certificates for each entity. [CSR](https://www.denzai.group/en/company/csr/) has the Ukraine support program and the DENZAI Environmental Science Museum. |
| D15 | Satellite integration: academy, used equipment, careers inside the site or separate | 2 | Careers is inside the site ([Careers](https://www.denzai.group/en/career/)). Acquired companies keep their own subdomain sites, for example juki, kawabatajuki, kashima, ito, sawada ([Network](https://www.denzai.group/en/company/offices/)). No academy or used-equipment section found. |

## Tasks (clicks from the homepage, desktop)

| Task | Clicks | Path | Notes |
|---|---|---|---|
| T1 Find a recent project in a given country and a local contact | 2 to 3, partial | News, then scan titles; About Us > Network for the office | News filters only by category (Notice, Press Release), not by country. Network gives the address and phone of the country entity, but the email goes to the shared global inbox. |
| T3 Request a quote or talk to someone about a lift / crane rental | 1 | Inquiry (top nav) > [form](https://www.denzai.group/en/contact/input/) | 4 fields, no routing. |
| T4 See what they did recently | 0 | Homepage "News" block with the 5 latest dated items | Dates are shown (2026.10.19 down to 2026.10.02). |

## Client lens (what Mammoet asked for, 19–20 Oct)

- Services first (crane rental, project services) vs sectors first: services first. Solutions and Equipment are top-level menus, and there are no sector pages. Wind (construction and O&M) gets its own service lines.
- "Never let the user get lost" (wayfinding, what-do-you-need entry points): the menu is clear and shallow. Dead ends: the empty /en/cases/ index, and project names that are plain text with no link (except S-OIL).
- Location-aware suggestion (Kiwa-style banner) or country selector: none seen from Ukraine. The JP/EN switch is a language choice, not a location choice.
- Social content on the site: links to 6 channels and YouTube embeds. No feeds. Not the Audi F1 model.
- Equipment page: the most useful one in this set for Mammoet's brief. It is a searchable fleet database with manufacturer and owning-company filters and PDF brochures. It is a data table, though, not the visual page the client asked for.
- Office map / locations: the Network page has two SVG maps (Japan, overseas) next to a full entity list with addresses, phones and Google Maps links. This comes closest to the ABB reference of the three sites.
- Site search (AI or guided): no site-wide search found in the HTML. Equipment has its own search.
- Investors / financial info: no investor page. The Company Profile states capital stock and consolidated headcount. The group calls itself family-run.

## Patterns to take (adopt / adapt / avoid)

| Pattern | Where (URL) | Adopt / adapt / avoid | Why, in one line |
|---|---|---|---|
| Fleet database with filters by type, manufacturer and owning entity, plus brochure PDFs | https://www.denzai.group/en/equipment/search/ | Adapt | Shows depth of fleet and where it sits. Mammoet should make it visual and link units to projects. |
| Case study header with Sector, Location, Expertise, Benefits | https://www.denzai.group/en/cases/s-oil-shaheen/ | Adopt | These are the facets a project library needs. |
| Network page: maps plus a full entity list with phone and maps link | https://www.denzai.group/en/company/offices/ | Adapt | Good start toward an ABB-style map. Mammoet should route to a named local contact, not a shared inbox. |
| Dated news on the homepage, about one item a week | https://www.denzai.group/en/ | Adopt | Shows the company is active at a glance. |
| Empty cases index; project names as plain text with no link | https://www.denzai.group/en/cases/ | Avoid | Dead ends break the "never get lost" rule. |
| Mailto "Contact" links that all go to one global inbox | https://www.denzai.group/en/company/offices/ | Avoid | Looks local but is not. |

## What changed since our 8–9 Oct research

- DENZAI is new to our research. Our only earlier mention is the May 2025 strategic partnership with Fagioli (Heavy Lift PFI, in `research_notes/Mammoet discovery research/company_and_market.md`).
- New from their own site today: the Saudi entity (DENZAI Arabia, Al Jubail), equipment that entity owns, and a 2,500 t crawler crane.
- New from the news list: two new entities, DENZAI Central Asia and DENZAI Kazakhstan, announced 2026.10.01 ([News](https://www.denzai.group/en/news/)). The "Countries with DENZAI Offices" list (14) does not yet include Kazakhstan, but the Network page does.

## Not verified

- The Fagioli partnership: not found on DENZAI's own site in this pass. Only page 1 of 12 of the news archive was read.
- Whether the equipment filters work (they seem to run in JavaScript, which we did not run). The exact unit count: 402 table rows, possibly including header rows.
- Whether the Network SVG maps are clickable (the page has anchor links #anc01 to #anc31, but no interaction was tested).
- Inconsistent claims: "Japan's largest crawler crane (2,500 tons)" on [Heavy Lifting](https://www.denzai.group/en/business/heavy-lifting/) and "one of Japan's largest crawler cranes (2,500 ton)" on [Solutions](https://www.denzai.group/en/business/). We could not confirm which is right.
- Social channel follower counts and posting rate (not checked).
- The Japanese site's content beyond the menu (it appears to mirror the English menu). Whether it has more projects or investor content.
- Mobile layout and design quality, including hero motion.
- Whether a geo banner shows for visitors in Japan or the Gulf.
