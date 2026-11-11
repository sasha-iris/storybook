# 1. Sarens - competitor board

Source: `sites/sarens.md` (desk review 20 Oct 2026, from a Ukrainian IP, logged out). Template: `_board_template.md`. Client's words: "Our biggest global competitor"; on equipment, "we can do better than Sarens".

## 1. Value proposition

| Question | Stickies |
|---|---|
| Who is the site for? | Industrial clients who need cranes, heavy lift or engineered transport, in about 58 countries. One English corporate site for all of them. ([home](https://www.sarens.com/)) |
| | Also job seekers, used equipment buyers, merch buyers and investors: Jobs, Equipment For Sale and Shop sit in the main menu next to the services. |
| What problem or job does it solve? | Rent a crane or transport, or hand over a whole lift or move as a project. Four service lines: Project Solutions; Equipment Rental & Transport; Wind Transport, Crane & Installation; Industrial Services & Construction. ([services](https://www.sarens.com/services.htm)) |
| What value does a crane rental customer get? | A rental form right on the service page (2 clicks from home). No local branch choice in the form. ([rental](https://www.sarens.com/services/equipment-rental-transport.htm)) |
| What value does a project customer get? | Volume of activity: 79 news items in 2026, 195 project matches for one keyword in search. Proof exists, but it is hard to find by country or sector. ([news](https://www.sarens.com/about/news.htm)) |
| What is its main competitive advantage, as the site tells it? | Scale and presence: 58 countries on the homepage, a large fleet with datasheets, steady news. Tagline "Nothing too heavy, nothing too high". |
| What does it try to do better than the alternatives? | Local first by IP: from Ukraine the homepage opens a full "Sarens in Ukraine" panel with local fleet, 13 local projects and a named director. **So what:** this is the client's own "local first" idea, already live at their main rival. |

## 2. User jobs and needs

| User type | Job | How the site handles it | Support |
|---|---|---|---|
| Crane rental customer | 1. Find the right crane near me | Equipment by 20 categories, prose pages, datasheets in a separate area. No filter by capacity or location. | poorly supported |
| | 2. Check specs and availability | 114 PDF datasheets for lattice boom cranes alone, in 6 capacity bands. No specs on the page, no availability. | poorly supported |
| | 3. Ask for a quote from the local branch | Rental form with 7 required fields. Routing not visible; "nearest office" link goes to the generic contact page. | poorly supported |
| Project manager | 1. Find proof of a similar project in my region | Project filter is month and year only. No country, sector or service facet. Listing shows 30 of a much larger library. | not supported |
| | 2. Understand the services and engineering | Four service pages; Markets is one page with 9 anchors. | well supported |
| | 3. Reach the right person | Ukraine: named director in the geo panel (0 clicks). Netherlands: depots and team mailboxes, no named person (1 click). | poorly supported (well for Ukraine) |
| Used equipment buyer | 1. Find a unit with specs | Equipment For Sale on-domain, 6 categories. | not checked in depth |
| | 2. Ask for a price or tech sheet | | not checked |
| Investor | 1. Find results, reports, governance | Financial information, annual reports 2014 to 2025, debt instruments, IR contact. | well supported |

## 3. Experience / user journey

| Stage | Stickies | Screenshots to take |
|---|---|---|
| Arrive | From Ukraine: full-screen local panel on load, with an EN / UK toggle and a badge to reopen it. Strong local answer, but it takes over the whole page. | Home, first screen, with and without the panel |
| | Not known what visitors from NL or Canada see. | Same from NL / Canada IP |
| Orient | Services come before Markets in the menu. Markets is one anchored page, not sector pages. So: services first. | Menu open on Services and Markets |
| | No "what do you need" entry point. Jobs, Shop and Equipment For Sale in the main menu dilute the core services. | |
| Local relevance | Country list of 58 on the homepage, country pages with depots and mailboxes. Country pages have no local projects or news. | Netherlands country page |
| | No hreflang, `lang="es"` on English pages. One language on sarens.com; Ukraine links out to sarens.com.ua. | |
| Proof | Projects filter by month and year only, cards without dates, 30 items listed. Project pages show a PHP error with a server path. | Projects listing; a project page with the error |
| | Videos are links to YouTube, not on the page. | |
| Equipment | Grey icon grid of 20 categories, prose category pages, PDFs. No photos in the HTML, no specs on the page, no filters, no link to projects or a quote. **So what:** the client's own benchmark is easy to beat. | Equipment page; one category page; datasheet area |
| Contact and enquiry | Rental form on the service page, 7 required fields. General contact form asks for address and ZIP. Routing not visible. | Rental form, contact form (do not submit) |
| After enquiry | Not checked (no form submitted). | |
| Search and AI | Keyword search only, results grouped by type with counts. "crane rental Netherlands" returns 0. Spanish error message on English pages. | Search results for "SPMT" and for a phrase |

## 4. Features and relevance for Mammoet

| Feature | Relevance for Mammoet |
|---|---|
| Geo-IP local panel with local projects and a named lead | Direct answer to "local first". Adapt: link the projects, make it a dismissable suggestion, not a takeover. Geo-IP is a scope flag. |
| Search results grouped by content type, with counts | Pattern for site search. Add phrase tolerance and newest first. |
| Investor section in plain language, all annual reports | Sets the bar for the investors page (not in SOW yet). |
| Datasheet archive by capacity band | Keep the depth, move specs onto the page with photos, filters, project links and a quote button. |
| Satellites linked from the main menu (academy, jobs, shop, equipment for sale) | Reference for how Mammoet's academy and used equipment sites connect to the main site. |

## 5. Visual quality and design

Not filled yet: needs Sasha's screenshots. Only two desktop screenshots were taken in the desk review.

| Criterion | Stickies |
|---|---|
| Visual hierarchy | not checked |
| Typography | not checked |
| Content design | Category pages repeat the full equipment list three times (side list, select box, footer). |
| Brand expression | not checked |
| UI consistency | not checked |
| Interaction details | not checked |
| Motion and micro-interactions | Two self-hosted autoplay video loops on the homepage. |
| Overall perceived quality | Production defects (PHP warning, `lang="es"`, Spanish search message, "2024 ©" footer) undercut a quality message. |

## 6. Questions after the analysis

| Question | Stickies |
|---|---|
| What does everyone already have, without which Mammoet would not be competitive? | Services before sectors in the menu. A rental or quote form within 2 clicks. A country or office list. |
| What does this competitor do especially well? | Local panel by IP with local projects and a named person. Publishing rhythm (79 news items in 2026). A full investor section. |
| What does the market solve poorly? | Finding projects by country or sector. Equipment specs on the page, linked to projects. Dated freshness that visitors can see. |
| Where can Mammoet create a better experience? | Projects near you with your local person, both linked. An equipment page with photos, specs, filters, project links and a quote button. Search that understands "crane rental Netherlands". |

Open questions: what the homepage shows outside Ukraine; how forms are routed; visual and mobile quality; Equipment For Sale depth.
