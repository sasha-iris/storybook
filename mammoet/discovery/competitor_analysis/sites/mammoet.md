# Mammoet — site card (baseline)

- URL: https://www.mammoet.com/ (plus usedequipment.mammoet.com, academy.mammoet.com)
- Tier: baseline (the client)
- Checked on: 2026-10-20, from a Ukrainian IP, logged out. Checked by Claude in this session (rendered pages and a click-through of the contact flow), plus verified findings from `HANDOFF.md` section 9 (9 to 19 Oct).
- Reviewer: Claude, first-hand. Not an agent card.

## Snapshot

Global corporate site in English and German. Organised by sector. Strong content library (290 cases, fleet pages), but the useful parts are hard to reach: core services sit under About us, the contact flow that reaches named local people takes four to five steps, and the case filter by country lists every country in the world, including those with no cases.

## Top navigation

How we help (9 sectors, each with 3 sub-services), Case studies, Equipment, Resources, About us, Get in touch, EN / DE (HANDOFF section 9, verified live 19 Oct). Core services (Heavy lifting, Heavy transport, Crane rental services, Industrial solutions) sit under About us. News sits in the About Mammoet group as "Insights and news" (homepage source, 20 Oct). Data centres has pages but no menu entry (HANDOFF section 9; no link in homepage source, 20 Oct).

## Scores (0 absent, 1 basic, 2 good, 3 best in class)

| # | Dimension | Score | Evidence (URL + what is there) |
|---|---|---|---|
| D1 | IA and navigation | 1 | Sector-first menu, 9 x 3; core services under About us; project contact 4 to 5 steps from home (see T3). Matches the org chart, not the customer's task |
| D3 | Localisation | 1 | Two languages, `hreflang` en and de only ([home](https://www.mammoet.com/)). No country selector. Chile page in Spanish sits outside every menu and is marked `lang=en` (HANDOFF 9) |
| D4 | Geo-relevant content | 1 | No location-aware suggestion. Country content exists only as the hidden Chile page and phone numbers on [crane rental](https://www.mammoet.com/crane-rental/) (USA, Canada West, Canada East, Netherlands and more) |
| D5 | Local rep routing | 2 | [Contact](https://www.mammoet.com/contact/): "What do you need help with?" (project, general, nearest location, careers) → Project help step 1 channel (phone, email, LinkedIn, WhatsApp) → step 2 service, sector, country → step 3 named local people. Test: Crane lifting, Civil Engineering, Netherlands returned 5 named people with region, "We normally reply to emails within 24 hours". Strong routing, but buried and needs the visitor to know Mammoet's service terms. Form submission not tested |
| D6 | Content-first storytelling | 1 | Long copy on service pages ([crane rental](https://www.mammoet.com/crane-rental/)); homepage video opens in a Vimeo pop-up; Kiruna news page has no video and no link to the 435K-view film (HANDOFF 9) |
| D7 | Freshness | 1 | About 1.6 news items a month, no dates shown in the [news list](https://www.mammoet.com/news/) (HANDOFF 9; list checked 20 Oct, items show country and tags, no date) |
| D8 | Social-to-site | 1 | Footer icons for LinkedIn, X, Facebook, Instagram, TikTok, YouTube; nothing on the page. 2 of the last 10 LinkedIn posts linked to the site (HANDOFF 9) |
| D10 | Project library | 2 | [Case studies](https://www.mammoet.com/cases/): 290 cases (API, 19 Oct), four facets: Sector, Expertise, Benefit, Country. Country list shows every country in the world, so most choices return nothing (NL + onshore wind = 0). Tag errors: regions and US states in the country field (HANDOFF 9) |
| D12 | Equipment presentation | 2 | [Equipment](https://www.mammoet.com/equipment/): filter by Cranes, Transport, Special equipment with sub-types, 8 pages of units, link to used equipment. Spec depth on unit pages and links from units to cases not checked |
| D13 | Proof | not checked | ISO 19443 news item seen in the news list; safety and environment pages exist in the footer. Not scored yet |
| D15 | Satellite integration | 1 | Academy, used equipment, jobs and store linked from the main site, each with its own look. Academy mostly Dutch and stale (news empty since 2021) (HANDOFF 9) |

## Tasks (clicks from the homepage, desktop)

| Task | Clicks | Path | Notes |
|---|---|---|---|
| T1 Find a recent project in a given country and a local contact | 3 for the project, then a separate 5-step contact flow | Case studies → Country filter → case. Contact is not offered on the case | The two halves exist but are not joined |
| T3 Request a quote or talk to someone about a lift / crane rental | 5 to 6 | Get in touch → A new or existing project → channel → service + sector + country → named people | Service list uses Mammoet's terms (Crane lifting, Jacking, Skidding...). No "crane rental" option and no "I don't know" option. Data centres not in the sector list |
| T4 See what they did recently | 2 | About us → Insights and news | No dates on items |

## Client lens

- Services first vs sectors first: sectors first; services under About us.
- Never let the user get lost: the contact page asks "What do you need help with?", a good start, but the next steps assume expert knowledge.
- Location-aware suggestion: none.
- Social content on the site: none beyond footer icons.
- Equipment page: filterable, not linked to cases (not checked in depth).
- Office map: Contact → "Finding my nearest Mammoet location" → "Let's find your local office", a country dropdown that lists offices (checked 20 Oct). No map, no service filter. /locations/ returns 404.
- Site search: present (Ilse likes it); behaviour not checked.
- Investors: no page.

## What this changes in the synthesis

- "Nobody filters projects by country" is wrong for Mammoet itself: the filter exists. The gap is that it is unusable (all countries listed) and not linked to people.
- "Nobody links projects near you with your local person": still true, including Mammoet, but Mammoet already has both halves (country filter, named reps by country and service). The redesign can connect assets that exist, rather than invent them.
- Patricia's "a lot of clicking to fill out the form" is confirmed: 5 to 6 steps before a person shows.

## Not verified

Form submission and routing after submit; unit-level equipment specs; search behaviour; mobile layout; D13; office list content per country.
