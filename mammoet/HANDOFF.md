# Mammoet redesign: full handoff

State as of 2 Nov 2026. Read START HERE first, then `CLAUDE.md` (how to work with Sasha). START HERE overrides everything below where they conflict. The History log below it keeps the raw day-by-day notes.

## START HERE (updated 30 Oct 2026)

### Where we are
- Discovery, end of week 2. Done and recorded: kickoff 19 Oct, Working Session 1 (26 Oct), Used Equipment with Bram (28 Oct), Working Session 2 (29 Oct, notes `meetings/2026-10-29_working_session_2/notes.md`). Academy session with Annette (29 Oct): outcome NOT recorded, no Bluedot link yet; Annette shared a test booking record, see `meetings/2026-10-29_academy/annette_booking_example.md`.
- DUE 30 Oct 14:00 to 15:00: profiles, journeys, sitemap drafts, design concepts (more than 2 home page options) and a Loom (~30 min) per concept: story, pros, cons, constraints. Patricia reviews 30 Oct then leaves for 2 weeks; Justin approves meanwhile, feedback Monday 2 Nov morning. Weekly meeting Mondays 14:00.
- Academy session (29 Oct, 15:00) recorded: Bluedot https://app.bluedothq.com/preview/6ae3439867813c0943b63f42, notes `meetings/2026-10-29_academy/notes.md`.
- Next dates: 30 Oct finalise profiles, journeys, sitemap draft. 2 Nov final sitemap + home page block structure. 3 Nov Discovery readout, design starts, Anna starts metrics setup.
- Sasha said 28 Oct that her vacation starts after that day; she still worked 29 Oct. Check with her.

