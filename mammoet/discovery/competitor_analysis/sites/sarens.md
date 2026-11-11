# Sarens: site card

- URL: https://www.sarens.com/ (equipment page: https://www.sarens.com/equipment.htm)
- Tier: global competitor (client list, 20 Oct 2026)
- Client's own words about it (from `client_docs/Competitors, inspirational websites (1).pdf`): "Our biggest global competitor." On equipment: "Visual equipment page, take this as an inspiration, we can do better than Sarens."
- Checked on: 2026-10-20, from Ukraine (request IP geolocates to UA), logged out. Cookies declined where a choice was shown.
- Reviewer: desk review (agent); spot-checked by: 

## Snapshot

Belgian family-owned crane rental, heavy lift and engineered transport group, IC100 #2 behind Mammoet. Works in about 58 countries (58 offices listed on the homepage). The site is one English corporate site with a high-volume news stream, an investor section and satellites for academy, jobs, shop and used equipment.

## Top navigation (written out exactly as on the live site)

Home icon | About | Services | Markets | Equipment | Jobs | Equipment For Sale | Shop | Get Your Brochures | Contact | search icon

Above it, a social bar: Facebook, X, YouTube, Instagram, LinkedIn, TikTok. Source: https://www.sarens.com/ (HTML and screenshot of https://www.sarens.com/equipment.htm).

## Scores (0 absent, 1 basic, 2 good, 3 best in class)

Every row needs evidence: a URL and what was seen there. No evidence = "not checked", never a guess.

| # | Dimension | Score | Evidence (URL + what is there) |
|---|---|---|---|
| D1 | IA and navigation: organising axis (services / sectors / audiences), depth | 2 | https://www.sarens.com/ : Services comes before Markets in the nav. Services has 4 lines (Project Solutions; Equipment Rental & Transport; Wind Transport, Crane & Installation; Industrial Services & Construction). Markets is one page with 9 anchors (`markets.htm#onshore-wind` etc.), not separate sector pages. Breadcrumbs on inner pages ("Sarens Home » Equipment"). Jobs, Shop and Equipment For Sale sit in the main nav next to core services, which dilutes it. |
| D3 | Localisation: languages, country sites, selector, per-locale URLs | 1 | https://www.sarens.com/ : no `hreflang` tags; `<html lang="es">` on an English page (also on /equipment.htm). Only the Ukraine geo panel offers an EN / UK language toggle. https://www.sarens.com/contact/ukraine.htm links out to a separate country domain, www.sarens.com.ua. No per-locale URLs on sarens.com. |
| D4 | Geo-relevant content: country pages with local projects, people | 2 | From a Ukrainian IP, https://www.sarens.com/ opened a full-screen "SARENS IN UKRAINE" panel: local intro, local markets, services, local fleet ("Mobile telescopic cranes – 50t-130t"), 13 named key projects (plain text, not linked), office address and a named director with phone and email. Only seen for Ukraine. https://www.sarens.com/contact/netherlands.htm has depots and planning emails only, no local projects or news. |
| D5 | Local rep routing: clicks from home to a named local contact; form routing | 2 | Ukraine: 0 clicks, named director in the geo panel on https://www.sarens.com/. Netherlands: 1 click from the homepage country list to https://www.sarens.com/contact/netherlands.htm, which shows 4 depots with phone numbers and team mailboxes, no named person. Contact form (`contact_send.php`) asks for Name, Company, Address*, ZIP*, City*, Country, Phone*, Email*, message, with reCAPTCHA; how it is routed is not visible. |
| D6 | Content-first storytelling: video and photo on site, story structure | 1 | https://www.sarens.com/ : five brand-value films are links to YouTube (watch URLs), not embeds; two self-hosted autoplay loops (`creators-and-explorers.mp4`, `sarens-women-v12.mp4`). https://www.sarens.com/media-center/movies.htm is one sentence linking to YouTube. https://www.sarens.com/about/projects/antwerp-bridge-installation-project.htm is a text story with subheads; it says "watch this video in Flemish" but no video or link is in the page HTML. |
| D7 | Freshness: latest dated item, items a month | 3 | https://www.sarens.com/about/news.htm : 79 items in 2026, latest dated 20/10/2026 (today), 8 so far in October, 5 to 13 a month all year. Article pages show the date (e.g. "20 October 2026" on the Qazaq Green item). On the listing the dates sit inside HTML comments, so visitors see undated cards. |
| D8 | Social-to-site: social feeds or posts embedded, links back | 1 | https://www.sarens.com/ : links to six channels in header and footer. No embedded feed or post widget found in the homepage, news or movies HTML. Articles have Facebook, X and LinkedIn share buttons ("Share me"). |
| D10 | Project library: count, facets (sector, service, country, equipment) | 1 | https://www.sarens.com/about/projects.htm : only filters are month and year (2011 to 2026). Default view lists 30 projects, no dates on cards, no pagination seen. Site search for "SPMT" reports "PROJECTS (195)", so the library is far larger than the listing shows. No sector, service, country or equipment facet. Project pages show a PHP error: "Warning: Undefined variable $year_filter in /var/www/vhosts/sarens.com/httpdocs/about_projects_detail.php on line 94". |
| D12 | Equipment presentation: fleet, specs, link to projects, filters | 2 | https://www.sarens.com/equipment.htm : 5 groups (Cranes, Transport, Technical Solutions, Maritime, Material Handling), 20 categories shown as grey line icons with labels. Category pages (e.g. /equipment/lattice-boom-cranes.htm, /equipment/sarens-giant-cranes.htm) are prose plus brochure PDFs; no photos in the HTML, no model list, no links to projects, no "rent this" button. https://www.sarens.com/equipment/equipment-data/lattice-boom-cranes.htm : 114 PDF datasheet links grouped in 6 capacity bands (<100 t to >600 t), mostly manufacturer brochures. Good data depth, weak presentation, no filters. |
| D13 | Proof: safety, sustainability, certifications | 2 | https://www.sarens.com/about/safety-health-environment-quality.htm : ISO 9001:2015, ISO 14001:2015, ISO 45001:2018 certificates as PDFs. https://www.sarens.com/about/environmental-social-corporate-governance.htm : EcoVadis 42 (2023), 56 (2024), 61 (2025), 62 (2026); Stage V cranes, solar at HQ. Safety numbers appear in news, e.g. "165.000 Incident-Free Hours" (homepage news card). No safety KPIs page. |
| D15 | Satellite integration: academy, used equipment, careers inside the site or separate | 2 | https://www.sarens.com/ : Academy at academy.sarens.com (Services > Training Centres redirects there), jobs at jobs.sarens.com, merchandise at www.sarensshop.com, Equipment For Sale on-domain with 6 categories (/equipment-for-sale.htm). All linked from main nav or footer. |

