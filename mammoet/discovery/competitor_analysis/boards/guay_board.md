# 3. Guay - competitor board

Source: `sites/guay.md` (desk review 20 Oct 2026, from a Ukrainian IP, logged out, raw HTML in English and French, no form submitted). Template: `_board_template.md`. Client's words: none. The client list names "GUAY Crane" with a link and no comment.

## 1. Value proposition

| Question | Stickies |
|---|---|
| Who is the site for? | Crane rental customers in Quebec and Labrador. French first, with an English version at /en/. ([home](https://guay.com/en/)) |
| | Also job seekers and used equipment buyers: "Career" and "Crane operator wanted" sit in the main menu, equipment for sale is on-domain. ([sale](https://guay.com/en/equipements/vente/)) |
| What problem or job does it solve? | Rent a crane, operated or not, plus accessories, engineering, lift tests and equipment sales. A local rental site built around services, equipment and a branch finder. ([home](https://guay.com/en/)) |
| What value does a crane rental customer get? | A crane list with type and capacity filters, specs on the page and a quote pre-filled with the machine. ([cranes](https://guay.com/en/equipements/location/?type=grues)) |
| What value does a project customer get? | Little. 5 Quebec projects, short text with client and year, no filters. The latest is from 2024. ([projects](https://guay.com/en/projets/)) |
| What is its main competitive advantage, as the site tells it? | Local reach and fleet: 23 branches in the finder, "over 550" cranes from 2 to 1500 tons on the homepage. "We are available 24/7" in the header. |
| What does it try to do better than the alternatives? | Lead you to the nearest branch. The finder sorts by distance, offers "Use my position", and "Write us" pre-selects that branch in the contact form. ([contact](https://guay.com/en/contact/)) **So what:** this is exactly "lead visitors to the nearest office and contact". |

## 2. User jobs and needs

| User type | Job | How the site handles it | Support |
|---|---|---|---|
| Crane rental customer | 1. Find the right crane near me | Filters by crane type and 9 capacity bands, keyword search, 9 cards a page. The fleet is not tied to a branch, so "near me" is a separate step on Contact. | well supported (poorly for "near me") |
| | 2. Check specs and availability | Detail page has specs and a load chart PDF. No availability. ([SPX527CDH](https://guay.com/en/equipement/spx527cdh/)) | well supported (no availability) |
| | 3. Ask for a quote from the local branch | "Costing request" is 1 click from any page and pre-fills the machine. The quote form has no branch field; only the contact form has one. | poorly supported |
| Project manager | 1. Find proof of a similar project in my region | 5 projects, all in Quebec, one page, no filters. "Sector(s)" and "Service(s)" fields are empty. | poorly supported |
| | 2. Understand the services and engineering | Five service cards and mega menus per service and sector. Depth of service pages not in the card. | not checked in depth |
| | 3. Reach the right person | Branch finder with phone, "Write us" and directions per branch. 10 regional directors named by region on the management page. ([team](https://guay.com/en/a-propos/equipe-de-direction/)) | well supported |
| Used equipment buyer | 1. Find a unit with specs | Equipment for sale on-domain. ([sale](https://guay.com/en/equipements/vente/)) | not checked in depth |
| | 2. Ask for a price or tech sheet | | not checked |
| Investor | 1. Find results, reports, governance | None seen. Private company. | not supported |

## 3. Experience / user journey

| Stage | Stickies | Screenshots to take |
|---|---|---|
| Arrive | Autoplay background video and a corporate video. Then five service cards, equipment with a search box, sectors, five projects, careers. ([home](https://guay.com/en/)) | Home, first screen ([EN](https://guay.com/en/), [FR](https://guay.com/)) |
| | No location banner from Ukraine. Not known what a visitor in Quebec or the US sees. | Same from a Quebec / US IP |
| Orient | Menu order: Services, Sectors, Equipments, Projects. Services first, sectors second, as the client wants. **So what:** the client's model, in a small local form. | Menu open on Services and Equipments ([home](https://guay.com/en/)) |
| | "Costing request" and "Crane operator wanted" always in the header. "Career" appears twice, in the utility row and the main row. | Header with both CTAs |
| Local relevance | French default with hreflang, English at /en/, the switch keeps the page. English URLs keep French slugs (`/en/secteurs/`) and the form shows "Catégorie". | [Contact EN](https://guay.com/en/contact/) with the branch dropdown open |
| | Map and list of 23 branches, sorted by distance after a search. No branch pages, so no local projects per branch. | Contact page after a city search |
| Proof | 5 projects, no filters, short text. The REM page shows client and year but empty sector and service fields. | [Projects](https://guay.com/en/projets/); [Metropolitain Expressway](https://guay.com/en/projects/metropolitain-expressway/) |
| | News page still loads with 6 items from Jan 2025, but no menu link points to it. Nothing on the site shows recent activity, except fresh job posts. | [News](https://guay.com/en/nouvelles/) |
| Equipment | Filters by type and capacity, keyword search, load chart PDF per card, specs on the detail page, quote pre-filled with the machine. No link to projects. **So what:** a good rental pattern; Mammoet can add proof per machine. | [Crane list](https://guay.com/en/equipements/location/?type=grues); [SPX527CDH](https://guay.com/en/equipement/spx527cdh/) |
| Contact and enquiry | Quote form asks dates, city, province, country (Canada or US), service, files. No branch choice. Project pages send "Request a quote from us" to Contact, not to the quote form. | [Quote form](https://guay.com/en/demande-de-soumission/) (do not submit) |
| | Contact form pre-selects the branch after a finder search. 1 800 265-8460 for requests outside Quebec or in the US. | [Contact form](https://guay.com/en/contact/) with a branch pre-selected (do not submit) |
| After enquiry | Not checked (no form submitted). Not known if a request reaches the chosen branch. | |
| Search and AI | Equipment search box on the homepage and equipment pages, keyword search on news. No site-wide search seen. | Equipment search results |

## 4. Features and relevance for Mammoet

| Feature | Relevance for Mammoet |
|---|---|
| Branch finder sorted by distance, "Use my position", "Write us" pre-selects the branch | Adopt. The literal answer to "lead visitors to the nearest office and contact". |
| Quote pre-filled with the machine from the equipment page | Adopt. Keeps context at the moment of conversion. |
| Crane filters by type and capacity band, specs and load chart per machine | Adopt for rental. Add links from each machine to projects. |
| Named regional directors by region | Adapt. Put the named person on the local page, with contact details. |
| Hiring CTA in the main menu | Adapt. Recruiting matters in this market; Mammoet could do it per country. |
| Acquired brands shown as branches in the same finder | Reference for how one finder can absorb several brands. |

## 5. Visual quality and design

Not filled yet: needs Sasha's screenshots. The desk review fetched raw HTML only, no screenshots.

| Criterion | Stickies |
|---|---|
| Visual hierarchy | not checked |
| Typography | not checked |
| Content design | English pages show French words: "Catégorie" in the branch dropdown, "Find a store", French URL slugs. |
| Brand expression | not checked |
| UI consistency | not checked |
| Interaction details | not checked |
| Motion and micro-interactions | Autoplay background video on the homepage (seen in the HTML). |
| Overall perceived quality | Footer association logos (ACRGTQ, ACQ, CCRA, SC&RA) all link to google.ca, a placeholder. News hidden instead of updated. |

## 6. Questions after the analysis

| Question | Stickies |
|---|---|
| What does everyone already have, without which Mammoet would not be competitive? | Services first in the menu. A quote form 1 click from any page. A branch list with phones. |
| What does this competitor do especially well? | Branch finder by distance that pre-selects the branch in the form. Quote pre-filled with the machine. Crane filters by type and capacity. |
| What does the market solve poorly? | Projects tied to a branch or region. Proof per machine. Visible freshness. Full translation, not French slugs and labels. |
| Where can Mammoet create a better experience? | A local page that joins Guay's pieces: nearest office by distance, the named lead, local projects and the fleet there, with one enquiry routed to that office. |

Open questions: what a visitor in Quebec or the US sees; how "Use my position" works in a browser; whether the map renders with cookies declined; whether forms reach the chosen branch; total crane count; visual and mobile quality.
