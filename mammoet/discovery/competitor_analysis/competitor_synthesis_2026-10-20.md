# Competitor synthesis, 20 Oct 2026

Internal working file. Not client-ready yet: see "Before this reaches the client" at the end.

Input: the client's list (`client_docs/Competitors, inspirational websites (1).pdf`, sent by Patricia on 20 Oct), the kickoff transcript (`meetings/2026-10-19_kickoff/transcript.md`) and the marketing team feedback (`client_docs/Mammoet.com consolidated feedback (1).xlsx`). Method and rubric: `reports/Mammoet competitor research framework.md` (D1 to D18, 0 to 3). Evidence for every score sits in the site cards in `sites/`. Reference patterns are in `references/`.

## 1. The client's list against ours

| Company | Client tier | In our 8 Oct set? | Note |
|---|---|---|---|
| Sarens | Global, "our biggest global competitor" | Yes, direct | Confirmed |
| Fagioli | Global | Yes, as CEVA, Fagioli | fagioli.com now redirects to one CEVA page. The rival is CEVA's project logistics |
| Barnhart | Regional | Yes, direct NA | |
| Al Faris | Regional | Yes, direct | |
| Al Jaber Heavy Lift | Regional | No | One page on the Al Jaber Group site, last news March 2019. Weak web rival |
| DENZAI | Regional | No | Japanese group, now in KSA (DENZAI Arabia). Strong patterns |
| BMS | Regional | Yes, but a different site | Client linked bms-hc.com (BMS Heavy Cranes, stub from 2022). We researched bms.dk. Ask which one |
| Ainscough | Regional | Only as a training benchmark | UK crane hire. Best guided quote flow |
| Felbermayr | Regional | Yes, direct | |
| Bigge | Regional | Reserve | Best equipment search in NA |
| Guay | Regional | Yes, direct NA | |
| Wagenborg Nedlift | Regional | Yes, direct | |

Not on the client's list but in ours: Sanghvi (India, KSA), Sterling Crane (Canada), Liebherr and the other indirect rivals. Justin asked for "some regional ones" too (transcript 13:15), which the list now covers. Proposal: keep the client's 12 as the scored set and drop ours to background, so the workshop discusses their list.

## 2. Heatmap

0 absent, 1 basic, 2 good, 3 best in class. Desk review on 20 Oct 2026, from a Ukrainian IP, logged out, desktop HTML. Mammoet baseline scored first-hand on 20 Oct (`sites/mammoet.md`); "–" = not checked. \* = recalibrated from 3 to 2 on 20 Oct to match the rubric (3 on D5 needs a named rep; 3 on D12 needs equipment linked to projects).

| Site | D1 IA | D3 Locale | D4 Geo content | D5 Local routing | D6 Content | D7 Fresh | D8 Social | D10 Projects | D12 Equipment | D13 Proof | D15 Satellites |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Mammoet (baseline)** | 1 | 1 | 1 | 2 | 1 | 1 | 1 | 2 | 2 | – | 1 |
| Sarens | 2 | 1 | 2 | 2 | 1 | 3 | 1 | 1 | 2 | 2 | 2 |
| CEVA, Fagioli | 2 | 2 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Barnhart | 2 | 0 | 1 | 2* | 2 | 1 | 1 | 1 | 1 | 2 | 1 |
| Al Faris | 2 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 2 | 2 | 2 |
| Al Jaber | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| DENZAI | 2 | 1 | 1 | 1 | 2 | 2 | 1 | 1 | 2 | 2 | 2 |
| BMS Heavy Cranes | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| Ainscough | 2 | 0 | 1 | 2 | 1 | 1 | 1 | 2 | 2 | 2 | 1 |
| Felbermayr | 1 | 2 | 2 | **3** | 1 | 2 | 1 | 1 | 2* | 1 | 1 |
| Bigge | 2 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 2* | 1 | 2 |
| Guay | **3** | 2 | 2 | **3** | 1 | 0 | 1 | 1 | 2 | 1 | **3** |
| Wagenborg Nedlift | 2 | 1 | 1 | 1 | 2 | 1 | 1 | 2 | 1 | 2 | 2 |

Read across the columns:
- Nobody scores 3 on localisation (D3), geo content (D4), content-first storytelling (D6), social (D8) or project library (D10). These are exactly the brief's core asks.
- Social (D8) is 1 for every site with a social presence: links to channels, nothing on the page.
- Strongest rows: Guay (services first, closest branch, quote pre-filled), Felbermayr (specs, finder with a named contact), Barnhart (branch carried into the form), Bigge (faceted fleet).
- Mammoet sits at or below the field on almost every column. Its best scores (D5 routing, D10 project library) come from features that exist but are hard to reach: named local people appear only after a 5 to 6 step contact flow, and the case filter by country lists every country in the world.
- Still to recheck against the rubric: Felbermayr D5 and Guay D1, D5, D15 (3s that may need a named rep on project pages).

## 3. Best pattern per need