## Tasks (clicks from the homepage, desktop)

| Task | Clicks | Path | Notes |
|---|---|---|---|
| T1 Find a recent project in a given country and a local contact | Contact: 1. Project: no direct path | Contact: homepage "Global Office Locations" list > Netherlands (https://www.sarens.com/contact/netherlands.htm). Project: Projects listing has no country filter; site search needs a POST keyword and an exact phrase ("crane rental Netherlands" returned 0 results) | Country page and projects are not linked to each other. Ukraine visitors get both in the geo panel (0 clicks), but the project names are not links. |
| T3 Request a quote or talk to someone about a lift / crane rental | 2 | Services > Equipment Rental & Transport (https://www.sarens.com/services/equipment-rental-transport.htm) > "Equipment for rent" form on the same page | Form asks Name, Last Name, Phone, Email, Company, Job Title, Country (all required). Not submitted. The page also says "click here for contact information from your nearest Sarens office", which goes to the generic /contact.htm. |
| T4 See what they did recently | 0 to 1 | Homepage News block (3 latest items) > "View all news" (https://www.sarens.com/about/news.htm) | Fast, but listing cards show no dates. |

## Client lens (what Mammoet asked for, 19–20 Oct)

- Services first (crane rental, project services) vs sectors first: Services sits before Markets and Markets is only one anchored page, so Sarens is services first. But the hero only offers two links (Equipment Rental & Transport, Equipment For Sale) and Project Solutions is not given more weight than the other three lines (https://www.sarens.com/, https://www.sarens.com/services.htm).
- "Never let the user get lost" (wayfinding, what-do-you-need entry points): breadcrumbs on all inner pages and a full sitemap-style footer. No "what do you need" entry point. Category pages repeat the full equipment list three times (side list, select box, footer), which adds noise (https://www.sarens.com/equipment/lattice-boom-cranes.htm).
- Location-aware suggestion (Kiwa-style banner) or country selector: yes, and stronger than a banner. From a Ukrainian IP the homepage opens a full-screen local panel, with a "Click here / Sarens / Ukraine" badge to reopen it after closing (https://www.sarens.com/). Not tested from other countries.
- Social content on the site: links only, no embedded feeds. Video lives on YouTube (https://www.sarens.com/media-center/movies.htm).
- Equipment page: icon grid of 20 categories, prose category pages, and a separate "Equipment Data" area with 114 datasheet PDFs for lattice boom cranes alone. No photos, specs in HTML, filters, or links to projects or quotes (https://www.sarens.com/equipment.htm, https://www.sarens.com/equipment/equipment-data/lattice-boom-cranes.htm). Beating it means: real photos, specs on the page, filters by capacity and type, links to projects that used the machine, and a quote button.
- Office map / locations: no map. A text list of 58 countries on the homepage and a "SELECT COUNTRY" dropdown on https://www.sarens.com/contact.htm.
- Site search (AI or guided): keyword search only, results grouped by content type with counts (for "SPMT": 548 results; News 311, Projects 195, Sarens in the Media 32, Creators & Explorers 8, Equipment Data 2). A natural phrase returned 0. A GET request with a keyword in the URL shows a Spanish message, "Debes ampliar tu criterio de busqueda" (https://www.sarens.com/search.htm).
- Investors / financial info: yes, a full section in the footer: Financial Information (2024 turnover 853.3 million EUR, EBITDA 153.2 million EUR, net debt 599.2 million EUR, 2025 refinancing), Reports (annual reports 2014 to 2025; the 2025 PDF is 22 MB, last modified 21 Jul 2026), Debt Instruments, Contacts (ir@sarens.com) (https://www.sarens.com/investors/financial-information.htm, https://www.sarens.com/investors/reports.htm).

## Patterns to take (adopt / adapt / avoid)

| Pattern | Where (URL) | Adopt / adapt / avoid | Why, in one line |
|---|---|---|---|
| Geo-IP local panel with local projects and a named local lead | https://www.sarens.com/ (seen from Ukraine) | Adapt | It is the client's "local first" idea in production; Mammoet should link the projects and make it a suggestion, not a full-screen takeover. |
| Search results grouped by content type with counts | https://www.sarens.com/search.htm (POST "SPMT") | Adapt | Grouping helps; add typo and phrase tolerance and newest-first order. |
| Investor section with plain-language yearly results and every annual report | https://www.sarens.com/investors/financial-information.htm | Adopt | Matches the client's investors-page request and sets the bar for the direct rival. |
| Datasheet archive by capacity band | https://www.sarens.com/equipment/equipment-data/lattice-boom-cranes.htm | Adapt | Keep the depth, but put specs on the page with photos, filters and links to projects. |
| Month/year-only project filter, undated cards | https://www.sarens.com/about/projects.htm | Avoid | Visitors cannot find projects by country, sector or equipment. |
| Production defects: PHP warning, `lang="es"`, Spanish search message, "2024 ©" footer | https://www.sarens.com/about/projects/antwerp-bridge-installation-project.htm, https://www.sarens.com/ | Avoid | Small defects that undercut a quality message. |

## What changed since our 8–9 Oct research

- News: 79 items in 2026 now (earlier count: 72 up to 5 Oct). 7 new items since 5 Oct, latest 20 Oct. Correction: on today's listing the card dates are inside HTML comments, so visitors do not see them; the earlier note called them "dated cards".
- Investors: earlier note said "Sarens is private and audited 2025 figures were not found". The site has an investor section with an Annual Report 2025 PDF (last modified 21 Jul 2026) and 2024 figures on the Financial Information page. 2025 figures were not read from the PDF.
- Geo-IP: earlier notes recorded a "Sarens Ukraine" label. Today it is a full-screen local panel on homepage load, with local projects, fleet and a named director, plus an EN / UK toggle.
- Correction: the five brand-value films on the homepage are links to YouTube, not embeds.
- New defects seen: PHP warning with server path on project detail pages; `lang="es"` on English pages; Spanish search message.
- Project library: still month and year only (confirmed). Listing shows 30 items; search shows 195 project matches for one keyword.
- Unchanged: no `hreflang`, English only on sarens.com; same satellites (Academy, Jobs, Shop, Equipment For Sale).
- Social follower counts were not re-checked today; last figures are LinkedIn 154,018 and YouTube 8.32K (research_notes/verification/competitors_social.md).

## Not verified

- What visitors outside Ukraine see on the homepage (geo panel content for other countries, or none). All checks ran from a Ukrainian IP.
- Visual design, motion and mobile layout. Only two desktop screenshots were taken (equipment page behind the cookie banner, Ukraine panel).
- Whether category pages show photos through JavaScript or CSS not present in the HTML.
- How contact and rental forms are routed (no form was submitted).
- Figures inside the Annual Report 2025 PDF (not opened).
- Whether the full project library can be browsed beyond the 30 items in the default listing.
- Social follower counts and posting rates today (not re-checked).
- Redesign date (no Wayback check today).
