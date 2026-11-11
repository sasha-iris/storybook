# Al Faris: site card

- URL: https://www.alfarisgroup.com/
- Tier: regional competitor (client list, 20 Oct 2026)
- Client's own words about it (from `client_docs/Competitors, inspirational websites (1).pdf`): none. Listed by name only, as item 2 under "Regional competitors".
- Checked on: 2026-10-20, from Ukraine (request IP geolocates to UA), logged out. JavaScript site, read in the built-in browser; sitemap read with curl.
- Reviewer: desk review (agent), spot-checked by: 

## Snapshot

Family-owned heavy lifting, heavy transport and temporary power ("Energy Solutions") company, "Since 1992", based in Dubai Industrial City with offices in Abu Dhabi and Jubail (KSA) ([About](https://www.alfarisgroup.com/about), [Contact](https://www.alfarisgroup.com/contact-us)). It claims "the largest fleet of heavy equipment in the Middle East" ([home](https://www.alfarisgroup.com/)). The site is a rental and lead site for the UAE and Saudi Arabia, with SEO pages per equipment type.

## Top navigation (written out exactly as on the live site)

ABOUT AL FARIS | EXPERTISE (dropdown) | EQUIPMENT (dropdown) | PROJECTS | SECTORS (dropdown) | TALK TO US (dropdown) | ENG / عربي (toggle switch)

- Expertise: Heavy Lifting, Heavy Transport, Alternative Lifting Methods, Energy Solutions
- Equipment: Cranes, Trailers, Other Lifting Equipment, Jacking & Skidding Equipment, Energy Equipment, Other Equipment
- Sectors: Oil, Gas, and Petrochemical; Infrastructure & Construction; Power Generation; Shipping & Logistics; Marine / Offshore; Renewable Energy
- Footer "SITE MAP": Insights, News & Press Release, Career

Source: link list read from the rendered DOM of https://www.alfarisgroup.com/.

## Scores (0 absent, 1 basic, 2 good, 3 best in class)

Every row needs evidence: a URL and what was seen there. No evidence = "not checked", never a guess.

| # | Dimension | Score | Evidence (URL + what is there) |
|---|---|---|---|
| D1 | IA and navigation: organising axis (services / sectors / audiences), depth | 2 | Services first: Expertise and Equipment come before Projects and Sectors in the nav, and the homepage runs "What We Do" (4 services) before "Our Sectors" ([home](https://www.alfarisgroup.com/)). Equipment is 3 levels deep: category, type, model ([cranes](https://www.alfarisgroup.com/equipment/cranes), [all terrain](https://www.alfarisgroup.com/equipment/cranes/all-terrain-cranes)). Weak spot: the "View Projects" button on [Projects](https://www.alfarisgroup.com/projects) sends you to /sectors, so "Projects" is a sales page and the projects sit under Sectors. |
| D3 | Localisation: languages, country sites, selector, per-locale URLs | 1 | English plus Arabic, switched by a client-side toggle. The URL stays the same, `<html lang>` stays "en" and `dir` is empty after switching. The layout moves to the right, but the punctuation in the Arabic headline sits on the wrong side, which suggests there is no real RTL direction set. The Arabic nav shows "المشاريع" (Projects) twice, and the Sectors label is missing. The [sitemap](https://www.alfarisgroup.com/sitemap.xml) has 132 URLs and 0 Arabic URLs, so search engines cannot find the Arabic version. No country sites. |
| D4 | Geo-relevant content: country pages with local projects, people | 1 | No country pages. Project cards do not show a location field. Only some titles name a country, for example "TEMPORARY POWER SOLUTION FOR UTILITY OPERATIONS – SAUDI ARABIA" ([power generation](https://www.alfarisgroup.com/sectors/power-generation)). The crane page has a "Service Coverage Areas" paragraph (Dubai, Abu Dhabi, all emirates, Saudi Arabia) ([cranes](https://www.alfarisgroup.com/equipment/cranes)). |
| D5 | Local rep routing: clicks from home to a named local contact; form routing | 2 | The footer on every page has separate emails for Dubai, AUH and KSA, plus vanity toll-free numbers: "800 cranes", "800 ALFARIS" for the energy division, "9200 crane" for KSA ([home](https://www.alfarisgroup.com/)). The contact form has a "Select the region" field with UAE and KSA. The page lists UAE, Abu Dhabi and KSA offices with phone numbers, and has map and direction links for Dubai and Jubail ([Contact](https://www.alfarisgroup.com/contact-us)). No named people anywhere. |
| D6 | Content-first storytelling: video and photo on site, story structure | 2 | The homepage hero plays 2 MP4 videos from api.alfarisgroup.com ([home](https://www.alfarisgroup.com/)). Project cards open a modal with a fixed structure: text, "PROJECT SCOPE", "CHALLENGES FACED", "SOLUTION PROVIDED". The modal also shows a broken template field: "Employees: 0 / Progress: 100%" ([oil & gas](https://www.alfarisgroup.com/sectors/oil-gas-and-petrochemical), Turret Buoy card). |
| D7 | Freshness: latest dated item, items a month | 1 | Latest dated item is 25 Sep 2026 (CMME award). Before that: 14 Sep 2026 (100 new axle lines), then 25 May 2026 ([News](https://www.alfarisgroup.com/news-and-pressrelease), [CMME article](https://www.alfarisgroup.com/insights/al-faris-group-rental-company-of-the-year-cranes-cmme-awards-2026)). That is roughly 3 dated items in 5 months. [Insights](https://www.alfarisgroup.com/insights) lists 38 items with no dates in the list. |
| D8 | Social-to-site: social feeds or posts embedded, links back | 1 | The only social link is LinkedIn (`/company/al-faris-equipment-rentals-l-l-c-/`). No feeds or posts are embedded. Seen in the DOM link list on [home](https://www.alfarisgroup.com/). |
| D10 | Project library: count, facets (sector, service, country, equipment) | 1 | 20 project cards spread over the sector pages: Oil & Gas 5, Infrastructure 4, Power 5, Shipping 3, Marine 3, Renewable 0 ([sectors](https://www.alfarisgroup.com/sectors) and its sub-pages). Sector is the only facet. The cards open as modals with no URL of their own, so they cannot be shared and are not in the sitemap. The sitemap has only 1 project URL (`/projects/rail-bridge-segment-transportation-erection-dubai`). |
| D12 | Equipment presentation: fleet, specs, link to projects, filters | 2 | Category pages show a capacity range per type, for example All Terrain "50 to 1200 tons" ([cranes](https://www.alfarisgroup.com/equipment/cranes)). Type pages list models with capacity, boom length and jib length, a "Download Brochure" PDF, a "Search products..." box, a Filter control and pagination ("Showing 1 to 8 of 10") ([all terrain](https://www.alfarisgroup.com/equipment/cranes/all-terrain-cranes)). Data errors on that page: "DEMAG AC-150 Capacity: 50 TON", and "DEMAG AC 100-4" has no capacity. Equipment pages do not link to projects. |
| D13 | Proof: safety, sustainability, certifications | 2 | The About page lists LEEA associate membership and ISO 45001:2018, ISO 14001:2015 and ISO 9001:2015. It also has the "Mind Body Machine" safety philosophy (also on [home](https://www.alfarisgroup.com/)). Awards appear as news items (CMME 2026, TMS 2025) ([About](https://www.alfarisgroup.com/about)). |
| D15 | Satellite integration: academy, used equipment, careers inside the site or separate | 2 | Careers is inside the site: `/career` plus 14 career URLs in the [sitemap](https://www.alfarisgroup.com/sitemap.xml). The Energy division is inside the site too (Expertise > Energy Solutions, energy equipment pages). No academy or used-equipment section found. |

## Tasks (clicks from the homepage, desktop)

| Task | Clicks | Path | Notes |
|---|---|---|---|
| T1 Find a recent project in a given country and a local contact | 3, partial | Sectors > a sector page > project card (modal) | You cannot pick a country. You have to scan titles to find one, and only some titles name one. The local contact comes separately, from the footer or Talk to Us. |
| T3 Request a quote or talk to someone about a lift / crane rental | 1 | TALK TO US > [contact form](https://www.alfarisgroup.com/contact-us) | Fields: name, phone (+971 default), region (UAE/KSA), email, message. No field for service or equipment. Phone numbers are also in the footer on every page (0 clicks). |
| T4 See what they did recently | 0 to 1 | Homepage "News & Insights" carousel, or footer "News & Press Release" | The homepage carousel has no dates. The News page shows dates. |

## Client lens (what Mammoet asked for, 19–20 Oct)

- Services first (crane rental, project services) vs sectors first: services first. The nav and homepage put Expertise and Equipment before Sectors, and page titles target rental searches ("Crane Rental Company in Dubai, UAE & Saudi Arabia"). This is close to what Mammoet wants, but projects end up hidden inside sectors.
- "Never let the user get lost" (wayfinding, what-do-you-need entry points): partly. The nav is clear. But "View Projects" goes to Sectors, and project modals have no URL, so the back button and shared links do not work for them. There are no "what do you need" entry points.
- Location-aware suggestion (Kiwa-style banner) or country selector: none seen from a Ukrainian IP. The only region choice is the UAE/KSA field in the contact form.
- Social content on the site: none. LinkedIn link only.
- Equipment page: the strongest part of the site. Model cards with specs, brochure PDFs, search and filter. But there are data errors, and the pages do not link to projects.
- Office map / locations: Contact page has map and direction links for Dubai and Jubail. No map of all locations.
- Site search (AI or guided): no site-wide search. Product search exists only inside equipment type pages.
- Investors / financial info: none. The company says it is family-owned ([About](https://www.alfarisgroup.com/about)).

## Patterns to take (adopt / adapt / avoid)

| Pattern | Where (URL) | Adopt / adapt / avoid | Why, in one line |
|---|---|---|---|
| Local phone and email per region in the footer of every page | https://www.alfarisgroup.com/ | Adapt | Makes the local contact visible everywhere. Mammoet should show the visitor's nearest office here, not a list. |
| Region field in the contact form | https://www.alfarisgroup.com/contact-us | Adopt | Simple way to route the lead to the right office. |
| Equipment model cards with specs and brochure PDF, search and filter | https://www.alfarisgroup.com/equipment/cranes/all-terrain-cranes | Adapt | Good base. Mammoet should add links to projects and check its spec data. |
| Fixed project story structure (scope, challenge, solution) | https://www.alfarisgroup.com/sectors/oil-gas-and-petrochemical | Adopt | Easy to scan, and works as a template. |
| Projects as modals with no URL, filed under sectors only | same | Avoid | Cannot be shared, indexed or filtered by country or service. |
| Language toggle with no Arabic URLs and no `dir="rtl"` | https://www.alfarisgroup.com/ | Avoid | Arabic is invisible to search engines and breaks layout details. |

## What changed since our 8–9 Oct research

- The News page is no longer empty. On 8 Oct we recorded "No press releases available" with only 2018/2019 highlights. It now lists dated items: 25 Sep 2026, 14 Sep 2026, 25 May 2026, plus about 15 older press releases as PDF downloads ([News](https://www.alfarisgroup.com/news-and-pressrelease)).
- We had reported only 1 project. The site now shows 20 project cards inside the sector pages. The sitemap still lists only 1 project URL.
- The homepage now shows a project ("Installation of Columns and Trusses for a 95-Metre..."). The "Failed to fetch" error we saw on 8 Oct was not present today.
- New since our notes: the CMME Awards 2026 "Rental Company of the Year – Cranes" item (25 Sep 2026), and a fleet claim of "more than 350 axle lines ... exceeding 16,000 tonnes" (14 Sep 2026, [News](https://www.alfarisgroup.com/news-and-pressrelease)).
- The sitemap is stale. It still has 132 URLs, the latest lastmod is 2026-08-16, and it lacks the CMME and 100-axle-line articles ([sitemap](https://www.alfarisgroup.com/sitemap.xml)).
- New detail on Arabic: it is a client-side toggle with no Arabic URLs, no `lang`/`dir` change, and a duplicated nav label. Our 8 Oct notes only said "ENG / عربي".
- Unchanged: nav labels, LinkedIn as the only social link, vanity phone numbers.

## Not verified

- The values in the About page stat counters ("Years of Experience", "Equipments in fleet", "Branch Offices", "Workforce"). They rendered as "0+" in our background browser tab even after scrolling. Fleet size and staff count are therefore not checked.
- How Arabic looks across pages beyond the homepage. Whether Arabic content is complete.
- Mobile layout and design quality (no phone-width pass done).
- What the contact form does after submit, and whether the region field really routes leads (not submitted, on purpose).
- LinkedIn follower count today. The 45,680 figure in `research_notes/verification/competitors_social.md` was not re-checked.
- The exact IC100 2026 rank (still image-only, from our earlier notes).
- Whether a Kiwa-style geo banner shows for visitors in the UAE or KSA (we only tested from Ukraine).