| Need from the client | Best observed | Where | Fit |
|---|---|---|---|
| Services first, sectors second | Guay nav: Services, Equipment, Sectors, Projects. Maersk keeps "By Industry" as the last column inside Services | `sites/guay.md`, `references/maersk.md` | Adopt |
| Local first, nearest people | Guay "Closest to you" branch finder; after search, "Write us" pre-selects the branch | `sites/guay.md` | Adopt |
| Enquiry reaches the right branch | Barnhart passes `?Branch=` into a hidden form field from every branch page; service pages pass the service | `sites/barnhart.md` | Adopt. Answers the info@ problem from the kickoff |
| Named local contact | Felbermayr location pages: named person, vCard, route planner | `sites/felbermayr.md` | Adopt |
| Location-aware suggestion | Sarens shows a full-screen country panel by IP (13 local projects, local director). Kiwa shows a modal with local sites | `sites/sarens.md`, `references/kiwa.md` | Adapt: a dismissable bar, not a takeover. Geo-IP is a scope flag |
| Guided "what do you need" entry | Ainscough crane hire wizard: contract lift yes or no, crane type known or not. Maersk entry cards by stage | `sites/ainscough.md`, `references/maersk.md` | Adapt. Matches Patricia's "Do you want to rent a crane? Do you need project support?" |
| Equipment page | Felbermayr open spec tables with filters; Bigge facets plus load chart, quote button and units for sale; DENZAI fleet table of about 400 rows | `sites/felbermayr.md`, `sites/bigge.md`, `sites/denzai.md` | Adopt. Sarens, the client's own benchmark, is weak here |
| Project library | DENZAI case header Sector, Location, Expertise, Benefits (same tags Mammoet uses). No competitor filters by country; Mammoet does, but lists every country, including those with no cases | `sites/denzai.md`, `sites/mammoet.md` | Adapt; a country filter that only shows countries with cases, joined to the local contact, is our gap to own |
| Office map | ABB country and city select plus map. CEVA office finder with filters. Felbermayr finder by service, country, ZIP | `references/abb_locations.md`, `sites/felbermayr.md` | Adapt with a service filter and tappable contacts |
| Social content on site | Audi F1 stories rail (third-party Storyteller widget, not social embeds) | `references/audi_f1.md` | Adapt as our own CMS section. Nobody in heavy lift does it |
| Investors | Sarens has results, annual reports 2014 to 2025, debt page. Siemens hub format suits an unlisted company | `sites/sarens.md`, `references/investor_relations_siemens_maersk.md` | Adapt Siemens format. Investors page is not in the SOW |
| Search | Felbermayr groups results into Locations, Contacts, News. Bigge faceted search. Maersk "Ask" panel shows popular tasks before typing | `sites/felbermayr.md`, `sites/bigge.md`, `references/maersk.md` | Adapt the empty-state and grouping; AI search is a scope flag |

## 4. Gaps Mammoet can own

1. **Projects near you, with your local person.** Nobody links a country-filtered project library to a named local contact. Sarens comes closest, but only in the geo panel, and its project names are not links. Mammoet already owns both halves (a country filter on `/cases/` and named reps by service, sector and country in the contact flow); the redesign can connect them rather than build from zero.
2. **Social content on the site.** Every rival stops at footer icons. Mammoet has the largest audience (LinkedIn about 334K) and posts almost daily.
3. **Equipment linked to projects.** No rival links a machine to the projects it did. Felbermayr and Bigge have the specs; nobody tells the story.
4. **Dated freshness.** Sarens publishes most (79 items in 2026) but hides the dates. Most others are stale (Bigge, Guay, Wagenborg, Barnhart blog, Al Jaber).

These repeat the four gaps from the 8 Oct report, now confirmed on the client's own list.

## 5. Changes to our earlier notes

- BMS: client means bms-hc.com, not bms.dk (to confirm).
- Fagioli: no own site any more; CEVA page only.
- Felbermayr: 17 countries, not 21. English Projects page now exists.
- Sarens: geo-IP panel with local projects and director (earlier only a country label). 2025 annual report exists.
- Al Faris: dated news since Sep 2026, 20 project cards inside sector pages.
- Guay: News removed from the menu, 23 branches, branch choice removed from the quote form.
- Barnhart: Canada still split with ncsg.com, with a loop between domains.
- Wagenborg Nedlift: wagenborgnedlift.nl works; new crane-ordering app "Wagenborgonline" in the main menu.

## 6. Scope flags (do not promise)

AI search; geo-IP detection or redirect; story player widget; map provider API; live data tiles; crane ordering app or configurator; investor data feeds; animation (change request, agreed at kickoff). Investors page is in Notion Scope Stage 2 but not in the SOW.

## 7. Questions for the client

- Your list links bms-hc.com, the BMS Heavy Cranes site. Did you mean that company, or the BMS group at bms.dk?
- Fagioli now sits inside CEVA's site. Should we treat CEVA's project logistics as the competitor?
- Which two or three of these do you actually meet in bids, and in which regions?

## Before this reaches the client

- Mammoet baseline: main site scored 20 Oct; used equipment and academy not scored yet.
- Visual design, mobile layouts and screenshots: none taken yet.
- Geo behaviour checked only from Ukraine. Sarens, Kiwa and Guay need a check from NL, Canada and Quebec.
- No forms were submitted, so routing is read from page code, not observed.
- Click counts come from page links, not from clicking through.
- Spot-checked by me on the live sites: BMS stub and 404, Felbermayr ZIP finder, Barnhart `?Branch=`, Fagioli redirect to CEVA, Sarens annual reports 2024 and 2025 and the PHP error, Al Jaber last post 28 Mar 2019, DENZAI fleet table and 19 Oct news, Kiwa server-side suggestion. Everything else rests on the agents' cards with their cited URLs.
