# Mammoet Discovery: research plan

Version 0.1, 20 Oct 2026. Owner: Sasha (project design lead, Habitat). Status: draft for Anya and Vitya, then for the client in short form.
Required by the Habitat Product Design Process ("discovery starts with a research plan").

## 1. Background

Mammoet is redesigning three sites (mammoet.com, used equipment, academy) on one Payload platform, capped at 50 unique sections. The brief and the kickoff (19 Oct) describe one core problem: the site is "one size fits all", built for the global business, so visitors browse but do not convert, and enquiries land in info@ instead of the right branch. The site is not connected to the CRM. The client wants the site to move "from storytelling to engagement and conversion" (Justin, marketing feedback), local first, services first, content first, and "never let the user get lost".

Sources: `client_docs/` (brief, Patricia's deck, competitor list, marketing feedback), `meetings/2026-10-19_kickoff/transcript.md`, `HANDOFF.md`.

## 2. Goals of Discovery

1. Agree who the sites are for and which tasks matter most to the business.
2. Describe how each user type finds Mammoet and where they get stuck today.
3. Learn what competitors and references do well and badly, and where Mammoet can stand out.
4. Agree the sitemap for all three sites and the homepage block structure.
5. Give design a shared base: profiles, journeys, IA, design principles.

## 3. Research questions

| # | Question | Why it matters |
|---|---|---|
| RQ1 | Who are the main user types, and which matter most for the business now? | Deck names five types but describes four. Kickoff named crane rental, projects, used equipment, investors |
| RQ2 | For each type: how do they arrive, what do they need to see, and what action do we want? | Basis for journeys, flows and the homepage |
| RQ3 | What does "local" mean in practice: country, region, or nearest office? Which markets first? | Justin: "we don't want 150 countries". Drives IA, templates and routing |
| RQ4 | Where should an enquiry go, and what does a visitor need before they make one? | info@ problem; forms are a deliverable |
| RQ5 | How should services, sectors, projects and equipment relate in the navigation? | Client: crane rental and project services "first, bigger and bolder". Today services sit under About us |
| RQ6 | What do competitors and references do, and what gap can Mammoet own? | Client list of 12 competitors and 8 references |
| RQ7 | How does content from social and video get a home on the site? | 500 to 600 posts a year, strong video, almost none on the site |
| RQ8 | How do the academy and used equipment sites connect to the main site? | Separate sessions with both teams next week |

## 4. Scope and constraints

- No interviews or tests with Mammoet's customers. Profiles are proto-personas built from client material, analytics and desk research, and labelled as hypotheses.
- Stakeholder input comes from the kickoff, the working sessions, the two team brainstorms and the marketing team feedback.
- Analytics: GA access promised by Patricia. Hotjar starts 3 Nov, after Discovery, so it informs design, not Discovery.
- Online only. One client person is in the US in week 2. Patricia is on holiday from about 30 Oct (dates to confirm), Justin covers.
- Out of scope in the SOW, so not promised in Discovery outputs: chatbot, AI search, crane configurator, geo-IP redirect, copywriting, animation (change request).

## 5. Methods and sources

| Method | Answers | Source | Output | When |
|---|---|---|---|---|
| Document review | RQ1 to RQ5, RQ7 | Brief, Patricia's deck, mock-up, marketing feedback (7 people), kickoff transcript | Current-state issues, gaps and open questions | 19 to 20 Oct |
| Current site audit | RQ4, RQ5, RQ7 | mammoet.com, usedequipment, academy; 290 case studies from the site API | Mammoet baseline on the competitor rubric | 21 Oct |
| Analytics review | RQ1 to RQ4 | GA4 (when access arrives) | Top pages, countries, entry points, form use | When access arrives |
| Competitive review | RQ6 | 12 competitors, 6 references; rubric D1 to D18, tasks T1 to T5 | Site cards, boards, heatmap, synthesis | 20 to 21 Oct |
| Industry desk research | RQ1, RQ6 | Trade press, company sites | One-page update to the 8 Oct report | 20 to 21 Oct |
| Proto-personas | RQ1, RQ2 | All of the above; every line tagged with its source | 4 lightweight profiles | 22 Oct |
| Journeys and flows | RQ2, RQ4 | Profiles, Patricia's current and target flows, competitor task results | 4 to 5 journeys, key task flows | 23 Oct |
| Working session 1 | RQ1, RQ2 | Patricia, Justin, marketing | Validated users, journeys, priorities | 26 Oct |
| Brainstorms | RQ8 | Academy team (27 Oct), Used Equipment team (28 Oct) | Goals, users, structure per site | 27, 28 Oct |
| Working session 2 | RQ3, RQ5 | Patricia, Justin | IA, navigation, homepage hierarchy, design principles | 29 Oct |
| Synthesis and readout | All | All outputs | Sitemap, homepage blocks, Discovery report | 30 Oct to 3 Nov |

## 6. Evidence rules

- Every finding names its source and date. Facts about the client's sites or competitors are checked on the live site.
- Confidence levels: **confirmed** (client said it or data shows it), **observed** (seen on a live site), **assumed** (our hypothesis, to validate in a session).
- Unchecked items are listed as open, never filled in.
- Internal SOW and Notion discrepancies stay internal.

## 7. Deliverables

| Deliverable | Language | Where |
|---|---|---|
| Competitor analysis | EN for client (FigJam), UA for the team (HTML) | `discovery/competitor_analysis/` |
| Current-state issues and open questions | EN | `discovery/` |
| Proto-personas | EN + UA | `discovery/personas/` |
| Journeys and flows | EN + UA | `discovery/journeys/`, `discovery/user_flows/` |
| Session boards (26 and 29 Oct) | EN | FigJam |
| Sitemap (three sites), homepage block structure | EN | FigJam |
| Discovery readout (3 Nov) | EN | Deck |

## 8. Risks

| Risk | Effect | Mitigation |
|---|---|---|
| No customer interviews | Profiles carry our bias | Label as proto-personas; validate in session 1; use analytics and sales input |
| GA access late | RQ1 to RQ4 rest on documents only | Ask Anya to chase; mark analytics-dependent findings as assumed |
| Patricia away from about 30 Oct | Feedback slows before the readout | Confirm Justin as reviewer for session 2 and the readout |
| Client asks for out-of-scope features (chatbot, AI search, configurator) | Scope creep | Record as roadmap items; decide with Anya who tells the client |
| KPIs not defined | No way to judge success | Ask Justin and Patricia for KPIs before session 1 |

## 9. Open decisions

1. Who prepares the brainstorm agenda for the Academy and Used Equipment teams: Sasha or Alexandra.
2. Which BMS the client meant (bms-hc.com or bms.dk), and whether CEVA replaces Fagioli.
3. Which markets come first for "local" (RQ3).
4. Reviewers on the client side for each deliverable.
