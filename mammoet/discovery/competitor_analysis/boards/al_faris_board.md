# 10. Al Faris - competitor board

Source: `sites/al_faris.md` (desk review 20 Oct 2026, from a Ukrainian IP, logged out, JavaScript site read in the built-in browser, sitemap read with curl). Template: `_board_template.md`. Client's words: none. Listed by name only, as item 2 under "Regional competitors".

## 1. Value proposition

| Question | Stickies |
|---|---|
| Who is the site for? | Crane rental, heavy transport and temporary power customers in the UAE and Saudi Arabia. One site in English, with an Arabic toggle. ([home](https://www.alfarisgroup.com/)) |
| | Also job seekers: Career is inside the site, with 14 career URLs in the sitemap. ([sitemap](https://www.alfarisgroup.com/sitemap.xml)) |
| What problem or job does it solve? | Four services: Heavy Lifting, Heavy Transport, Alternative Lifting Methods and Energy Solutions (temporary power). |
| What value does a crane rental customer get? | Model cards with capacity, boom and jib length, a brochure PDF, product search and a filter. Toll-free "800 cranes" in the footer of every page. ([all terrain](https://www.alfarisgroup.com/equipment/cranes/all-terrain-cranes)) |
| What value does a project customer get? | 20 project cards inside the sector pages, each with scope, challenges and solution. No country field, and the cards have no URL of their own. ([sectors](https://www.alfarisgroup.com/sectors)) |
| What is its main competitive advantage, as the site tells it? | Fleet size: "the largest fleet of heavy equipment in the Middle East". Family-owned, "Since 1992". ([About](https://www.alfarisgroup.com/about)) |
| What does it try to do better than the alternatives? | Local rental reach: page titles target searches like "Crane Rental Company in Dubai, UAE & Saudi Arabia", with SEO pages per equipment type. **So what:** in the Gulf, Mammoet competes with a site built to win rental searches. |

## 2. User jobs and needs

| User type | Job | How the site handles it | Support |
|---|---|---|---|
| Crane rental customer | 1. Find the right crane near me | Equipment 3 levels deep: category, type, model. Capacity range per type. "Service Coverage Areas" paragraph on the crane page. | well supported |
| | 2. Check specs and availability | Specs per model and brochure PDFs. Data errors: "DEMAG AC-150 Capacity: 50 TON"; "DEMAG AC 100-4" has no capacity. No availability. | poorly supported (specs yes, data errors, no availability) |
| | 3. Ask for a quote from the local branch | Contact form 1 click away, with a "Select the region" field (UAE, KSA). No service or equipment field. Routing not tested. | well supported |
| Project manager | 1. Find proof of a similar project in my region | Sector is the only facet. Only some titles name a country. Cards open as modals with no URL. | poorly supported |
| | 2. Understand the services and engineering | Four Expertise pages and six Sector pages. | well supported |
| | 3. Reach the right person | Region emails and toll-free numbers in every footer. Office phones on Contact. No named people anywhere. | poorly supported |
| Used equipment buyer | 1. Find a unit with specs | No used equipment section found. | not supported |
| | 2. Ask for a price or tech sheet | | not supported |
| Investor | 1. Find results, reports, governance | None. The company says it is family-owned. | not supported |

## 3. Experience / user journey

| Stage | Stickies | Screenshots to take |
|---|---|---|
| Arrive | Hero plays 2 MP4 videos. Homepage runs "What We Do" (4 services) before "Our Sectors", and shows a project. | Home, first screen ([home](https://www.alfarisgroup.com/)) |
| | No location-aware suggestion seen from Ukraine. Not known what UAE or KSA visitors see. | Same from a UAE / KSA IP |
| Orient | Services first: Expertise and Equipment come before Projects and Sectors in the menu. No "what do you need" entry point. | Menu open on Expertise, Equipment and Sectors |
| | "View Projects" on the Projects page sends you to /sectors. Projects is a sales page; the projects sit under Sectors. | [Projects](https://www.alfarisgroup.com/projects), with the button |
| Local relevance | Arabic is a client-side toggle: same URL, `lang` stays "en", no `dir="rtl"`, punctuation on the wrong side, "المشاريع" twice and no Sectors label. 0 Arabic URLs in the sitemap. **So what:** a real Arabic edition with its own URLs is an easy lead in the Gulf. | Home in English and in Arabic, side by side |
| | No country pages. Footer lists Dubai, AUH and KSA emails and vanity toll-free numbers on every page. | Footer of [home](https://www.alfarisgroup.com/) |
| Proof | 20 project cards: Oil & Gas 5, Infrastructure 4, Power 5, Shipping 3, Marine 3, Renewable 0. Sector is the only facet. Sitemap has 1 project URL. | A sector page with cards ([oil & gas](https://www.alfarisgroup.com/sectors/oil-gas-and-petrochemical)); [Renewable Energy](https://www.alfarisgroup.com/sectors) with 0 |
| | Project modal: "PROJECT SCOPE", "CHALLENGES FACED", "SOLUTION PROVIDED". Shows a broken field "Employees: 0 / Progress: 100%". No URL, so back button and sharing do not work. | Turret Buoy modal on [oil & gas](https://www.alfarisgroup.com/sectors/oil-gas-and-petrochemical) |
| Equipment | Strongest part of the site. Model cards with specs, brochure PDF, product search, filter, pagination ("Showing 1 to 8 of 10"). No links to projects. **So what:** the Gulf bar for equipment is specs plus PDFs; Mammoet wins with clean data and project links. | [Cranes](https://www.alfarisgroup.com/equipment/cranes); [All Terrain](https://www.alfarisgroup.com/equipment/cranes/all-terrain-cranes), incl. the AC-150 card |
| Contact and enquiry | Form: name, phone (+971 default), region (UAE / KSA), email, message. Phones also in every footer (0 clicks). | [Contact form](https://www.alfarisgroup.com/contact-us) (do not submit) |
| | Contact page lists UAE, Abu Dhabi and KSA offices with phones, and map and direction links for Dubai and Jubail. No map of all locations. | [Contact](https://www.alfarisgroup.com/contact-us), office block |
| After enquiry | Not checked (form not submitted, on purpose). | |
| Search and AI | No site-wide search. Product search only inside equipment type pages. | |

## 4. Features and relevance for Mammoet

| Feature | Relevance for Mammoet |
|---|---|
| Local phone and email per region in the footer of every page | Local contact visible everywhere. Adapt: show the visitor's nearest office, not a list. |
| Region field in the contact form | Simple way to route a lead. Adopt. |
| Equipment model cards with specs, brochure PDF, search and filter | Good base. Adapt: add project links and check spec data. |
| Fixed project story structure: scope, challenge, solution | Easy to scan, works as a template. Adopt. |
| Vanity toll-free numbers ("800 cranes", "9200 crane") | Memorable rental entry point. Reference for local rental markets. |
| Projects as modals with no URL, filed under sectors only | Avoid. Cannot be shared, indexed or filtered by country or service. |
| Arabic toggle with no Arabic URLs and no `dir="rtl"` | Avoid. Arabic is invisible to search engines and breaks layout details. |

## 5. Visual quality and design

Not filled yet: needs Sasha's screenshots. The desk review read the rendered DOM on desktop only.

| Criterion | Stickies |
|---|---|
| Visual hierarchy | not checked |
| Typography | Arabic headline punctuation sits on the wrong side (no RTL direction set). Rest not checked. |
| Content design | Project stories follow a fixed scope, challenge, solution structure. Insights lists 38 items with no dates. |
| Brand expression | "Mind Body Machine" safety philosophy on home and About. Rest not checked. |
| UI consistency | Arabic nav shows "المشاريع" twice and drops the Sectors label. Rest not checked. |
| Interaction details | Project cards open modals with no URL. About stat counters rendered "0+" in a background tab. |
| Motion and micro-interactions | Two MP4 videos in the homepage hero. |
| Overall perceived quality | Broken template field in modals, spec data errors and a stale sitemap undercut the "largest fleet" message. |

## 6. Questions after the analysis

| Question | Stickies |
|---|---|
| What does everyone already have, without which Mammoet would not be competitive? | Services before sectors. A contact form 1 click from home. Local phone numbers visible on every page. |
| What does this competitor do especially well? | Equipment pages with specs, PDFs, search and filter. Region emails and toll-free numbers in every footer. A region field in the form. A fixed project story structure. |
| What does the market solve poorly? | Projects with their own URLs and a country filter. Real Arabic. Named local people. Clean spec data. |
| Where can Mammoet create a better experience? | A real Arabic edition with its own URLs and RTL layout, plus shareable project pages filtered by country, linked to the equipment used and to a named local contact in the UAE or KSA. |

Open questions: About stat counter values (fleet size, staff); Arabic beyond the homepage; mobile and visual quality; whether the region field routes leads; what UAE or KSA visitors see on arrival.