### Where everything lives
| What | Where |
|---|---|
| Spoken script (only Working Session 2 left in it) | artifact https://claude.ai/artifact/Djfy811fM8cf9PWCqMBC4F (v112), file `discovery/workshops/workshop_kit.html` |
| Academy script (final, removed from the kit) | `meetings/2026-10-29_academy/script.md` |
| Messages sent 28 to 29 Oct (agenda, Teams note, Patricia's comment answers, dev question) | `meetings/2026-10-29_working_session_2/messages_sent.md` |
| Used Equipment session notes (Bram) | `meetings/2026-10-28_used_equipment/notes.md`; Bluedot https://app.bluedothq.com/preview/6ae1f2a08b651a75fb0c2470 (Patricia: Bram must not get the notes) |
| Session 1 recording | Bluedot https://app.bluedothq.com/preview/6adf6bcf0c1a92d3007e19f3 |
| Discovery document (internal) | artifact https://claude.ai/artifact/VyTA6xkKmhtMoR8PC2wiLq (v112: Working Session 2 + sitemaps for all three sites); data `discovery/competitor_analysis/figjam/{personas_v2,journeys,ia}.json`; build `python3 build/build.py` in that folder, then publish `mammoet_discovery_boards.html` to the same URL. Green CHANGE NOW frames = changes Sasha still copies to her own board. Backups of the data before the 28 Oct update: `discovery/competitor_analysis/figjam/backups/2026-10-28/`. |
| Our FigJam (Claude's working board) | https://www.figma.com/board/zvXp9uctSMhiQILQNu3GGk (sessionId used: a2985d3f-11c9-4a2c-86a1-6b39ba759d28) |
| Wireframes (Figma design) | https://www.figma.com/design/pLoAnTJWimV5vfY6CoaDbS : page 0:1 v2 (A 28:2/34:2, B 35:2/36:2, C 37:2/40:2, D 41:2/50:2, header mobile 55:2, mega menu desktop 58:2; the comparison frame 60:2 is gone). Page 62:2 v3: only D menus 63:2, 65:2, 66:2, 67:2, 68:2, 69:2 (Sasha wants nothing else from v3). Source zips in ~/Downloads (mammoet-wireframes-html-v2.zip, -v3.zip, mammoet-D-menus.zip). |
| Claude Design prompt for the home page | `discovery/wireframes/claude_design_full_prompt.md` |
| Sasha's own board exports (PDF) | ~/Downloads: Pieter.pdf, Mammoet - Discovery - Dana.pdf, Omar.pdf, Claire.pdf (journeys); 1.pdf to 4.pdf (Problems → Improvements → Value for Pieter, Dana, Omar, Claire). Read PDFs with PyMuPDF (`python3 -c "import fitz"`, not with -I) or the PDFKit osascript in ~/.claude/CLAUDE.md. |
| Brand book (81 pages, read 4 Nov for grid, frames, colours, video titles) | ~/Downloads/MMT Brand Guidelines 2026 (1).pdf, not in this folder |
| Reference IA from another project | ~/Downloads/TP Hotels - Discovery Jam.pdf (screen-level product IA; we stay at page-type level) |

FigJam nodes (verified 30 Oct; new: Used Equipment sitemap 212:3143, Academy sitemap 212:3211, Session 2 results 203:3086): Session 1 1:2 (profiles 3:18, journeys 5:75); Working Session 2 7:111; Sitemap as-is 24:320; Sitemap to-be v2 219:3143 (rebuilt 2 Nov, the old section 24:541 is gone from the board; card sort order: Contact, Crane rental, Projects, Equipment, About us, News; Sectors out of the menu); Home page hierarchy v1 220:3143; Initial IA hypotheses 32:635 (with "Since the sessions" column); How the site works 28:664; Inside the key sections 49:695; IA v1 how pages link 177:3099 (internal draft only, Sasha found it ugly and premature, NOT shown to the client); Brainstorms 125:2779 (Academy 125:2782, Used Equipment 126:2809); competitor boards 59:972, 60:1398, 62:1917, 63:2304, 64:2712.

### What the client has settled (CLIENT)
- Profiles "largely accurate" (26 Oct). Crane rental in the main menu: yes (Patricia). Rental only where Mammoet rents: Canada West and East, NL, BE, DE, Saudi Arabia, Denmark, Australia; no USA (Justin). Melbourne undecided.
- Industries: one global list, editors choose per country page (Justin, Patricia). Priorities for the global and the German site: Justin, asked on 29 Oct (answer not recorded).
- Requests go to the team with the right expertise, in any country; Mammoet works everywhere except Russia; Patricia is collecting the full list of offices.
- Cranes shown per market on rental pages: Justin's call, asked 29 Oct (answer not recorded).
- WhatsApp or chatbot: out of scope; Mammoet wants a cost first.
- Financial information as a section under About (26 Oct).
- Used equipment (Bram, 28 Oct): clear link from mammoet.com; region first by big Mammoet regions, about 3 machines from the region then the rest; language and region from location; location on every card; location and price on the card, details behind a click; short prefilled form (company + email or phone); reply within 24 h, CRM, compliance; search must find "LTM 1090" with a space; tech sheet PDF loses data; equipment pages on mammoet.com can ask about availability and link to used categories, no manual linking. Bram owes: locations list, GA buyer countries (14 months), feedback form.
- Store and jobs: separate sites, small links only (Patricia 27 Oct).

- Working Session 2 (29 Oct): "Project solutions" dropped, item is "Projects"; sectors leave the main menu (filters/tags + per-country flexible content blocks, no sector landing pages); crane rental not hidden anywhere, content per country decides emphasis (US shows projects); rental and projects not strongly separated; safety and sustainability inside About content; Investors under About, quiet; contact and locations linked; contact prominent (call us). Home page: big video/photo, project stories near you, "What do you need?" quiz entry, social posts instead of news, careers small, flexible campaign block, quick quote, one line on what Mammoet does. Not on the home page: used equipment, store, fleet by capacity, records/awards, news. Principles: never get lost, local first (Patricia, Justin accepted; devs say feasible), every page ends in a next step, motion only where it helps; AI findability to dev backlog.

- 30 Oct: Discovery document data updated with Working Session 2 (backups `discovery/competitor_analysis/figjam/backups/2026-10-30/`). Menu everywhere: Crane rental, Projects, Equipment, News and stories, About, Contact; sectors out of the menu. No tertiary profiles (job applicant, merchandise buyer) exist in the document or our FigJam; texts for Sasha's board were given in chat on 30 Oct.

- 30 Oct FigJam: Academy 125:2782 Sign up proposal 129:2869 now notes Annette's booking record (full booking with price and payment today; to agree what stays); Date/place/language proposal 129:2865 adds the certificate end date refresher idea. Session 2 card on crane rental updated: never hidden (29 Oct). Board state verified by script 30 Oct (every change listed in chat exists).

- 30 Oct FigJam: H1 to H7 (32:635) rewritten with the 29 Oct decisions (sectors out of the menu, local first, social posts on the home page, contact prominent, used equipment/Academy not on the home page, fleet as second-level page). The older 'Since the sessions' column stays next to them. Academy role cards 125:2788 / 125:2804 got facts from Annette's booking record and Patricia 29 Oct. Comments: our FigJam has 0 comments (checked via figma.com/api from her Chrome); Patricia's comments are on Sasha's own board, whose link Claude does not have; the Figma REST token in memory expired 10 Sep.

- 30 Oct: board export ~/Downloads/1111.pdf read; results (card sort order, home page column, principle votes) in `meetings/2026-10-29_working_session_2/notes.md` and on FigJam 7:111 section '6. Results, 29 Oct' (203:3086). Card sort order: Contact (with Locations), Crane rental, Projects (case studies), Equipment, About us (Safety, Sustainability, Investors), News. Still not seen: comments on Sasha's own board (ask for the link).

- 30 Oct audit: FigJam fixed: How the site works main menu card (77:3139/3142/3143, now teal, card sort order), 'unit' -> 'machine' on Omar cards (UE board and profiles 103:2954), Hotjar -> Content Square in the profiles intro 104:2837. Document v111: rental wording (page per market), Hotjar -> Content Square, card sort order in the menu row and status. Kept on purpose as history: the pre-session proposal card 7:160 and the card sort card 'Project solutions' 7:187 on the Session 2 board; Justin's 26 Oct quote about the Netherlands office in ia.json.

- 30 Oct FigJam Academy 125:2782 filled from the Annette recording: 4 + 4 Corrections stickies, role labels CLIENT, two stickies per step in the brainstorm boxes (boxes 260 px taller), new box 'Ideas for the Academy home page' (6 stickies), Top 3 note (not asked, time ran out), Sign up proposal marked rejected (sign-up stays in PlusPort), After the course proposal rewritten with facts. Used Equipment section moved down 260 px.
- Academy key facts: internal staff don't use the site; ~75% of external customers sign up online; enrolment is PlusPort (third party), different fields per course, Annette enrols by hand; course pages: key facts + enrol button on one screen, SOOB and Code 95 visible; ideas: self-managed carousel, academies by region, Dutch first + language option; warn that courses don't lead to a job.

- 30 Oct FigJam: NEW sitemaps for the other two sites (SOW: Discovery sitemap covers all three): 'Sitemap to-be: Used Equipment' 212:3143 (x 16400, y 0; Home, Category, Machine page, New stock alert, FAQ, About us, Request; from Bram + SOW) and 'Sitemap to-be: Academy' 212:3211 (below it; Home, Courses, Course page, Regions, Stories, Trainers, About; enrolment stays in PlusPort; from Annette + SOW). H6 updated with Annette. Internal IA draft 177:3099 moved to y 14800.

- 30 Oct: Discovery document v112 has the Used Equipment and Academy sitemaps (ia.json keys to_be_ue, to_be_academy; template renders them after the mammoet.com sitemap; backups in backups/2026-10-30b/). Checked in a render: no page errors.

- 30 Oct: speech for the design concepts presentation (prototype v1 to v7, then Figma, then mobile wireframes) in `meetings/2026-10-30_concepts/speech.md`. Source ~/Downloads/Concepts.pdf (20 frames). Mapping PDF page to version is Claude's guess, not confirmed by Sasha.

- 2 Nov FigJam: old sitemap section 24:541 was found deleted (not by a script of ours; cause unknown), rebuilt as 219:3143 in card sort order. Home page hierarchy v1 added as 220:3143, source text `discovery/wireframes/homepage_block_structure_v1.md`. How the site works: top bar, Home page and Industry page cards updated. H1 and H4 aligned with the card sort. Discovery document (v112) NOT republished: it still shows the older menu order and 'News and stories'; memory rule since 31 Oct: no artifact uploads unless Sasha asks. Sasha's journey PDFs (Desktop, 2 Nov) checked: 14 sticky changes listed in chat, status of those unknown until she re-exports.
- 2 Nov: prompt for Claude Design written, navigation (ribbon, panels, burger, footer, mobile) and low-fi home page, incl. 8 vs 11 block comparison and promo slots for Used equipment and Academy: `discovery/wireframes/claude_design_nav_home_prompt_2026-11-02.md`. One-row header with burger is a new HYPOTHESIS and differs from the top bar in sitemap 219:3143; if the client picks it, update the sitemap, How the site works and the hierarchy. Promo feeds not checked with developers.
- 2 Nov, journey validation: Desktop PDFs exported 12:54 are text-identical to the 11:19 export, so none of the 14 edits were in yet. New list of 25 sticky edits given in chat, it replaces the earlier one. New findings: Dana's Search proposal repeats behaviour, Dana's After contact proposal holds Contact content and the 24 h follow-up is gone, Omar's Navigate proposal has no capacity range or search fix, Omar's phone route is missing, AI findability still on Pieter Search and Claire Evaluate although 29 Oct moved it to backlog. Live check 2 Nov: used category cards show no location, but a country filter exists and home page New arrivals show location; SOLD listed and mixed prices confirmed; rental page lists USA; 4 contact choices. Not re-checked live: NL + onshore wind zero cases, 6 clicks, case pages without next step, menu behaviour, LTM 1090 search.
- 2 Nov, journey edits narrowed at Sasha's request: only session inputs count (26, 28, 29 Oct and Patricia's comments). Final list in chat: 14 content edits plus 4 cleanups. Dropped: Forrester and deck label changes, live site wording on Omar's card, unit to machine, Dana Search rewrite, moving Dana's After contact text to Contact and the 24 h card, stock alert sign-up sentence, phone stays visible. 'On a phone' on Dana's card stays, Sasha says it is not a hypothesis.
- 2 Nov: low-fi wireframes built by Claude, not Claude Design, after re-reading the full Working Session 2 transcript and checking video frames (audio cannot be heard): `discovery/wireframes/mammoet_nav_home_wireframes.html`. Ribbon, ribbon panels, burger, footer, mobile, 8 home sections, 8 vs 11 comparison, questions. Local only, not in Figma. Open: transcript line 'Niels ... underneath About Us' may mean News under About us, while the board keeps News as its own card. Burger holds the five left-out cards; this differs from the top bar in sitemap 219:3143.
- 2 Nov: Claude Design output ~/Downloads/mammoet-nav-home-v2.zip uploaded at Sasha's request to wireframes file pLoAnTJWimV5vfY6CoaDbS, new page 89:2 'Nav and home wireframes v2 (2 Nov)': 90:2 ribbon, 91:2 panels, 92:2 burger, 93:2 footer, 94:2 mobile nav, 95:2 home desktop, 96:2 home mobile, 97:2 page length, 98:2 confirm. 48 icons rescaled, Sectors line on mobile moved to its own row, 96:2 cropped to 390. Open: Sasha finds ribbon plus Menu button strange; it comes from our brief, not decided yet. Recommendation given: thin top bar on desktop, burger on phone only.
- 2 Nov, second zip with the same name: desktop header is now two rows (thin top row with Used equipment, Academy, Careers, Store, Search, location; main ribbon with Contact button), no desktop burger. Page 89:2 updated: 102:2 ribbon, 103:2 panels, 104:2 Academy open, 93:2 footer, 94:2 mobile nav, 105:2 home desktop, 96:2 home mobile, 106:2 page length, 107:2 confirm. Old 90:2, 91:2, 92:2, 95:2, 97:2, 98:2 removed. Burger only on phones.
- 2 Nov: Sasha rejected the result in page 89:2: two strips, no chevrons, sections of different heights, section content unclear because the brief allowed only placeholders, no Menu button variant. New correction brief given in chat: variant A one ribbon with More and chevrons, variant B Menu button only, every home section one height, example content from the calls. Figma not changed yet; waiting for the next Claude Design zip.
- 2 Nov, third zip: page 89:2 now holds 110:2 header A, 111:2 header B, 112:2 panels A, 113:2 menu open B, 93:2 footer, 94:2 mobile nav, 114:2 home desktop, 115:2 home mobile, 116:2 page length, 117:2 confirm. Old frames removed. Still missing from this zip: Mammoet in [country] row above the footer and question 7. Frame 113:2 shows the Used equipment tile twice.
- 2 Nov: FigJam hypotheses 32:635 updated at Sasha's request: intro, H1, H2 since-card, H4, H5, H6. Header stays open (top bar, More or Menu). Sitemap 219:3143 and How the site works 28:664 NOT updated yet, they still state a top bar.
- 3 Nov: all hypotheses H1 to H7 rewritten at Sasha's request, one final text in three places: `discovery/ia/hypotheses_final_2026-11-03.md`, `discovery/competitor_analysis/figjam/ia.json` (backup in backups/2026-11-03/, Discovery document NOT rebuilt or published), FigJam 32:635. The Since the sessions column on the board was merged into the cards and removed. Sitemap to-be still has the top bar line; Sasha's own board PDF is the old v1.
- 3 Nov: FigJam sitemap 219:3143 finalised: top row now orange and neutral (place to confirm), legend adds orange, counts removed (Case studies, News), Industrial solutions as on the live site, Fleet by capacity second-level page, Safety and Sustainability under About us, Investors, financial information. Discovery document v113 hypotheses are new, but its sitemap is still the old order. How the site works 28:664 still says Top bar.
- 3 Nov: sitemap 219:3143 additions at Sasha's request: Contact easy to reach; Projects links to Used equipment, Academy and Store; Academy only where courses exist in the top row; Resources under News (place to confirm); new Footer row with Legal pages. Discovery document sitemap not updated.
- 3 Nov: final IA set rebuilt in Sasha's file WWd6biMDvKPI24edR5bdaH (Mammoet - Discovery), page IA 75:9920: sitemap 154:237, hypotheses 155:237, Used Equipment 156:258, Academy 156:326. Old sections there kept (Sitemap to-be v0 151:7545, How the site works 100:3233 not updated). Her PDF 'Sitemap to-be v1: after Working Session 2' is in no section of this file, source unknown. Our board: hypotheses got the facts from the removed white cards; How the site works top card orange; UE and Academy 'Links in' say header. Discovery document v114 published with new sitemap order. 'Top bar' on UE and Academy sitemaps is each site's own bar, correct.
- 3 Nov: sitemap audit against transcripts: Bram and Annette read in full, Session 1 by site-related lines (about 60%), Working Session 2 in full on 2 Nov, Patricia's deck and client feedback. Status: structure ready to share as a proposal, not client-approved. Small gaps not yet added: launch scope global plus Germany (Patricia, 26 Oct, 'I believe'), Locations as a map (deck p. 23), Academy PlusPort sign-in for certificates (Annette), Justin's priority sectors per region still owed. Bram did say 'ask a quote or ask availability', so 'Ask about availability or a price' is client wording.
- 3 Nov: the three gaps added on both boards (219:3143, 212:3211 and 154:237, 156:326) and in the Discovery document: launch scope global and Germany to confirm, Locations as a map, Academy PlusPort sign-in. Justin's priority sectors per region still owed by Justin.
- 3 Nov: sitemap wording pass on both boards and document: 'details still to work out', 'Too many steps, in Mammoet's own terms', 'New sectors have no place in the menu', 'Data centres, not in the menu today' with no red outline, because the page exists on the site. Pain card names elsewhere (profiles, journeys) keep the old wording. Hypotheses unchanged.
- 3 Nov: wireframes file frame 113:2 (variant B menu open) edited: Equipment column has Cranes, Transport, Special equipment, Fleet by capacity plus the Used equipment promo; right column has a plain Used equipment link instead of the duplicate tile; footnote and title cleaned. Sasha's copy in the Concepts file and on her board is separate and not changed.

- 4 Nov: Justin's concepts feedback (email 2 Nov, call 3 Nov) written up in `meetings/2026-11-03_concepts_feedback/notes.md`. Designer brief for home page and navigation given in chat in Ukrainian. Updated designs with Loom due end of Friday 6 Nov; Justin replies before Monday 9 Nov midday.

- 4 Nov: wireframe of the home page and navigation on the brand book grid, built from Justin's feedback, Working Session 2, hypotheses and sitemap: `discovery/wireframes/mammoet_home_nav_wireframe_2026-11-04.html` (local only, desktop and phone, hero A and B, grid and notes toggles; `.claude/launch.json` serves it). Not shown to the client. Figma: wireframes file pLoAnTJWimV5vfY6CoaDbS, new page 138:2 'Home and nav wireframe (4 Nov)': 139:2 home desktop with notes, 147:2 home phone, 148:2 menu phone, 140:2 hero B, 141:2 sticky header, 142:2 to 146:2 menu open per item. Layers are plain frames and text, no components. Font in Figma is Helvetica, not Helvetica Neue LT Pro.

### Open work, in order
1. Deliverables due 30 Oct 14:00 to 15:00 (see Where we are). Then update the sitemap (v2), FigJam boards and the Discovery document with the Working Session 2 decisions. Academy session: get the recording and write it up.
2. Problems → Improvements → Value boards (Sasha's 1.pdf to 4.pdf): one pass after Session 2, list of known changes is in the History log entry "29 Oct: Problems → Improvements → Value boards".
3. Journey Question rows (Pieter, Dana): Sasha recolours them grey with label USER VIEW.
4. Final sitemap and home page block structure for 2 Nov; readout 3 Nov.
5. Developer answer on location detection, content tagging and search scope: not recorded.

### How to work with Sasha (short)
- Chat in Ukrainian; client text plain English, no em dashes; no AI phrasing; speeches in Patricia's style (why we ask, direct question by name, concrete example; no board instructions read aloud). Memory: feedback_speech_patricia_style.md.
- When she asks "what do I change", give exact sticky-by-sticky text only, no extra advice, no replies to clients unless asked.
- Never show unverified facts. Never re-ask what the documents settle.
- FigJam: change only when she asks. Upload to Figma only exactly what she names.
- Keep this file current after every important step.

## History log 26 to 29 Oct (raw, chronological; START HERE above overrides it)

**Next up:** Both brainstorms on Wed 28 Oct, two separate meetings (Used Equipment, then Mammoet Academy; per Anya's plan, Day 8), agendas to prepare on 27 Oct; Session 2 Thu 29 Oct (menu card sort, home page, principles, sitemap to-be). Session 2 script does NOT exist yet; it was removed from the kit on purpose, to be written fresh. Final sitemap 2 Nov, readout 3 Nov.

**Session 1 (26 Oct) script = workshop kit**, artifact https://claude.ai/artifact/Djfy811fM8cf9PWCqMBC4F (v65), file `discovery/workshops/workshop_kit.html`. Only Session 1 is in it. Spoken text in English inside boxes; notes for Sasha in Russian (her request); no Ukrainian sections left. Participants: two people, Justin and Patricia (Sasha named them; confirm). Timing checked at ~85 min:
- Welcome 3: agenda, "timing may shift"; no labels talk here.
- Market 7: follows Sasha's own canvas "Where Mammoet's market is going" (not in our FigJam file): "We started with research into your industry, it helped us answer four questions" → rows 1–4 (yellow = found; grey hypotheses NOT read per row, they come together in Our proposal) → Competitors we studied (Sanghvi explained in detail) → Segments (why the table exists: it decides menu order and which projects open each sector page) → Trends (short) → Our proposal (4 parts; Segments = chosen menu order). AI: on-site AI search/assistant is outside scope, said once at first mention as a later-phase option. IC100 explained once. No SHV explanation (they are employees).
- Five market questions are sent BY EMAIL after the session (text kept in the kit).
- Profiles 18–19: bridge "industry research shaped the profiles" → labels explained (Client/Checked/Research/Hypothesis) → 30-second tour per profile → 6-min silent writing, Justin and Patricia split the four → one by one. Notes go on yellow stickies next to the card, not in the card.
- Priorities 20: explain the cards and why first, then per round overview → how to vote (E, +1 stamp, 5 votes per person per round in total, two on one card allowed) → vote 5 min. Goals first, pains second (as on the board). Shared cards: vote once. Ties: ask "of these two, which comes first?". Black Problems → Improvements → Value boards are NOT shown in Session 1.
- Journeys 28: one pass per journey; each step = Today / Our proposal / Ask; words "units" replaced by "machines".
- Next steps 2: as said in the session; NOTE both brainstorms are actually on 28 Oct.

**New client data 27 Oct:** `~/Downloads/Form submissions.xlsx` (contact form exports): Canada West 61, Canada East 37, Benelux website 961, Chile landing page 12, MUE (used equipment) Request a quote 2,687 rows with city, country and remarks. Parsed text in the session scratchpad (`xl/all.txt`). MUE: top countries India, Canada, USA, Australia, UK, UAE, Iraq, Chile, NL, Poland; ~1,900 have remarks, ~1,200 ask for a price/quote, ~240 about shipping, ~190 if still available, ~150 photos. Session 1 recording: Bluedot https://app.bluedothq.com/preview/6adf6bcf0c1a92d3007e19f3 (read via Chrome; summary file in scratchpad bluedot_ws1_summary.md).

**Session 1 outcomes (Bluedot transcript, read 27 Oct):** profiles "largely accurate". Justin: Sarens is the only global rival and about half Mammoet's revenue (IC100 is self-reported, "unreliable"); CEVA/Fagioli global but small in this field; otherwise "local heroes" (Barnhart and Bigge in North America, Wagenborg NL, Ainscough UK, Felbermayr Central Europe). India and China: only the biggest cranes. Wants navigation by visitor country showing that country's segments (Austria no nuclear; Australia almost only mining); will send priority segments per big region. Patricia: agree global industries, then CMS editor sets industries per country page; feasibility to check with tech. Core problem in Justin's words: the site shows everything worldwide, local visitors feel it is too big and call a local hero. Pieter: long relationships but buyer teams change and get younger; sales assume clients will call; be easy to find, especially via AI; clients revisit case studies; brand should build preference. Dana: two rental groups (short-term recurring; big energy clients on 3–5 year MSAs with 20–30 cranes and an on-site office); NO crane rental in the USA; add Denmark and Australia to rental markets; countries without an office (Finland, Hungary, Romania) go to the Dutch office; most customers phone known contacts; phase 1 = new customers find Mammoet and phone; phase 2 (next year+) online booking linked to planning tools; priority rental markets Canada (West, East) and NL/BE (refineries cut demand); per-country crane availability wanted this year, Patricia checks V1/V2; Benelux Crane Configurator removed from main scope, to revisit; WhatsApp/chatbot expected, Justin checks what it takes to bring into scope. Omar: dealers buy and resell (e.g. "Crane Monsters"); shipping cost decides; machines come from Canada, NL, BE, DE, Saudi, Australia and go e.g. to Mexico, South America; no stats; Omar journey skipped, to cover 28 Oct with Bram (Used Equipment). Claire: nothing on site; investors know Mammoet from headline projects and see it as hit-or-miss; show stability (rental, long contracts, region and sector mix); content must be picked up by AI; SHV is secretive, Mammoet wants to publish its own chosen data; propose a financial information section and show a competitor with a standalone IR menu. Voting: Justin "proof it works in that country" (e.g. Chile) matters most; pains stressed: rental hidden, no local content, case studies without call to action. Break was dropped. Our action items: update profiles and journeys and share; follow-up with 5 questions; maybe stats questions; IR example at wireframe level. Anna: summary Tuesday, agendas for 28 Oct, Session 2 agenda.
**Client notes on Sasha's board (from her PDF exports ~/Desktop/Mammoet - Discovery1.pdf and 2.pdf; full text in `discovery/workshops/session1_results/board_text_extract.txt`):**
- Pieter, Not quite (Patricia): roles vary a lot, people from many departments contact us, not only engineers. Sales take for granted they will be called and underestimate local heroes; few invest in new relationships. Missing (Justin): people change, or just want information, or click via LinkedIn. Markets (Justin): North America, Canada, South America, Middle East, Europe, Japan, Singapore, Australia.
- Dana, Not quite: Justin: also long-term contracts with companies like Shell (3 or 5 years) to support a refinery, longer lead time. Patricia: they don't choose alone but in a team. Justin: not USA, USA is only projects. Missing (Justin): Australia, Denmark.
- Omar, Not quite (Patricia): role: dealers as well. Depending on where the equipment is located, the sale cannot happen to some specific countries.
- Claire, Missing: Justin: position Mammoet as stable (large stable crane rental income, project work worldwide, several sectors and geographies), not hit or miss relying on huge projects. Patricia: hard to measure, nothing for investors online, maybe only About us.
- Journeys notes: Pieter: future AI for adding languages; consider regions instead of countries (e.g. Europe); prioritise cases from the visitor's country (Patricia); chatbot/WhatsApp; add website leads to the CRM as marketing leads (Patricia). Dana: rental entry yes, but only in countries where it's offered; "YES!" to rental in main menu (Patricia); chatbot or WhatsApp; Anya: Crane configurator?. Claire: About us content should be better; sustainability too (called Environment on the site); maybe an investor relations email address, nothing fancy. Omar journey: no notes (skipped).
- **Vote count (from the PDF, 2 voters, one used fire stamps, the other +1):** Goals: Search in plain words 2 (Pieter), One quick quote 2 (Dana); 1 each: Proof near me, The right person early (Pieter), Nearest branch, Right crane near me (Dana), Full specs (Omar), Facts in one place (Claire). 0: Proof I can forward, Know when they answer, Near me first, A price fast, Trust the listing, ESG and safety figures, Reports. Pains: both voters agreed on Long way in Mammoet's words, The menu confuses (Pieter), Rental is hidden, Nothing local on rental (Dana); 1 each: Dead end on cases (Pieter), Nothing for investors (Claire). No pain votes for Omar; the Everyone card got none.
- Votes: Missing goal stickies "Localization is important", "CTAs".

**27 Oct, done in our FigJam (3:18), at Sasha's request:** profile cards updated from Session 1 (green bar = changed row, for Sasha to copy to her board). Pieter: Role, Markets, Finds us via, new row Risk. Dana: Path, Markets (no USA; + Denmark, Australia), Decides with (In a team), Finds us via, Why it matters (priority Canada, NL/BE). Omar: Role (+dealers), Markets (sources + worldwide buyers from form data), Needs (+shipping and country rules; unit→machine). Claire: Needs (+sustainability), Wants to (+IR email), Why it matters (stable company). Rows re-stacked; sections below moved down 467 px. personas_v2.json / document NOT yet updated.

**27 Oct, Patricia note:** two extra tertiary audiences, no deep dive: merchandise buyers (store.mammoet.com) and job applicants (jobs.mammoet.com). Both are separate websites with their own CMS, out of scope. She wants a small home page prompt: interested in Mammoet merchandise / applying for a job? Fits H6 and deck p. 23 (buttons to used equipment, careers, store). To do: short tertiary block in profiles; small links in home page hierarchy and sitemap to-be (external).

**Home page wireframe (27–28 Oct):** Sasha gives it to Claude Design, no visual attachments (own visual approach). Full prompt: `discovery/wireframes/claude_design_full_prompt.md` (three versions A local first, B need first, C content first; brief, research, Session 1, marketing feedback xlsx + deck, rules, patterns appendix). Sources: `homepage_structure_draft.md`, `research_inputs_patterns.md`. Agendas for 28 Oct were sent as text in chat (Academy 11:15 with Annette, Used Equipment 15:00 with Bram). Annette's own Academy page mock-up: `client_docs/Academy training page mock-up (Annette) 2026-10-20.png`.

**Claude Design wireframes imported (28 Oct):** Figma design file https://www.figma.com/design/pLoAnTJWimV5vfY6CoaDbS (Habitat team), one page, 10 frames: A local first, B need first, C content first, D light index (desktop 1:2,3:2,5:2,7:2; mobile 2:2,4:2,6:2,8:2), header and mega menu 9:2, comparison 10:2. Source zip ~/Downloads/mammoet-wireframes-html.zip.

**28 Oct prep done:** FigJam section 'Brainstorms, 28 Oct' (125:2779) under Session 2: Academy 125:2782 (two role drafts, 5-step journey with empty rows, slot for Annette's mock-up, 3 HMW, Top 3) and Used Equipment 126:2809 (Omar card clone, journey clone, form data card, 3 HMW, Top 3). Kit v66 has spoken scripts for both (#ac, #ue).

**Wireframes v2 (28 Oct):** Figma pLoAnTJWimV5vfY6CoaDbS, page 0:1 'Home page wireframes v2 (28 Oct)', v1 deleted. Frames: header/menu 18:2, comparison 16:2 (text overflows its box, not fixed), A 20:2/23:2, B 24:2/17:2, C 25:2/19:2, D 26:2/14:2 (mobile resized to 390). Academy brainstorm board has an 'Our proposal' row per step. Kit v69: Session 1 script removed; 28 Oct scripts are Today / Our proposal / Ask per step.

**Wireframes v2 final (28 Oct):** Figma pLoAnTJWimV5vfY6CoaDbS, one row: header+mega desktop 58:2 (mega panel re-laid out with CSS grid, nav aligned), header mobile 55:2, comparison 60:2, A 28:2/34:2, B 35:2/36:2, C 37:2/40:2, D 41:2/50:2. Icons: SVG viewBox 0 -960 normalised before import, then oversized icon groups rescaled into their boxes. Fixed HTML in session scratchpad wf_v2fix/. Brainstorm board: Academy roles, mock-up note and proposals expanded; Used Equipment copy no longer says 'we go deeper with the Used Equipment team'.

**28 Oct, brainstorm rebalance (Sasha: it was a workshop, should be a brainstorm):** both FigJam sections now have '1. Introductions', shorter validation (who 5 min, steps 10 min, framed 'what gets in the way?'), an 'Ideas for this step' row under every journey step, brainstorm 20–22 min, Top 3 4–5 min. Kit v70 matches.

**Brainstorm board final (28 Oct):** minutes back to the sent agenda (Academy 3/7/12/15/3; UE 3/7/15/5/10/2). One brainstorm zone per section under the journey steps, headed by the agenda item, HMW questions as prompts, extra column 'Link from mammoet.com', light grey boxes. Roles: one 'Corrections' zone each. Academy has no 'What really happens' rows; UE keeps them (agenda promises it). Kit v74 matches.

**Kit v75:** added 'How to read' explanations for newcomers (Annette: Hypothesis label, Corrections, steps, orange ideas, grey idea boxes; Bram: Secondary, Client/Checked/Hypothesis labels, Corrections, journey rows Touchpoints / Today / Our proposal / What really happens / ideas; form card asks what an ideal quote request should contain). Patricia attends both and already knows the material.

- 28 Oct kit: notes are NOT taken live. Bluedot records; the team fills the board (Corrections, What really happens, brainstorm boxes) after each call. Intro line: "There are no wrong answers. It's a conversation, so just tell us what you think. We'll write everything up after the meeting." Card explanations now say everything on the board is our hypothesis, steps included.

- 28 Oct: Academy session (11:15) CANCELLED, Annette did not show. To be rescheduled; kit section #ac and board 125:2782 stay ready. Used Equipment at 15:00 goes ahead.

- Kit v90: all Russian side notes removed for good. Kit = spoken English script only.

- 28 Oct FigJam: UE row "What really happens? Your input" REMOVED for good (confusing; the agenda question is asked aloud per step, answers go into the journey cards after the call). Brainstorm boxes in both sections now carry step-name labels (158:2878-2888). Quote form card second question = "What should a buyer tell you in the form, so you can give him a price quickly?". Kit v91 matches.

**28 Oct evening, prep for Working Session 2 (29 Oct 17:00 to 18:30; Anya organiser; Justin, Patricia, Sasha, Victor, Pavel; Alexandra declined). Academy session with Annette also on 29 Oct (rescheduled), agenda unchanged.**
- Used Equipment session with Bram happened 28 Oct 15:00. Notes from the Bluedot transcript: `meetings/2026-10-28_used_equipment/notes.md`. Patricia asked that Bram does not receive the notes.
- FigJam (zvXp9uctSMhiQILQNu3GGk), all done at Sasha's request:
  - Session 2 board 7:111: agenda now 90 min matching the sent agenda (What we changed after Monday / IA and navigation / Home page hierarchy / Design principles / Next steps). New section "1. What we changed after Monday" (8 CLIENT stickies from 26 and 28 Oct). Section 2 renamed "IA and navigation"; proposal sticky 7:160 now lists the same 7 menu items as the sitemap; 3 orange QUESTION stickies (country or region; rental or projects first by country; which countries get a page); card sort +Store, +Locations. Section 3 "Home page hierarchy": 23 candidate cards (11 new; Rent a crane and Used equipment now CLIENT), 5 votes each, then place in First screen / Further down / Not on the home page. Section 4: +3 CLIENT principles (easy to find for AI; show where it is before the click; a request takes seconds).
  - Sitemap to-be renamed v1 (24:541): rental markets fixed (no USA, +Denmark, +Australia), page per market, cranes per market "to confirm"; industries "global list, editors choose per country"; Equipment "ask about availability", "Used equipment by category"; Projects "equipment used, linked", filter by region; Contact "no office: Netherlands office"; local layer text updated.
  - Hypotheses 32:635: column "Since the sessions on 26 and 28 Oct" with evidence stickies for H1, H2, H3, H5, H6, H7.
  - How the site works 28:664: location layer, search (model numbers), country tag (big regions), equipment page link (used by category or ask availability).
  - Brainstorms 125:2779 moved to x 6650, y 7613 (it overlapped the hypotheses). Used Equipment board: Bram's corrections in the Corrections zone (8 stickies) and his ideas in the brainstorm boxes per step and in Link from mammoet.com. Journey cards themselves NOT rewritten (After contact is now known: reply within 24 h, CRM, compliance).
- Open: personas_v2.json / Discovery document not updated with Session 1 or Bram input. Bram owes: locations list, GA buyer countries (14 months), feedback form. Sasha owes Bram questions via Patricia. Dev question on location detection and search sent by Sasha (text in chat, 28 Oct).

- 28 Oct night: profile cards in Session 1 profiles 3:18 updated from both recordings. Pieter: Role (no "people"), Needs -> CLIENT (proof in his own country), Why it matters (+ preference for Mammoet). Dana: Needs and Wants to -> CLIENT (phone first; online booking later). Omar: same rows as the brainstorm copy 126:2813 (Bram). Claire: Finds us via -> CLIENT (headline projects), Needs (+AI tools), Why it matters (+own chosen figures). Omar journey on the UE board: Search touchpoint, After contact touchpoint and Today -> CLIENT, proposals marked "Bram agreed", Moment that matters -> CLIENT. Kit v93: new Working Session 2 script (#ws, 90 min), Academy moved to 29 Oct.

- 28 Oct night: Discovery document v106 published (https://claude.ai/artifact/VyTA6xkKmhtMoR8PC2wiLq). personas_v2.json, journeys.json, ia.json updated from Session 1 and Bram; template got optional fields (row source, proposal_src, since on hypotheses). Changed items carry green CHANGE NOW flags (Profiles 27, Journeys 19, IA 19). Backups and edit script in the session scratchpad (docbackup/, apply_sessions.py). Rendered and checked: no script errors, all tabs load.

- 29 Oct: Problems → Improvements → Value boards (Sasha's board; PDFs ~/Downloads/1.pdf Pieter, 2.pdf Dana, 3.pdf Omar, 4.pdf Claire) are NOT updated yet, on purpose. After Working Session 2: one pass with all decisions from 26, 28 and 29 Oct, shown at the 3 Nov readout; the Measure column feeds Anna's metrics setup (from 3 Nov). Pending items already known: Pieter form routing by expertise (Patricia 28 Oct), industries per country, equipment pages "ask about availability"; Dana rental page per market (not one page), cranes per market = Justin's call; Omar 4 cards to CLIENT (Bram) + 3 new rows (search LTM 1090, tech sheet PDF, link from mammoet.com equipment pages); Claire "page" -> "section".
- Journey Question rows (Pieter, Dana): Sasha moves them to grey, label USER VIEW, legend line "Grey: the questions in his head. Our reading of the profile, to help design. Nothing to confirm."

- 29 Oct: new FigJam section "IA v1: how pages link" 177:3099 (x 16400, y 0): cross-link diagram of page types with labelled arrows (CLIENT grey solid, HYPOTHESIS orange dashed), legend incl. red outline = not on the site today, dashed = separate site. Sitemap to-be v2 219:3143 (rebuilt 2 Nov, the old section 24:541 is gone from the board; card sort order: Contact, Crane rental, Projects, Equipment, About us, News; Sectors out of the menu); Home page hierarchy v1 220:3143: red outlines on new items. Sasha found the diagram ugly and premature: NOT shown today, removed from the kit; keep only as internal draft. Today = sitemap v1 + menu, home page hierarchy, principles. Inspired by the TP Hotels IA (screen-level product IA; we stay at page-type level, sections only for the home page).

- 29 Oct, Session 2 reshaped to the three calendar topics (IA/navigation, home page hierarchy, design principles), 90 min with Justin and Patricia only deciding: welcome 3, what changed 2 (spoken, cards for reference), menu card sort 20 + questions 10, home page 30 (5 votes each -> one ranked column "Top to bottom" with a red "First screen ends here" line -> rest to "Not on the home page"; based on NN/g Scrolling and Attention 2018 and the Sparkbox priority guide), principles 10, next steps 5, buffer 10. Sitemap is NOT shown today (it would bias the card sort).

- 29 Oct: D menu screens (~/Downloads/mammoet-D-menus.zip, 6 files) uploaded to the wireframes file pLoAnTJWimV5vfY6CoaDbS, page 62:2 "Home page wireframes v3 (29 Oct)": 63:2 menu 1 closed, 65:2 open, 66:2 second level, 67:2 menu 1 phones, 68:2 menu 2 phones, 69:2 menu 2 search panel. Icons fixed (viewBox normalised + 110 icon groups fitted). Only these six; Sasha wants nothing else from v3 uploaded.

**28 Oct meetings:** Mammoet Academy x Habitat 11:15–12:00 with Annette Hack-Vermeij (Academy) and Patricia; Mammoet Used Equipment x Habitat 15:00–15:45 with Bram van Stiphout (Used Equipment) and Patricia. Habitat: Anya (organiser), Sasha, alexandra@, vic@; FR team: Pavel Mikhailau. Agendas go to Patricia in chat, she forwards.

**Facts fixed on 26 Oct:** transformers 50 to over 200 t (Breakbulk 22 Sep 2026); "100 to 400 t" had no source, fixed in industry.json and the document (v105); Sasha's own canvas still needs it fixed by hand. 28 Oct is a Wednesday.

**FigJam rule:** change the FigJam file only when Sasha asks. On 26 Oct she asked for: journeys cards rewritten for clarity (5:75, 42 cards); profiles board rebuilt (3:18). Open, waiting for her word: empty stickies in Missing zones; old intro text 104:2837 on the profiles board (mentions Hotjar and 5 minutes); "(SHV owns Mammoet)" on card 20:643; "unit" wording on Omar's cards.

## 00. Latest state (25 Oct 2026)

### Where everything lives
- **Discovery document** (internal, private artifact, version 100): https://claude.ai/artifact/VyTA6xkKmhtMoR8PC2wiLq. Tabs: Industry, Draft user profiles, Journeys, Information architecture (was "IA", then "Initial IA hypotheses"; opens with a 5-part contents list), Competitors, 5 competitor boards, Tone of voice. Standalone copy with images: `discovery/competitor_analysis/figjam/Mammoet Discovery Boards.html`.
- **Data files** (edit these, never the HTML): `discovery/competitor_analysis/figjam/` → `industry.json`, `personas_v2.json`, `journeys.json`, `ia.json`, `boards/*.json`.
- **Build**: `cd discovery/competitor_analysis/figjam && python3 build/build.py`, then publish `mammoet_discovery_boards.html` to the artifact URL above. Template and frozen data: `build/board_template.html`, `build/base_data.json` (recovered 25 Oct from the published page; the old builder lived in a temp folder that got wiped). `build/check_marks.py` lists the green "CHANGE NOW" frames per tab.
- **Change markers in the document**: green frame "CHANGE NOW" (`chg2: true` in the JSON) = what Sasha must still copy to her own FigJam board. Remove the flags before anything goes to the client. Red frames inside "Inside the key sections" are NOT change markers; they mean "on the site today, and it breaks".
- **Our FigJam** (file zvXp9uctSMhiQILQNu3GGk, Claude's working board; Sasha copies sections to her own board): Session 1 1:2, Session 2 7:111, Sitemap as-is 24:320, Sitemap to-be v0 24:541, Initial IA hypotheses 32:635, IA v0 how the site works 28:664, IA v0 inside the key sections 49:695, competitor boards with screenshots: Wagenborg 59:972, Sarens 60:1398, CEVA/Fagioli 62:1917, Barnhart 63:2304, Sanghvi 64:2712.
- **FigJam is in sync as of 25 Oct evening**: H1–H7 in 32:635 hold the validated texts (no "Where" lines). Every "Patterns for Mammoet" row on the five competitor boards now has a screenshot with a one-line caption beside it (39 images: Wagenborg 8, Sarens 10, CEVA 6, Barnhart 8, Sanghvi 7; CEVA "translated URLs" and Sanghvi "placeholder leftovers" have no picture, by design). Pattern shots live in `shots/patterns/`; capture scripts `build/pattern_shots*.py`; mapping row → image → caption in `build/pattern_map.json`. If the Figma connector drops, `/mcp` → plugin:figma:figma → Reconnect, then re-dial it in the session.
- Live re-checks 25 Oct: Wagenborg has 12 cases (not 13; fixed), 9 locations incl. Hörstel-Dreierwalde (correct), "BEL ONS" hero button (correct). Sarens' guided rental form still exists, but only as a pop-up behind the yellow RENT EQUIPMENT image on the rental page. Sanghvi's "Caption 1 to 4" placeholders are in the page code but not shown on screen; wording fixed on the board and in FigJam.

### Decisions taken 22 to 25 Oct (do not reopen)
- Used equipment and Academy stay separate sites (SOW: own theme and navigation; their pages are Stage 4). We never propose merging; we only make the link from mammoet.com visible. The Equipment page already has a good "Looking for used equipment?" block with a description; the problem is position (far down) and the menu link (under About us), not missing copy.
- No online ordering or purchasing of rental. Rental = visible entry, nearest branch, phone, short quote request to the branch.
- Crane rental proposal: one rental page where the visitor picks a market or gets it suggested (not seven separate pages). See concern 2 below.
- Value for Mammoet field: plain two-sentence wording per profile; Desired action ends with what Mammoet gets.
- Journey stages are standard phases, same for all profiles, with a one-line subline per profile: Search, Navigate the site, Check it is local, Evaluate, Contact, After contact. Claire has 4 (no Check it is local, no Contact).
- Industry tab: duplicate blocks "What we found" and "Market structure" removed and merged into "Industry research: four questions we answered" (yellow Answer + grey For the site). Every section opens with a "Why it matters" line.
- Questions for you (Industry): five cards: Real rivals, Lead sectors, Regions, Rental, Used equipment. The Monday email carries 13 people-focused questions; sitemap, form and filter questions go to session 2 (29 Oct); the used equipment buyer question goes to the 28 Oct team.

### Initial IA hypotheses, validated 25 Oct against primary sources
Sources read in full: kickoff transcript (`meetings/2026-10-19_kickoff/transcript.md`), Patricia's deck (`client_docs/Mammoet.com website update.pdf`, 28 p.), marketing feedback (`client_docs/Mammoet.com consolidated feedback v2 ...xlsx`), SOW facts (section 4), our live-site checks 20 to 23 Oct.
- H1 Lead with what people need, sectors as a way in. Patricia feedback ("Do you want to rent a crane? Do you need project support?"), Justin feedback (build around what customers try to achieve, not internal structure), Damira (core services under About us), Jana (growth markets need an entry).
- H2 One site for all countries, with a suggested location. Justin 20:11 (preferred routing, not landing pages per country), 23:35 (not 150 countries); Patricia 22:28 (Chile page brought form fills; earlier text wrongly gave this to Justin, fixed); Patricia feedback ("we assume you are in the Netherlands, is this correct?").
- H3 Every case leads to a local contact. Justin and Damira feedback; checks: 12 of 12 case pages no contact block, 1 of 12 links equipment, 27 of 27 service pages show no cases, country filter lists every country.
- H4 One stream for projects, news and stories. Damira (news buried under About us, connect to industries/services/regions), David (publish almost daily, should reach the site).
- H5 A short way to the right person. Patricia feedback (too much clicking), deck p. 9 (info@), Jana (visitor must know crane vs heavy lifting), checks (5 to 6 steps, no rental option), deck target (copy + follow-up in 24 h).
- H6 Used equipment and Academy stay separate, with clear links. Patricia feedback (used equipment, jobs, shop as smaller second-level questions), deck p. 23 (buttons to used equipment, careers, store), check 23 Oct, SOW.
- H7 Equipment pages work as proof. Deck p. 21 (key facts, links to cases and industries), Damira (filter by type, capacity, application), checks 23 Oct (capacity only in description text, no case links; service pages already link to equipment 24 of 27).
"Where" lines removed from all hypotheses so they read without the diagrams.

### Concerns still open (tell Sasha before she presents)
1. Size message: deck p. 21 wants "the world's largest fleet" said on the site; our industry finding says size alone does not set Mammoet apart (IC100: Sarens within 1%). Reconcile as: size as proof on equipment pages, not the lead message on the home page. Not yet agreed with the client.
2. Rental pages: the deck's target flow (p. 6, 8) shows a "Crane Rental Netherlands" page in Dutch with cranes available there. Our one-page-with-market-picker must still give each market its own address and, where possible, its own language. Cranes per market depends on fleet data the deck itself doubts ("Perhaps we cannot have the exact equipment available per country").
3. Personalisation/location layer: SOW says regional behaviour is "agreed during the build"; localisation tested on 2 locales, Arabic excluded. Do not promise languages.
4. Investors page (Claire, Financial information): in the deck, not in the SOW. Internal scope flag; do not raise with the client.
5. Chatbot, AI search, crane configurator, CRM routing: client wishes, not in SOW. Keep out of the hypotheses.
6. Lead sectors order rests on the SHV annual report via our industry research; not re-read on 25 Oct.
7. Sarens board "Overall perceived quality" says "a broken mobile layout and an empty desktop project page", which contradicts its own Mobile block. Proposed fix sent to Sasha, not applied.

### Still to do
- Copy green-marked changes to Sasha's FigJam board, then clear `chg2` flags (`build/check_marks.py` shows 23 left on 25 Oct).
- DONE 25 Oct: H1–H7 updated in FigJam; pattern screenshots placed on all five competitor boards.
- DONE 25 Oct: "How the site works" (ways to get around, shared tags, page types and links) added to the document's Initial IA hypotheses tab (`ia.json` → `how`, green frame) and synced in FigJam 28:664 (renamed "How the site works"). Full IA = sitemap as-is + to-be + How the site works + Inside the key sections + H1–H7.
- Monday email (agenda 90 min with break, 13 questions, link to the profiles on Sasha's board) drafted in chat 24 Oct; Sasha sends it via Slack first.
- Workshop kit still has the old 80-minute timing and two journeys; update to the 90-minute agenda and four journeys.
- Session 2 questions stored in `industry.json` → `session2_questions`.

### 26 Oct (Session 1 day)
- DONE: FigJam sitemap as-is 24:320 and to-be 24:541 redrawn in the HTML tree style; How the site works 28:664 rebuilt as white cards in 3 columns. Document tab renamed "Information architecture" (artifact v104).
- DONE: H labels synced. H7 added on to-be Equipment; Search nav item had a wrong H1, now no H (source: Damira).
- OPEN: H7 lost the fact "service pages already link to equipment (24 of 27)" in the rewrite. Restore only if Sasha agrees.
- Order on her board: as-is → hypotheses → to-be → How the site works. Sitemaps are shown in Session 2 (29 Oct), not today. Today: industry (short), profiles, priorities, journeys.
- Voting (agenda item 4, 20 min) uses the existing board in Session 1 section "3. Voting goals and pains" (goals teal, pains white, Everyone and Missing-goal zones). Sasha wants a limited number of votes per person, run neatly. Plan: FigJam's built-in voting session (facilitator sets votes per person, hides results until the end). NOT verified on the Figma help page (the URL I had returned 404); check it in the file before relying on it. Fallback: 5 numbered dots per person placed beside the board. Method follows NN/g dot voting (Gibbons 2019): votes about a quarter of the options, state the criterion, vote silently, discuss after, revote ties, Patricia votes at the same time as everyone. Outcome: top 3 goals and top 3 pains per profile = P0, any vote = P1, none = P2. Labels on the board should read "Priority candidates" until the vote decides P0.
- DONE: voting instruction text 13:226 replaced in FigJam ("Two rounds, 5 votes each..."). No "P0" labels exist on the board, nothing to rename.
- DONE: profiles board (section 3:18) rebuilt: Right column removed, Not quite and Missing widened; intro 3:20 now says a row without a note counts as right.
- Profiles timing by weight (replaces the even split): 4 min silent notes on all four profiles at once, then Pieter 5, Dana 4, Omar 1 (deep dive with Used Equipment 28 Oct), Claire 1 = 15. Sasha finds it tight; option: take 3 min from Industry (8 to 5).
- DONE 26 Oct, profiles 3:18: Documents 12:221, Statistics 12:230 and the Who is missing box 3:113 removed; rows moved up, sections below moved up 1000 px; Primary/Secondary are now pills; two empty yellow stickies in every Not quite and Missing zone.
- DONE 26 Oct, voting 4:36: pains checked against personas_v2.json (Pieter 8/8, Dana 7/7, Claire 2/2). Omar was missing "Hard to find from mammoet.com"; added as 96:2846. "Data he cannot trust" 13:324 was all bold; fixed. Two empty stickies in the Missing goal zone. "Equipment pages are a brochure" sits under both Pieter and Dana, so votes may split; not changed.
- DONE 26 Oct, voting 4:36 tidied: all 37 cards use title 16 Bold, body 14 Medium, tag line 12; 2-column grid with 24 px gaps; Pains label at one height for all profiles; Everyone and Missing goal zones fitted; section 98 px shorter, sections below moved up. Both copies of "Equipment pages are a brochure" kept (Sasha explains aloud, or remove the Dana copy 16:294 on her word).
- DONE 26 Oct: Start here agenda 1:9 now 90 min (Welcome 3, Market 5, Profiles 18, Priorities 20, Break 5, Journeys 33, Next steps 6). Profiles intro 3:20 says: 5 min on your own on any profile, then one by one. Each profile row sits on its own lavender band (98:2827..2830), 60 px more gap; sections below moved down 220 px. Market section kept as is; Sasha presents it from her own canvas with a short spoken script given in chat.
- 26 Oct late: Sasha is editing FigJam herself. DO NOT change the FigJam file unless she asks. Last state: profiles 3:18 narrowed (3200 px), intro restored as 105:2807, but the empty stickies landed in the wrong zones (my bug); she is fixing it by hand.
- DONE: transformer weight checked. Breakbulk 22 Sep 2026 says 50 to more than 200 t (some step-up units over 300 t). The "100 to 400 t" in the segments table had no source; fixed in industry.json, artifact v105. Her own canvas "Where Mammoet's market is going" (not in this FigJam file) still shows 100 to 400 t.
- DONE: workshop kit v5: Session 1 rewritten for 90 min with the full industry script (follows her canvas) and minute-by-minute steps.
- 26 Oct, workshop kit v20 (artifact Djfy811fM8cf9PWCqMBC4F): Session 1 fully scripted in English (speech in boxes), facilitator notes in Russian (her request). Market script follows her own canvas block by block; 5 market questions asked right away (3 min taken from Journeys, now 30). Profiles: 3 min tour, 6 min silent, then one by one. Voting: goals and pains overviews spoken, 5 min read+vote per round, E stamps, no black Problems/Improvements/Value boards in this session. Journeys: per-step today + our proposal (wording from her board), two passes. Session 2 script removed; prepare it on 27 Oct.
- 26 Oct, at her request: FigJam journeys 5:75 cards rewritten for clarity: Pieter touch 20:305, today 20:336 (source 20:337 moved down), proposals 20:367/371/375/379/383; Dana proposals 20:478, 20:490. Kit journey script matches; each journey ends with "Now, what really happens? Add it in the empty row under each step."
- 26 Oct, at her request: all four journeys in FigJam 5:75 rewritten for clarity (42 cards: touchpoints, today, proposals for Pieter, Dana, Omar, Claire); touchpoints kept to one line, sources moved under wrapped text; no overflow. Kit journey scripts aligned (v23).
- 26 Oct, kit v57: industry speech shortened and framed as research answering four questions, grey "for the site" hypotheses folded into Our proposal, then Questions for you; Sanghvi expanded; IC100 explained; AI (on-site search/chatbot) stated as out of scope, parked for later; profiles bridge from research; labels explained before the tour; notes go on stickies next to the card; Justin and Patricia split the profiles; 5 votes per person per round in total; journeys as step stories with Today / Our proposal / Ask. Realistic timing ~97 min. OPEN for Sasha: move 3 of 5 market questions to an email and cut vote discussion to 2 min (gets ~89); empty stickies in Missing zones; old intro text 104:2837 on the profiles board (Hotjar, 5 min); "(SHV owns Mammoet)" on FigJam card 20:643.
- Old timing note: item 3 = 5 min silent stickies + 4 x 2 min per profile + 2 min wrap; item 4 = 2 rounds x (1 intro + 3 vote + 4 discuss) + 4 min ties/buffer.
- Workshop kit (artifact Djfy811fM8cf9PWCqMBC4F) still needs the 90-minute agenda, four journeys and the new voting steps.

## 0. Earlier state (20 Oct 2026)

### What happened today
- Kickoff 19 Oct is recorded. Full transcript (66 min) and Bluedot summary with action items: `meetings/2026-10-19_kickoff/transcript.md`, `bluedot_summary.md`. Source: https://app.bluedothq.com/preview/6ad606464190888b2319de9d (opens without login).
- Slack #mammoet-internal (C0C5M2A085U) is readable through the Slack connector. Anya keeps three canvases: Project status F0CAEL1UJPL, Important links F0CABFD1B6J (current Discovery plan), Call recordings F0CB7QZ396C.
- Client sent (20 Oct): `client_docs/Competitors, inspirational websites (1).pdf` (12 competitors, 8 references) and `client_docs/Mammoet.com consolidated feedback (1).xlsx` (7 marketing people). The xlsx is read but NOT yet synthesised.

### Kickoff answers (from the transcript; the full 14-question reconciliation file is NOT written yet)
- Problem: site is one size fits all and global; visitors do not convert; enquiries go to info@; site not connected to CRM (Microsoft Dynamics).
- Local first: not landing pages per country, but route visitors to the nearest local content and office ("we don't want 150 countries"). Benelux and Nordics sites are bad examples ("duct tape"); Chile is the best and paid off. Benelux is 10 to 15% of business.
- Business units named by Justin: crane rental (short path) and project business (path of a year or more), plus used equipment; investors also a user type. Fifth user type never named; job seekers not mentioned.
- Strengths: experts, own academy, biggest and newest fleet, hard projects with regional proof points, sustainability (not in the US), video.
- Audi F1 is confirmed by the client as THE reference (content first, bento boxes, "never let the user get lost", animation only where it draws attention, social integrated). Justin found FocusReactive through Audi F1's digital team.
- Keep: copy (shorten), case studies and news migrate. Nothing from current design.
- Agreed: copy placeholders or our proposed text (conflicts with SOW: copywriting out of scope, flag internally); animations as change request, Anya sends rough prices; separate sessions with Used Equipment and Academy.
- Delivery 5 Feb incl. Christmas break. Weekly Monday 2 PM call. Hotjar from 3 Nov, Patricia buys licence. GA access coming. KPIs not defined: Justin and Patricia to define. Decision maker: Patricia "together with Jasmin" (transcript 05:58, possibly a mis-transcription; confirm with Anya).
- Patricia on holiday: Anya's canvas says 30 Oct to 16 Nov; transcript says "from Monday" near 2 Nov. Confirm.

### 22 Oct: workshop board and kit
- FigJam board for both working sessions (Habitat team): https://www.figma.com/board/zvXp9uctSMhiQILQNu3GGk. Session 1 (26 Oct): market facts, draft user profiles with Right / Not quite / Missing columns, dot voting on 13 problems, journeys for Pieter and Dana, next steps, appendix. Session 2 (29 Oct, draft, update after 26 Oct): menu card sort, home page block ranking, design principles vote.
- Every item carries one tag: CLIENT, CHECKED, RESEARCH, HYPOTHESIS. Hypotheses always sit in a separate orange lane (director's request).
- Director's decisions: "personas" renamed to "Draft user profiles"; empathy maps and invented quotes removed (board and Discovery page).
- Kit page (UA for the director and Sasha, EN scripts): `discovery/workshops/workshop_kit.html`, artifact https://claude.ai/artifact/Djfy811fM8cf9PWCqMBC4F. Holds the industry triage (show / say / appendix / session 2 / drop), provenance of profile fields, facilitator scripts, checklist, verified template links.
- Not built yet: boards for the Academy (27 Oct) and Used Equipment (28 Oct) brainstorms.

### Current Discovery plan (Anya's canvas, overrides section 6)
Tue 20 industry research + competitor analysis 1; Wed 21 competitor analysis 2 + synthesis; Thu 22 user profiles (4); Fri 23 journeys + initial IA; Mon 26 working session 1; Tue 27 brainstorm Academy; Wed 28 brainstorm Used Equipment; Thu 29 working session 2; Fri 30 finalise; Mon 2 Nov final sitemap + homepage blocks; Tue 3 Nov readout.

### Files created today
- `discovery/research_plan_2026-10-20.md`: research plan v0.1 (goals, RQ1 to RQ8, methods, evidence rules, risks). Draft, not reviewed by Sasha yet.
- `discovery/competitor_analysis/`: `README.md`; `_site_card_template.md`; `sites/*.md` (12 site cards with 0 to 3 scores and evidence URLs, agent-written, key facts spot-checked); `references/*.md` (Audi F1, Kiwa, Maersk, Stripe, IR Siemens/Maersk, ABB); `competitor_synthesis_2026-10-20.md` (heatmap, best pattern per need, gaps, client questions); `_board_template.md` + `boards/*_board.md` (12 boards, EN, structure inherited from Habitat's TP Hotels Discovery Jam: value proposition, user jobs with support level, journey Arrive > Orient > Local relevance > Proof > Equipment > Contact > After enquiry, features, visual quality, 4 closing questions); `boards_uk/*.uk.md` (Ukrainian translations); `build_uk_html.py` builds `competitor_boards_uk.html` (internal UA page, built and checked).
- `discovery/methods/`: `ux_research_skills_2026-10.md`, `discovery_agents_and_structure_2026-10.md`, `agent_drafts/` (7 draft subagents, NOT active).

### Language rule agreed today
Research outputs in two versions: English for the client (Sasha moves it to Figma herself), Ukrainian HTML for the internal team. Client quotes stay in English in the UA version.

### Installed today
Plugins: design and product-management (knowledge-work-plugins, Anthropic), figma (enabled), pm-market-research (pm-skills, project scope). Project skills in `.claude/skills/`: journey-mapping, ux-personas, ux-heuristics-review, empathy-mapping, ux-research-methods (copied from tommyjepsen/awesome-ux-skills after review). Not installed on purpose: miguelclavel/ux-research-skills (0 stars, untrusted).
Figma plugin is NOT authenticated yet: Sasha must run `/login`, then `/mcp` > plugin:figma:figma > Authenticate, with the Habitat Figma account open in the browser.

### Next steps, in order
1. DONE 20 Oct: `discovery/current_state_issues_2026-10-20.md` (v0.1, 18 site issues, CMS, bugs, out-of-SOW wishes, tensions, open questions). Not reviewed by Sasha yet; section 9 lists claims still to check on 21 Oct.
   Also DONE 20 Oct (afternoon): `meetings/2026-10-19_kickoff/questions_reconciliation.md`; `discovery/competitor_analysis/sites/mammoet.md` (baseline, first-hand: contact flow reaches named local people in 5 to 6 steps; case filter by country exists but lists all countries; office finder is a country dropdown inside Contact); synthesis heatmap with Mammoet row and recalibrated 3s (Barnhart D5, Bigge D12, Felbermayr D12 to 2); client summary `competitor_research_summary_2026-10-20.md`; screenshots via `take_screenshots.sh` into `screenshots/`; drafts `discovery/personas/proto_personas_2026-10-20.md`, `discovery/journeys/journeys_v0_2026-10-20.md`, `discovery/ia/ia_hypotheses_v0_2026-10-20.md`. Brainstorm agenda owner per Bluedot: Alexandra. All unreviewed by Sasha.
2. (DONE, see above) Reconciliation of the 14 kickoff questions (answered / not answered / changed hypotheses) as a file in `meetings/2026-10-19_kickoff/`.
3. Short Slack update for Anya (draft only, Sasha sends).
4. DONE 20 Oct: `discovery/industry_research_2026-10-20.md` (7 shifts with site implications; some sources read via search summary only, marked). Was: Industry research: one-page update to `reports/Mammoet discovery research.md` (CEVA bought Fagioli, DENZAI in KSA, Sarens geo-IP panel).
5. Wed 21: score Mammoet's own three sites on the same rubric; recalibrate 3s that break the rubric (Barnhart D5, Bigge D12, Felbermayr D12 have no named person / no project links); final synthesis; Sasha adds screenshots to block 5 of the boards and moves EN boards to FigJam.
6. Thu to Fri: proto-personas, journeys, user flows; agenda for 26 Oct; brainstorm plan (confirm owner with Anya).
7. Waiting on Sasha's yes: activate agents from `agent_drafts/`; add `discovery/evidence/`, `UX.md`, `deliverables/`; put the mammoet folder under git.

### Questions for the client (not yet sent)
- BMS: client linked bms-hc.com (BMS Heavy Cranes, a 2022 stub); we researched bms.dk. Which one?
- Fagioli now only exists as one CEVA page. Treat CEVA project logistics as the competitor?
- Which two or three competitors do they actually meet in bids, and where?

## 1. Project in one paragraph

Habitat (design agency, Sasha's employer) redesigns three Mammoet websites as design subcontractor to FocusReactive (dev agency, Amsterdam), who brought the client. Mammoet is the world's largest heavy lifting and transport company (HQ Schiedam NL, owned by SHV). Build: Next.js + Payload CMS, one platform serving three sites on their own domains, capped at 50 unique sections. Design runs 16 weeks in 4 stages. Sasha is project design lead. Discovery started with the client kickoff on Mon 19 Oct 2026, 15:00. The outcome of that kickoff is NOT recorded here yet: ask Sasha what the client answered.

## 2. People

| Who | Role | Notes |
|---|---|---|
| Sasha Melnyk (oleksandra@vwd.ai is the account email) | Project design lead, Habitat | The user. Product designer, can play BA. Not a developer |
| Vitya (Vic) | Senior web designer, Habitat | Starts week 2 with visual concepts |
| Anya (Anna Volodko) | PM, Habitat | Runs kickoff logistics, owns client comms |
| Alexandra Gertik | Design Director, Habitat | 0 allocated hours |
| Polly (Polina) | Habitat, commercial side | Talks with FocusReactive |
| Pavel | PM, FocusReactive | In the project from the start |
| Patricia Alonso (Patricia.Alonso@mammoet.com) | Digital Marketing Coordinator / lead, Mammoet | Main stakeholder, on all calls. Author of the client deck |
| Justin Vreugdenhil | Head of Marketing, Mammoet | Owns the project with Patricia. Wrote the brief |
| Bert Groenewegen | CFO, Mammoet | SOW signatory |

Allocation (Notion, Allocations): Sasha + Vitya 672 h over 4 months (month 1: 208 h, 104 lead + discovery, 104 web design + concepts), Anya 80 h. From month 2: lead up to 12 h/week (30%), web designer 28+ h/week (70%). Lead is full time in the first two weeks of discovery.

## 3. Sources and links

| Source | Where | What it holds |
|---|---|---|
| Notion project card (presale) | https://app.notion.com/p/Mammoet-34a6010eeb5380e28f29c2e7ed4b35bc | Meeting summary, Justin's notes, brief link, PDFs |
| Notion Internal | https://app.notion.com/p/Internal-3e96010eeb5380b6b9e6ef8d8866e1c8 | About project, Strategy, Access & Links, Scope of Work, Allocations; logs databases (no access for Sasha) |
| Notion Strategy | https://app.notion.com/p/Strategy-d086010eeb5383fcbae401ce1062c287 | Redesign strategy, kickoff, discovery plan (toggle "Online discovery workshop plan"), concepts, design approach. Last edit 12 Oct |
| Notion Scope of Work | https://app.notion.com/p/Scope-of-Work-36d6010eeb538321a133014397c450a6 | Internal scope list, assumptions, limits |
| Notion Access & Links | https://app.notion.com/p/Access-Links-2ca6010eeb53822e828c01566646b3db | Brand book PDF (49.7 MB), mock-up PDF, Patricia's deck, content database link |
| Notion Allocations | https://app.notion.com/p/Allocations-4166010eeb53831f879d815ba3e0184b | Roles and hours |
| Notion Timeline (client facing, published on notion.site) | https://app.notion.com/p/3f16010eeb538029933edec6737de592 | Gantt of all deliverables. Includes "Locations inside page (Australia, United Arab Emirates)" |
| Notion Signed project form | https://app.notion.com/p/Signed-project-form-34a6010eeb5380d4bac3c019810c76f8 | T&M, 50 blocks chosen, allocation |
| Notion "Kickoff - questions for the clients" and "Questions from the team" | linked from Strategy / project card | Both EMPTY |
| Habitat Product Design Process | https://app.notion.com/p/Product-Design-Process-d5a028db7b164e5e9660b124c08a438c | Company process: kickoff = introduce team, activities, process, next steps; discovery starts with a research plan; deliverable = Discovery report + Figma |
| Brief (Google Doc) | https://docs.google.com/document/d/1aOMZ-6qANyp_mKuU7v6dSP2gjxLNHdZ6frV9k9YcWyw | "Habitat Website Brief Questionnaire" filled by Justin (same text as pasted in chat) |
| SOW (Google Doc) | https://docs.google.com/document/d/1OEFIcV3cpKxFpYXGaGEuS8uIYrHbQxi_lwVoUjojVGE | Contract truth. Read via /mobilebasic |
| Estimate template | https://docs.google.com/spreadsheets/d/1XlRmUL1fDPKwwgQtbZuBZephl-x01YqM9h1InmjTxBw | Presale estimate |
| Slack channel #mammoet-internal | https://app.slack.com/client/T0WCYFQTU/C0C5M2A085U (Habitat workspace) | Internal updates from Anya. Read through Claude in Chrome, Sasha is logged in |
| Brand book | https://mammoet.fromsmash.com/VQ6Yq_7DzI-dt and Notion PDF "MMT Brand Guidelines 2026" | Not read yet |
| Content database (Optimizely DAM collection) | https://yknuxj.collections-gcp.cmp.optimizely.com/api/library-collection/0e98dd1a42d711f0bc027e0caedecb74 | Client photos and video, access not checked |
| Concepts (Figma, presale) | Concept 1 node 26-55, Concept 2 node 40-663, Concept 3 node 69-172 in file 26AJ196Wzyd2Jz6TfMMjBA | Client: no black background, other two "look really good" |

Local files in this folder:
- `client_docs/Mammoet.com website update.pdf`: Patricia's deck (28 p., 22 Jul 2025). Key source, summary in section 7.
- `client_docs/Website mock-up.pdf`: one page, brand book p.58, "Website inspiration", menu led by sectors (Energy, Renewables, Infrastructure, Electricity).
- `reports/`: two long research reports (English).
- `research_notes/`: raw notes behind the reports, plus `verification/` (fact checks of 9 Oct, most reliable).
- `kickoff/`: final kickoff speech and question list.

## 4. Contract (SOW) facts that matter for design

- Three sites only: corporate (mammoet.com), used equipment, academy. "Not included: any site or property other than those three." So Benelux, Nordics, werkenbij, jobs, store are out.
- One Payload instance, three domains, one content model and component library, own theme and navigation per site.
- 50 unique components (15 in proof of concept, 35 in core build). More = Change Request, also changes FocusReactive's estimate.
- Design stages: Stage 1 Design Discovery weeks 1 to 4 (industry research and competitor analysis, sitemap covering ALL THREE sites, homepage block structure, visual concepts + extra iteration, Home page, Sector page; ~15 sections). Stage 2 weeks 5 to 8 (navigation/header/footer for all three sites, equipment, equipment inside, services, services inside, industry use-case; ~15). Stage 3 weeks 9 to 12 (case studies main, article, filtering/sorting, resources/blog, blog inside, about + history, safety + life saving rules, environment + inside, contact flows; ~15). Stage 4 weeks 13 to 16 (locations, legal, system, error, cookie banner, meta image; used equipment home, category, detail, FAQ, about, new stock alert; academy home, blog-like detail, case-like detail; handoff docs; ~5).
- "The order of the stages is agreed at design kickoff."
- Reviews: concepts 2 rounds, other deliverables 1 round. Feedback consolidated per round. Recommended 3 working days window. Named reviewers per deliverable.
- Localization: capability tested on 2 locales. RTL or non-Latin scripts (Arabic) excluded.
- Regional personalization: "content varied by the visitor's region for the regional behaviour agreed during the build". Design defines that behaviour.
- Forms: own design, routed to agreed destination. Not routed into CRM/HubSpot unless requested.
- AI workflows (editorial only): tag suggestion, alt text, landing page from a brief, case study from a document. No chatbot.
- Crane configurator (design and integration): available on request only, not in scope.
- Motion design on request (Lottie), paid extra. Copywriting, illustration, photography, brand work out of scope.
- Academy section in build: course model with sessions, dates, locations, enrolment enquiry (no booking/payment).
- Migration: resources/editorial, news, used equipment, academy courses. Case studies not named explicitly (probably part of editorial; confirm with FocusReactive).
- Go-live inside 2026 is "not reachable". Go-live week 29 from signature on one engineer, about week 20 on two.
- Design price in SOW: 4,600 + 32,200 EUR. Total SOW 120,600 EUR.

## 5. Internal discrepancies still open (raise inside the team, not with the client)

1. Sitemap: SOW says Discovery sitemap covers all three sites. Notion Strategy says main site only.
2. Investors page: in Notion Scope Stage 2, missing from SOW. Patricia's deck does define an Investor user type.
3. Academy course listing and course detail pages: built by dev (SOW §7) but no design deliverable covers them.
4. 50 vs 75 sections: Notion Scope says "clients chose the second option" (75) and then "cap 50". Signed form and SOW say 50.
5. Analytics: Strategy says "connect Hotjar"; Scope says "Analytics set up (if needed; Hotjar, Clarity, Contentsquare), 3 days". The site already runs GA4 and Clarity.
6. Discovery plan in Notion not updated after client changes of 13 Oct (session 2 moved, extra brainstorm).
7. "Locations inside page (Australia, United Arab Emirates)" in the client-facing timeline: meaning unclear (office template examples or local versions). Ask Anya.
8. What the client wants (chatbot, WhatsApp, AI search, crane configurator, geo language) is not in the SOW. Decide who tells the client and when.

## 6. Timeline and meetings

From Slack and the slides Sasha made (deck "Mammoet x Habitat, Project kickoff", section 07):

- Week 1, research and users: Mon 19 Oct kickoff + brief/current site review (output: gaps, open questions, current-state issues); Tue 20 industry research + competitor analysis part 1; Wed 21 competitor analysis part 2 + synthesis; Thu 22 user profiles (4 to 5 lightweight personas: goals, needs, barriers, entry points, desired actions); Fri 23 user journeys (4 to 5) + initial IA hypotheses, prepare session material.
- Week 2, validate and structure: Mon 26 Oct client working session 1 (validate users, journeys, priorities; client asked 16:00 or 17:00); Thu 29 Oct session 2 (IA and navigation, homepage hierarchy, design principles; moved from Tue 27); Fri 30 finalize profiles, journeys, sitemap draft; Mon 2 Nov final sitemap + homepage block structure; Tue 3 Nov discovery readout + transition to design.
- Separate brainstorm with Academy and Used Equipment teams: requested by client, no date. Slide 16 asks: joint (inside a working session) or separate session; who attends; dates.
- One client person will be in the US during workshop week.
- Discovery is online (Warsaw offline workshop was dropped).
- Concepts: Vitya starts in week 2, first few homepage screens only.
- Extra discovery week for profiles and journeys is at Habitat's own expense (not in the contract).
- Kickoff format: PM opens, then "smooth transition to discovery and Sasha's questions", about 30 minutes for Sasha.

## 7. Patricia's deck "Mammoet.com website update 2025/26" (22 Jul 2025)

Objectives: reflect new strategy; address localization gaps; improve targeting by audience; improve flow for "five primary user types"; improve equipment page; improve menu and contact forms; apply brand book; DAM; better editing.

User profiles (only four described, p.4): Crane Rental Customer; Project Manager; Investor; Used Equipment Customer. The fifth is never named (hypothesis: job seekers, because p.23 wants a careers button).

Current vs target flows:
- Crane rental: Google "crane rental Netherlands" should land on a Dutch crane rental page with cranes available per region, form to the NL rental team, reply in 24 h. Wants "chatbot or crane configurator-style solution". Today crane rental hides under About us > Core services.
- Project manager: menu item "Project Help"; "Select your industry for relevant case studies" filtered to the user's country; short form (industry, project, email) routed to the right country and department. Today mail goes to info@mammoet.com.
- Investor: /financial-information/ with ESG, governance, Mammoet/SHV financials.
- Used equipment: "VPN based automated language", clickable map of 5 regions (Americas, Europe, MEA, APAC, Australia), local equipment first, AI search bot, simpler form, tracked tech sheet PDF. Today location shows only inside the listing and users leave; many miss the quote button.
- Equipment page: brochure-like; link equipment to cases and industries; say "world's largest fleet"; reference: Sarens equipment page.
- Menu: "How we help" shows sectors not services; future menu "to be discussed".
- Contact: chatbot/WhatsApp per profile; buttons to careers, store, used equipment; office map like nordics "Kontakt" page.
- Also: brand book refresh, Optimizely upgrade (now moot), DAM setup, equipment branding manual stats (899 sessions, 4:27 average, 12 contact clicks, 176 returning users).

## 8. Brief and presale facts

- Justin: content first; static "digital brochure", hard to navigate; fewer pages, less copy; use social content (500 to 600 posts a year); "local first, global second", connect visitors to local reps; "Canadian visitors should primarily see Canadian projects"; "currently is a one-size-fits-all"; brand agency stays creative partner, mock-up p.58 is indicative only; "we already have more content than we need"; client provides copy.
- Audi F1 was named as inspiration in the presale call; Sasha said not to rely on it.
- Presale meeting: only 10% of business in NL; Optimizely contract ends end of 2026, 50 to 75k EUR/year; content team = Patricia + 2 light users (Canada, Dubai) for landing pages + 1 person for used equipment listings; landing pages built in HubSpot (no HubSpot trace found on the sites).

## 9. Verified findings about the current sites (checked 9 to 19 Oct)

Ecosystem (none of the extra sites is linked from mammoet.com unless noted):
- mammoet.com: EN + DE, Optimizely/Episerver. 1,098 sitemap URLs.
- academy.mammoet.com: mostly Dutch, employers training staff (TCVT, SSVV/VCA, IPAF), booking via Plusport homepage, stale (news empty since 2021, COVID page, placeholder text).
- usedequipment.mammoet.com: about 58 units, filters exist, data issues (sold units listed, counts mismatch, mixed price formats), ActiveCampaign form, weekly stock alert.
- jobs.mammoet.com: iCIMS Jibe, about 169 jobs. Linked from main nav Careers.
- store.mammoet.com: merch (models, clothing, workwear). Linked from nav/footer.
- benelux.mammoet.com: Dutch regional site with Crane Configurator (craneconfigurator.app.mammoet.com/p/BNL, Mendix), NL/BE phones, branch finder. Not linked. "[NEW]" text exists only in code.
- nordics.mammoet.com: Danish, latest "news" is a LinkedIn post from Jul 2022. Not linked.
- werkenbij.mammoet.com: Unbounce landing for mechanics in Benelux. Linked only from Benelux.
- mammoet.com/chile/: Spanish country page (Mammoet Chile since 2012, key services with case links, fleet). In sitemap, not in any menu. Marked lang=en.
- Mammoet World link on regional sites: dead.

Main menu (verified live): How we help = 9 sectors x 3 sub-services (Oil and gas, Offshore, Onshore wind, Offshore wind, Civil engineering, Ports and shipyards, Mining and metals, Power grid, Nuclear power), plus Case studies, Equipment, Resources, About us, Get in touch, EN/DE. The 4 core services (Heavy Lifting, Heavy Transport, Crane rental services, Industrial Solutions) sit under About us > Core services. Data centers (5 pages) is not in the sector menu.

Homepage: hero text and image identical since at least Jan 2024 (Wayback); a carousel auto-shows the 4 newest cases; video plays in a Vimeo pop-up on the page; no news or social feed.

News: about 1.6 items a month, no dates shown.

Case studies (all 290 read from /api/casestudy on 19 Oct): tagged by country, sector, expertise and benefit; 1 without country, 2 without sector. 55 countries but very uneven: US 38, UK 26, NL 25, Canada 19, Germany 19, Australia 15, Spain 11, South Africa 11, UAE 9, KSA 9, Norway 8, France 7, Belgium 6; about 20 countries have one case. Sectors: Civil 71, Oil and gas 54, Offshore 42, Offshore wind 33, Mining 26, Power grid 24, Ports 16, Nuclear 15, Onshore wind 9. Patricia's own example "onshore wind in the Netherlands" returns 0 cases. NL has Civil 9, Offshore wind 6, Power grid 4, Offshore 3, zero oil and gas, nuclear, onshore wind. Canada: Mining 7, Civil 6, Oil and gas 3. Tag mess: Texas, Florida, Scotland, Europe, Africa, South America sit in the country field; "Reduced preparation" exists twice (one copy filed as a country, on 47 cases).

Analytics: GTM-MBSNFSN loads GA4 (G-DS8NXG85LR and G-VL5EV3818Z) and Microsoft Clarity. No Hotjar. Client documents never mention analytics, so at kickoff we ask neutrally ("which analytics tools do you use").

Kiruna: YouTube film F-BxtmrMD-8 about 435K views (premiered 31 Jul 2026); the site page /news/mammoet-successfully-relocates-kiruna-church/ is 417 words, 4 photos, no video, no link to the film.

Social: Mammoet LinkedIn about 334K (Sarens 154K), YouTube 56.4K (Sarens 8.3K), TikTok 78.6K (Sarens 160K). 2 of the last 10 LinkedIn posts linked to the site (9 Oct).

## 10. Competitors (verified tiers)

Selection rule: direct = could win the same contract (same services, buyers, regions; evidence IC100 2026, ESTA/SC&RA 2026 awards, shared projects). Indirect = same customer job done another way. References = not scored.
- Direct outside North America: Sarens (IC100 #2), Sanghvi (India, #3, now in KSA), Al Faris (UAE/KSA), Felbermayr (AT, 6 languages), Wagenborg Nedlift (NL), BMS (DK).
- Direct North America: Sarens USA/Canada, Barnhart (now incl. NCSG Canada; branch pages pass branch into quote form), Sterling Crane (CA), Guay (Quebec, French default, branch finder, stale content). Bigge, Maxim, Lampson in reserve (no Canadian branches).
- Indirect: CEVA | Fagioli (CEVA completed purchase 31 Mar 2026, sells "from factory release to final positioning on site"), JSI Alliance (Jumbo/SAL), BigLift, Heerema, DEME, Liebherr, Tadano, Kiewit.
- Excluded: ALE (part of Mammoet since 2020), Enerpac (hydraulic tools), Wajax, Tiger.
- Satellite benchmarks: Academy vs Sarens Academy, Ainscough Training, Collé Academy, SOMA; Used equipment vs Maxim marketplace, Liebherr Used, Ritchie Bros, MYCRANE, Mascus.
- Gap Mammoet can own: nobody links "projects near you" with "your local person"; nobody designs project pages as landing pages for social traffic.
- Sarens serves a full country homepage by IP (from Ukraine it showed Sarens Ukraine with 13 local projects as plain text) and has Academy, Equipment for sale and Training centres inside one site.

Full detail: `reports/Mammoet competitor research framework.md` (criteria table, 0 to 3 rubric, 2-day plan, workshop deck outline).

## 11. Persona work so far

Base = Patricia's four types + the fifth once the client names it. Evidence audit is in `research_notes/verification/personas_evidence.md` (each need tagged by evidence strength). Our earlier recommendation: treat "arrives from social media" as an entry route for all personas, not a persona; split job seekers into field trades and office/engineering. Personas are lightweight and built from client material plus desk research; user interviews are NOT in scope and must not be promised.

## 12. What not to promise or say to the client

- No chatbot, WhatsApp, AI search, crane configurator (not in SOW).
- No redesign of Benelux, Nordics, jobs, store.
- No copywriting, animation, illustration, photography; no extra review rounds; no more than 50 sections.
- No go-live dates (FocusReactive and PM).
- No user interviews with Mammoet customers.
- Do not show internal SOW vs Notion discrepancies to the client.
- Do not mention the unconfirmed press report about SHV restarting a sale of Mammoet.
- Do not say "you have GA and Clarity" (their docs never say so); ask which tools they use.

## 13. Next steps (week of 20 Oct)

1. Get the kickoff answers from Sasha: fifth user type, competitors list, which countries matter, who receives enquiries, fate of Benelux/Nordics/Chile, brainstorm format and dates, goals/KPIs, analytics access, reviewers.
2. Write the research plan (Habitat process requires it).
3. Competitor analysis in FigJam using the criteria in the competitor report (Tue to Wed).
4. User profiles Thu, journeys + first IA hypotheses Fri, built from Patricia's current/target flows.
5. Prepare session 1 board (Mon 26 Oct).
6. Hold for session 2: proposal "regions for everyone + country pages where there is a local team" (not raised at kickoff on purpose); fallback when no local cases exist (same country, then region, then global); menu services-first vs sectors-first.
7. Send follow-up questions in writing (menu direction, concepts seen by Academy/UE teams, Kiruna landing, publishing cadence, access to photo/video library).
- 4 Nov: wireframe `discovery/wireframes/mammoet_home_nav_wireframe_2026-11-04.html` changed at Sasha's decision: desktop (from 1200 px) has a horizontal row Crane rental, Projects, Equipment, About us, News, Contact, with chevrons and a big click-to-open dropdown. Each dropdown keeps the right column More from Mammoet (Academy promo, Used equipment, Careers, Store). Equipment has the Used equipment promo with machines; Projects has a matching promo with local projects (our hypothesis). Below 1200 px the Menu button stays. Differs from Justin's written option B (Menu button only, 111:2). Figma page 138:2 updated: 176:2 home desktop, 165:2 hero B, 206:2 hero C (I need strip), 166:2 sticky header, 167:2 to 171:2 dropdowns (Crane rental, Projects, Equipment, About us, Contact), 177:2 home phone, 173:2 phone menu.
- 4 Nov: final home and nav design (brand book applied): `discovery/designs/mammoet_home_final_2026-11-04.html` (single file, images embedded; bar bottom right switches Hero A, B, C and grid). Figma wireframes file, page 193:2 'Final home and nav (4 Nov)': 194:2 home desktop with location prompt, 195:2 hero B, 196:2 hero C, 197:2 sticky header, 198:2 to 202:2 open menus, 203:2 home phone, 204:2 hero C phone, 205:2 phone menu. All photos and the logo come from the brand book PDF; photos are NOT matched to the project titles. Card titles come from the brand book website page p. 59, shortened. Font in Figma is Helvetica, not Helvetica Neue LT Pro. Hero A and C photos are dimmed in the file for readability, which the 3 Nov call asked to replace with another approach: open. External-link arrows kept on separate sites (H6), against Justin's no arrows: open. Not read: Figma comments on Concepts (API token expired), Patricia's feedback and favourites Justin mentions in the 2 Nov email, kickoff transcript in full, competitor PDF.
- 4 Nov, later: final design rebuilt as full pages after Sasha's review: menu and I need strip on the 12-column grid (measured at 1440, no block off a column line), strip is plain text, sample visitor Canada with content and photos from our concepts (not verified Mammoet facts). Figma page 193:2 replaced with full pages: 213:2 Concept A, 214:2 Concept B, 225:2 Concept C, 221:2 A phone, 226:2 C phone, 216:2 to 220:2 open menus, 223:2 phone menu. Strip has two levels of text, 104 px tall. Figma Concept B phone not made. Wireframe frame 206:2 on 138:2 still shows the single-line strip. Package for Claude Design: `discovery/claude_design_package/` with `00_START_HERE_BRIEF.md`, zip next to it. Brand book PDF and Concepts.pdf stay outside the zip because of size. Nothing uploaded by us.
- 4 Nov, later: final HTML has a review switch Menu row / Menu button, both with the same big menu content, tested at 1440. Figma 193:2: 228:2 Concept A with Menu button, 229:2 Menu button open on Equipment. Justin's option B is NOT confirmed as the burger: email gives no definition, the call does not mention it. In Concepts, Presentation page, section Structure & Navigation: Menu open variant A 1167:3512, variant B 1234:5971; section Patricia's preferences 1165:5194, not opened at Sasha's request. Question to Justin drafted in chat, not known if sent.
- 5 Nov: journeys audit on Sasha's board exports (Desktop Dana2, Pieter2, Clair2, Omar2) against 26 Oct and 29 Oct transcripts, deck, Bram, Patricia's comments. Replacement sticky text given in chat; board not edited by Claude. Most hypotheses closed. Really open: cranes per country V1 or V2 (Justin 26 Oct: yes, this year, maybe by category; no answer in the 29 Oct transcript), WhatsApp or chatbot cost, how fast branches reply today, channel shares (Content Square not checked).
- 5 Nov: Pieter goals, pains and Problems to Value board checked against sessions and Pieter3.pdf. Sticky changes given in chat, board not edited by Claude. Gap found: nothing on the board for the client's own missing goal, localization (votes 26 Oct), now a new goal, pain and first row. Dana, Omar and Claire goals, pains and value boards not checked yet.
- 5 Nov, later: Sasha renamed the goals and pains boards User Profiles, the final results of all inputs, so they may change now (earlier no-touch call reversed). Document with keep, change, add marks: `discovery/designs/pieter_profile_results_2026-11-05.html`. Goals 8, pains 11, value rows 10, nothing deleted. Journey stickies stay in `discovery/journeys/pieter_board_updates_2026-11-05.md`. Dana, Omar, Claire still to do, PDFs awaited.
- 5 Nov: Dana results document `discovery/designs/dana_profile_results_2026-11-05.html`: goals 7, pains 10, value rows 9, nothing deleted. Live check of mammoet.com/crane-rental today: first phone about 45% down the page (y 2971 of 6580 at 1440), no tel: links, lists Crane Rental USA, says respond fast with no time. Form submissions (Canada West 61, East 37) read for what rental customers write.
- 5 Nov: Omar results document `discovery/designs/omar_profile_results_2026-11-05.html`: goals 8, pains 8, value rows 8, nothing deleted. His card not seen yet. Live check 5 Nov on usedequipment.mammoet.com: category cards show no country or location (home new arrivals do), SOLD cards listed first on mobile cranes, mixed prices. Contains Bram's figures, Patricia asked Bram must not get those notes.
- 5 Nov: Claire results document `discovery/designs/claire_profile_results_2026-11-05.html`: goals 7, pains 5, value rows 5, nothing deleted. Live 5 Nov: /financial-information/ returns 404, About us has no investor, financial or governance words. Justin 26 Oct says AI pick-up is very important for this user; 29 Oct moved AI findability to the developer backlog, so the card sentence stays.
- 5 Nov: Design principles deliverable built on Sasha's FigJam WWd6biMDvKPI24edR5bdaH, page IA 75:9920, section 171:258, right of existing content, because FigJam pages cannot be created by script. Sasha can move it to her own page. 4 adopted, 1 backlog, 5 not chosen, original board image. We choose lines and fire = Patricia, J = Justin are confirmed only by Sasha's OK of the draft, We choose lines are our wording.
- 8 Nov: questions for the 9 Nov Mammoet meeting drafted in chat (navigation and Industry page). Notion scope read: Sector/Industry page is Stage 1, weeks 1 to 4; Navigation and Industry use-case page are Stage 2, weeks 5 to 8. Main open conflict: scope has a Sector/Industry page, while Justin on 29 Oct rejected encyclopedia-style sector pages and asked for content blocks with a button to a page. Justin's reply to the 6 Nov concepts is due before midday 9 Nov, not seen yet.
- 9 Nov: quick quote prototype `discovery/designs/mammoet_quick_quote_prototype.html` (localhost:8124, config designs). One Email or phone field: anything with @ or letters is checked as an email, otherwise as a phone with 7 to 15 digits. Details is required only for Something else. Crane rental in the United States routes to the projects team. Nothing is sent. To confirm with the client: which team gets Something else, and whether 24 hours holds for rental and projects (in our notes it is only Bram's used equipment figure). Examples in Details are ours, not client data.
- 9 Nov: local contact block `discovery/designs/mammoet_local_contact_block.html` (standalone, photo embedded). Reason: 29 Oct conclusion is every block ends in a next step and a local contact can sit next to any block; the concept card had no action. The only action is the phone number: a tel link with icon in the same style as CALL BRANCH on the red tile, no button, at every width (the section already has three white buttons); Sasha rejected a separate message action on 9 Nov. Alex is sample content. Number in the card (0119) differs from the menu, where Alex is 0142 and Daniel Okafor is 0119.
- 11 Nov: roles document for the design director, final: `discovery/designs/mammoet_roles_next_steps.html` (EN/UA switch, ?lang=uk), published privately at https://claude.ai/artifact/LpfhtCAqY2fZWPRtJ2wcpy (Sasha shares it herself). Sources: Notion Allocations, Scope of Work, Timeline, Strategy, Anya's Slack of 11 Nov. Sasha's corrections: no hours, no dates (dates live in the Notion Timeline), no Review section, no director/Anya/team channel rows; CMS content structure is FocusReactive's; handoff flows and country rules together with Mammoet marketing; client questions and process updates with Anya; section control shared by Sasha and Vic; accessibility owned by Vic (Sasha: contract requirement, client colour decisions, spot checks); Vic owns the visual solution and his own proposals, Sasha's structures are blocks only; wireframes only for new or complex pages, section lists for the rest; Vic reviews Sasha's structures before design; Vic presents to the client only when agreed in advance; never present temporary client decisions as settled (only the home page is being approved). Vic made the visual concepts. Open, not verified: frames 1440/768/375 and body text 16 px min, 12 px floor are our numbers. Sasha's load estimated by Claude at ~190 h vs ~140 h allocated (months 2 to 4), not in the document, for her talk with the director. Notion gaps: Investors and System pages not in Timeline, Locations inside not in Scope, UE/Academy sitemaps undated, analytics set up has no owner.
- 11 Nov: Figma wireframes file pLoAnTJWimV5vfY6CoaDbS, new page 232:2 'Projects menu logic (11 Nov)', board 236:2 (rebuilt twice on 11 Nov: text was unclear, then the left column repeated the menu row): header row with Projects active plus a dropdown with only Projects content, grouped Case studies (1-2) and Services (3-6), numbered links 1 to 8 and a 'Where each link goes' column, tags Agreed 29 Oct or Our proposal, Open questions below. Sasha confirmed sectors are out of the main menu; Vic is designing navigation now.
- 11 Nov, later: board 236:2 validated and fixed (menu row baseline, visible Projects underline, duplicated group labels removed). Training for your crew moved out of Services into its own dashed column 'Tailored block' (badge 6, node 239:2): Sasha's proposal to the client, one small relevant block, one of three to agree with the client: courses (Training for your crew), careers, or news. Sub-lines 'Jobs in your country' and 'One latest story' are our placeholder examples. Open question added on the board.
