# 8. DENZAI - competitor board

Source: `sites/denzai.md` (desk review 20 Oct 2026, from a Ukrainian IP, logged out, HTML fetched with curl). Template: `_board_template.md`. Client's words: none. Listed by name only, as item 4 under "Regional competitors".

## 1. Value proposition

| Question | Stickies |
|---|---|
| Who is the site for? | Industrial clients in Japan and in the overseas group: 14 countries listed, from Singapore to Saudi Arabia, USA, Ukraine and Poland. One site in Japanese at `/` and English at `/en/`. ([DENZAI in Numbers](https://www.denzai.group/en/company/number-of-denzai/)) |
| | Also job seekers: Careers sits in the main menu, inside the site. ([Careers](https://www.denzai.group/en/career/)) |
| What problem or job does it solve? | Heavy lifting, heavy transport, wind farm construction and wind O&M. Seven service lines under Solutions, including bridge works and plant engineering. ([Solutions](https://www.denzai.group/en/business/)) |
| What value does a crane rental customer get? | A fleet table of about 400 units with capacity, model, manufacturer and owning company, plus some brochure PDFs. You can see which unit sits in which country. ([Equipment search](https://www.denzai.group/en/equipment/search/?category=Crawler+Crane&manufacturer=&business=)) |
| | The Inquiry form is 1 click from home, but has only 4 fields and no country or service field. ([Inquiry](https://www.denzai.group/en/contact/input/)) |
| What value does a project customer get? | One full case study with a fact header and hard numbers, and short "Recent Projects" text lists on service pages. The cases index is empty. ([S-OIL Shaheen](https://www.denzai.group/en/cases/s-oil-shaheen/), [cases](https://www.denzai.group/en/cases/)) |
| What is its main competitive advantage, as the site tells it? | Big cranes and a long family history: "Japan's largest crawler crane (2,500 tons)" and a 5,000-ton crane planned "by 2029". Roots back to 1972. ([Engineered Heavy Lifting](https://www.denzai.group/en/business/heavy-lifting/)) |
| What does it try to do better than the alternatives? | Wind: construction and O&M are two separate service lines. **So what:** a regional rival frames wind as a whole lifecycle, not one sector tile. |

## 2. User jobs and needs

| User type | Job | How the site handles it | Support |
|---|---|---|---|
| Crane rental customer | 1. Find the right crane near me | Fleet table with filters by Category, Manufacturer (29) and Company (18 entities). The owning company shows the country. No photos. Filters probably run in JavaScript (not tested). | well supported (for a table) |
| | 2. Check specs and availability | Capacity and model per row, some "Product Brochure" PDFs. No full spec on the page, no availability. | poorly supported |
| | 3. Ask for a quote from the local branch | Inquiry form with Name, Company Name, Email, Inquiry. No routing. Network "Contact" mailtos for all overseas entities go to one inbox. | poorly supported |
| Project manager | 1. Find proof of a similar project in my region | No country pages. Country stories only as news, and news filters by category only. Cases index is empty. | not supported |
| | 2. Understand the services and engineering | Seven service pages, with "Watch" videos and "Recent Projects" lists on Heavy Lifting. | well supported |
| | 3. Reach the right person | Network lists 32 entities with address and phone. No named sales contact. Local MDs are named only in news items. | poorly supported |
| Used equipment buyer | 1. Find a unit with specs | No used equipment section found. | not supported |
| | 2. Ask for a price or tech sheet | | not supported |
| Investor | 1. Find results, reports, governance | No investor page. Company Profile states capital stock (JPY 3,000,000,000) and headcount. The group calls itself family-run. | not supported |

## 3. Experience / user journey

| Stage | Stickies | Screenshots to take |
|---|---|---|
| Arrive | Image slider hero plus one YouTube embed, "Our Commitment to Excellence". No location-aware suggestion seen from Ukraine, even with a Ukraine office. | Home, first screen ([home](https://www.denzai.group/en/)) |
| | Not known what visitors from Japan or the Gulf see. | Same from a JP / KSA IP |
| Orient | Services first: Solutions is the first menu item and the first homepage block. No sector menu. Two levels deep. | Menu open on Solutions and Equipment ([home](https://www.denzai.group/en/)) |
| | "Global Projects" sits in the services menu as if it were a service. No "what do you need" entry point. | [Global Projects](https://www.denzai.group/en/business/international-project/) |
| Local relevance | No country pages. JP / EN is a language switch, not a location choice. Only 2 languages for 14 countries, no Arabic despite the Saudi office. | |
| | Network page: two SVG maps (Japan, overseas) and a full entity list with address, phone and Google Maps link. Closest to the ABB reference in this set. **So what:** the map is the pattern; the shared inbox behind it is the trap. | [Network](https://www.denzai.group/en/company/offices/), both maps and the list |
| | EN page declares `lang="en_US"`, not a valid language tag. Group companies keep their own subdomains. | |
| Proof | Cases index shows only the heading "CASES". Project names on service pages are plain text with no link, except S-OIL. | [cases index](https://www.denzai.group/en/cases/); "Recent Projects" on [Heavy Lifting](https://www.denzai.group/en/business/heavy-lifting/) |
| | S-OIL Shaheen case: fact header (Sector, Location, Expertise, Benefits), key numbers, a quote from a named MD. Facets shown but not filterable. | [S-OIL Shaheen](https://www.denzai.group/en/cases/s-oil-shaheen/), header and numbers |
| | Videos are YouTube embeds on the page: 1 on home, 2 on Heavy Lifting. | |
| Equipment | Fleet table of about 400 rows with category, capacity, model, manufacturer, owning company and some PDFs. No photos, no links to projects, no quote button. **So what:** the depth Mammoet needs, in the shape the client did not ask for. Make it visual and link it to projects. | [Equipment search](https://www.denzai.group/en/equipment/search/?category=Crawler+Crane&manufacturer=&business=), with a filter set |
| Contact and enquiry | Inquiry is a top menu item. 4 fields, no country, service or branch field. | [Inquiry form](https://www.denzai.group/en/contact/input/) (do not submit) |
| | Network "Contact" links are mailtos with the entity name in the subject, but all overseas entities share inquiry.global@denzai.group. Looks local, is not. | Network, one entity's contact link |
| After enquiry | Not checked (no form submitted). | |
| Search and AI | No site-wide search found in the HTML. Equipment has its own search. | |

## 4. Features and relevance for Mammoet

| Feature | Relevance for Mammoet |
|---|---|
| Fleet database filtered by type, manufacturer and owning entity, with brochure PDFs | Shows fleet depth and where each unit sits. Adapt: add photos, specs on the page, project links and a quote button. |
| Case study header: Sector, Location, Expertise, Benefits | These are the facets a project library needs. Adopt, and make them filters. |
| Network page with maps and a full entity list | Good start toward an ABB-style office map. Adapt: route to a named local person, not a shared inbox. |
| Dated news on the homepage, about one item a week | Shows the company is active at a glance. Adopt. |
| Wind construction and wind O&M as separate service lines | Reference for how Mammoet could present wind across the lifecycle. |
| Empty cases index; project names with no link | Avoid. Dead ends break the "never get lost" rule. |

## 5. Visual quality and design

Not filled yet: needs Sasha's screenshots. The desk review read HTML only.

| Criterion | Stickies |
|---|---|
| Visual hierarchy | not checked |
| Typography | not checked |
| Content design | Fleet is a plain data table, not a visual page. Project names on service pages are text lists. |
| Brand expression | not checked |
| UI consistency | not checked |
| Interaction details | not checked (equipment filters and map clicks not tested) |
| Motion and micro-interactions | not checked (hero motion not seen; the hero is an image slider plus a YouTube embed) |
| Overall perceived quality | Empty cases index and the invalid `lang="en_US"` tag are visible breaks. Rest not checked. |

## 6. Questions after the analysis

| Question | Stickies |
|---|---|
| What does everyone already have, without which Mammoet would not be competitive? | Services before sectors in the menu. An enquiry form 1 click from home. An office list with address and phone. |
| What does this competitor do especially well? | A searchable fleet database that shows which entity owns which unit. A case study header with clear facets. A Network page with maps. Steady dated news. |
| What does the market solve poorly? | Routing to a real local person. A project library with country and sector filters. Languages that match the countries served. |
| Where can Mammoet create a better experience? | A fleet page with DENZAI's depth plus photos, specs, project links and a quote button. An office map where each office leads to a named person, not a shared inbox. |

Open questions: whether the equipment filters and map clicks work; what visitors in Japan or the Gulf see; mobile and visual quality; the Fagioli partnership (not on the site in this pass, only page 1 of 12 of news read); what the Japanese site holds beyond the menu.
