# Guay site card

- URL: https://guay.com/en/ (client list link). French default at https://guay.com/.
- Tier: regional competitor (client list, 20 Oct 2026)
- Client's own words about it (from `client_docs/Competitors, inspirational websites (1).pdf`): none. The PDF lists "GUAY Crane" with a link and no comment.
- Checked on: 2026-10-20, from Kyiv Oblast, Ukraine (per ipinfo.io), logged out. Raw HTML fetched with curl, English and French. The branch finder was tested by calling the same search the page calls (Sherbrooke coordinates). No form was submitted.
- Reviewer: desk review (agent), spot-checked by:

## Snapshot

GUAY is a Quebec crane rental company, French-first with an English version. It lists 23 branches in Quebec and Labrador, a fleet of "over 550" cranes from 2 to 1500 tons (homepage), and does operated and non-operated rental, accessories, engineering, lift tests and equipment sales. The site is a local rental site built around services, equipment and a branch finder.

## Top navigation (written out exactly as on the live site)

English (https://guay.com/en/):
Utility row: We are available 24/7 | Career | Contact | Français
Main row: Services | Sectors | Equipments | Projects | About | Career | Contact | Crane operator wanted | Costing request

French (https://guay.com/):
Utility row: Nous sommes disponibles 24/7 | Carrière | Contact | English
Main row: Services | Secteurs | Équipements | Projets | À propos | Carrière | Contact | Grutier recherché | Demande de soumission

## Scores (0 absent, 1 basic, 2 good, 3 best in class)

| # | Dimension | Score | Evidence (URL + what is there) |
|---|---|---|---|
| D1 | IA and navigation: organising axis, depth | 3 | https://guay.com/en/ : menu order Services, Sectors, Equipments, Projects. Homepage body follows the same order: five service cards, equipment block with an equipment search box, sectors, five projects, careers. Mega menus list each service, sector and equipment type. Services first, sectors second, as the client wants. |
| D3 | Localisation | 2 | https://guay.com/ : `lang="fr"`, hreflang fr, en, x-default = French. https://guay.com/en/ : `lang="en"`. Language switch keeps the page (e.g. https://guay.com/en/contact/ links to https://guay.com/contact/). English URLs keep French slugs (`/en/secteurs/`, `/en/equipements/`, `/en/demande-de-soumission/`). English contact form shows the French placeholder "Catégorie" in the branch dropdown. |
| D4 | Geo-relevant content | 2 | https://guay.com/en/projets/ : all five projects are in Quebec (Metropolitain Expressway, Royalmount Footbridge, McInnis Cement, Montreal 375th puppets, locomotive recovery). https://guay.com/en/a-propos/equipe-de-direction/ names 10 regional directors by region (e.g. Montérégie, Côte-Nord). No branch pages, so no project-to-branch link. |
| D5 | Local rep routing | 3 | https://guay.com/en/contact/ : "Find your local branch to contact us", address field plus "Use my position". The search returns the nearest branch first with "Closest to you" (tested with Sherbrooke). Each result has phone, "Write us" and directions. After a search, "Write us" carries the branch (`data-store`) and pre-selects it in the contact form dropdown (logic in `contact.js`). 1 800 265-8460 for requests outside Quebec or in the US. |
| D6 | Content-first storytelling | 1 | https://guay.com/en/ : autoplay background video and a corporate video. Project pages are short text with client and year (https://guay.com/en/projects/metropolitain-expressway/ : client NouvelR, year 2024; "Sector(s)" and "Service(s)" fields are empty). |
| D7 | Freshness | 0 | https://guay.com/wp-sitemap-posts-news-1.xml : 6 news items, all lastmod 9 to 10 Jan 2025. https://guay.com/wp-sitemap-posts-projects-1.xml : 5 projects, latest lastmod 26 May 2025. News is no longer in the menu (see below). Job postings are fresh: https://guay.com/wp-sitemap-posts-positions-1.xml has 15 postings, latest lastmod 16 Oct 2026. |
| D8 | Social-to-site | 1 | https://guay.com/en/ : links to Facebook (GruesGuay), Instagram (guay_inc), LinkedIn (guay-inc). No embeds. Footer association logos (ACRGTQ, ACQ, CCRA, SC&RA) all link to `https://google.ca`, a placeholder. |
| D10 | Project library | 1 | https://guay.com/en/projets/ : 5 projects, one page, no visible filters. Sitemap has project taxonomies for sectors and services (https://guay.com/wp-sitemap.xml), but the REM page shows them empty. |
| D12 | Equipment presentation | 2 | https://guay.com/en/equipements/location/?type=grues : filters by type (Boom truck, Lattice boom, Crawler crane, Tower crane, Rough terrain, All terrain...) and by 9 capacity bands, keyword search, 9 cards a page ("1 of 16"), load chart PDF on each card. Detail https://guay.com/en/equipement/spx527cdh/ : specs, chart PDF, "Request a quote now" pre-filled with the product (`?loc=cranes&product=Jekko SPX527CDH`). No link to projects. |
| D13 | Proof | 1 | https://guay.com/en/a-propos/normes-sseq/ : health and safety committees, equipment inspection, environment (recycling, spill kits). No certificates or numbers seen. |
| D15 | Satellite integration | 3 | Careers on-domain (https://guay.com/en/carriere/) with a "Crane operator wanted" application in the main menu. Equipment for sale on-domain (https://guay.com/en/equipements/vente/). Acquired brands (Grue Victoria, Grues Bellemare, Super-Grue, Grues Beauchamp) shown as branches in the same finder. |

## Tasks (clicks from the homepage, desktop)

Clicks counted from links in the page HTML; the branch finder was tested through its search call, not by clicking.

| Task | Clicks | Path | Notes |
|---|---|---|---|
| T1 Find a recent project in a given country and a local contact | Contact: 1 plus a search. Project: 2 | Home > Contact > type a city or "Use my position". Home > Projects > project | Projects are local (Quebec) but the latest is from 2024 and none is tied to a branch. |
| T3 Request a quote or talk to someone about a lift / crane rental | 1 | Home > Costing request (header) | Form asks dates, city, province, country (Canada or US), service, files. No branch choice. Project pages send "Request a quote from us" to Contact, not to the quote form. |
| T4 See what they did recently | not possible from the menu | News page exists at https://guay.com/en/nouvelles/ but no menu link points to it | Latest news is about autumn 2024 (1500 t crane in Abitibi). |

## Client lens (what Mammoet asked for, 19-20 Oct)

- Services first (crane rental, project services) vs sectors first: services first, in the menu and on the homepage (https://guay.com/en/). Crane rental is the first service card. This is the client's model in a small, local form.
- "Never let the user get lost" (wayfinding, what-do-you-need entry points): good. "Costing request" and "Crane operator wanted" are always in the header, "We are available 24/7 for your emergencies" in the footer, and the branch finder sorts by distance. Weak spots: no way to reach news, and English pages with French slugs and labels ("Catégorie", "Find a store").
- Location-aware suggestion (Kiwa-style banner) or country selector: no banner. "Use my position" on the contact page is the only location-aware feature (https://guay.com/en/contact/).
- Social content on the site: links only. The 60th anniversary social campaign was summarised in one news post (https://guay.com/en/news/60th-anniversary-social-media-campaign/).
- Equipment page: filter by type and capacity, chart PDFs, quote pre-filled with the machine. Good for rental; no proof (projects) per machine.
- Office map / locations: map plus list of 23 branches with phone and directions, sorted by distance after a search (https://guay.com/en/contact/). The projects page says "24 branches across the province", the finder lists 23.
- Site search (AI or guided): equipment search box on the homepage and equipment pages, keyword search on news. No site-wide search seen.
- Investors / financial info: none seen. Private company.

## Patterns to take (adopt / adapt / avoid)

| Pattern | Where (URL) | Adopt / adapt / avoid | Why, in one line |
|---|---|---|---|
| Branch finder sorted by distance, "Use my position", "Write us" pre-selects that branch | https://guay.com/en/contact/ | adopt | Exactly "lead visitors to the nearest office and contact". |
| Services, then equipment, then sectors on the homepage | https://guay.com/en/ | adopt | Matches the client's "services first, sectors second". |
| Quote pre-filled with the machine from the equipment page | https://guay.com/en/equipement/spx527cdh/ | adopt | Keeps context at the moment of conversion. |
| Named regional directors by region | https://guay.com/en/a-propos/equipe-de-direction/ | adapt | Put the named person on the local page, with contact details. |
| Hiring CTA in the main menu | https://guay.com/en/ | adapt | Recruiting matters in this market; Mammoet could do it per country. |
| Translated site with source-language slugs and labels | https://guay.com/en/contact/ | avoid | English visitors see French words and URLs. |
| News removed from navigation instead of updated | https://guay.com/ (menu HTML) | avoid | Stale content hidden, not fixed; nothing shows the company is active. |
| Placeholder links on partner logos | https://guay.com/en/ footer | avoid | Every logo goes to google.ca. |

## What changed since our 8-9 Oct research

- News is gone from the menu. Our notes listed "Nouvelles" in the nav. Today the News link is commented out in three places in the HTML: the main menu, a second menu block (likely mobile) and the footer menu of https://guay.com/. The page still loads at https://guay.com/nouvelles/ with the same 6 items.
- Quote form no longer has a branch choice. Our notes said the quote form "includes ... branch choice". Today https://guay.com/demande-de-soumission/ and https://guay.com/en/demande-de-soumission/ ask for city, province, country and service, with no branch field. Branch choice is now only on the contact form.
- Branch count: our notes said 21 branches; the finder now lists 23, including Val d'Or, Sept-Îles / La Romaine and Rouyn-Noranda. Our notes did not list all names, so we cannot say which ones are new.
- Confirmed: French is the default (`lang="fr"`, x-default French), English at /en/. Same as verification note 8a.
- Confirmed: geolocating branch finder works and now we know it pre-selects the branch in the contact form after a search.
- Unchanged: 6 news items (Jan 2025), 5 projects (latest May 2025), no YouTube link.

## Not verified

- How the finder behaves in a real browser with "Use my position" (we called its search with fixed coordinates).
- Whether the map renders with the cookie banner (Didomi) declined.
- Whether a submitted contact or quote reaches the chosen branch (no form submitted).
- Total count of rental cranes (16 pages of 9 seen; the equipment sitemap has 327 URLs, which may include both languages and accessories).
- Behaviour for a visitor in Quebec or the US (geo-IP). Fetched from Ukraine.
- Social follower counts and posting cadence (not re-checked today; see competitors_social.md).
- Mobile layout.
