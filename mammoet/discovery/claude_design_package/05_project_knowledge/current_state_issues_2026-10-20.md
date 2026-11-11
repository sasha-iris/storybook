# Mammoet.com: current-state issues

Version 0.1, 20 Oct 2026. Owner: Sasha. Status: internal draft. Day 1 output of Discovery ("gaps, open questions, current-state issues"), written a day late.

Sources:
- **FB** = `client_docs/Mammoet.com consolidated feedback (1).xlsx`, MarCom team form, 7 respondents (Wesley Luijkx, David Leon Shaw, Ilse, Jana, Damira, Justin Vreugdenhil, Patricia Alonso). Roles are not given in the file, except Justin (Head of Marketing) and Patricia (digital marketing). Damira writes "from the region perspective".
- **FB-A** = same form, v2 sent 20 Oct (`client_docs/Mammoet.com consolidated feedback v2 2026-10-20 (with Academy).xlsx`), new sheet "Academy", 1 respondent: Annette Hack-Vermeij (Academy). The mammoet.com sheet is unchanged. See section 10.
- **KO** = kickoff 19 Oct, `meetings/2026-10-19_kickoff/transcript.md` (timestamps in brackets).
- **H9** = our own checks of the live sites, `HANDOFF.md` section 9 (9 to 19 Oct), plus two checks on 20 Oct marked "checked 20 Oct".

Confidence, as in the research plan: **confirmed** (client said it, or data shows it), **observed** (we saw it on the live site), **reported** (one or more client people say so, we have not checked it). Count = how many of the 7 respondents raise it.

## 1. Summary

The team agrees on the core problem and states it the same way as the brief: the site is a corporate brochure for a global company, it does not help a visitor from a given country find what Mammoet can do for them, and it does not lead to a qualified enquiry. Five clusters carry most of the weight:

1. **Structure hides the business.** Core services sit under About us, news sits under About us, sectors are the only entry, and growth markets (data centres) have no door. 4 of 7.
2. **Nothing is local.** No country or regional content, no route to a local person. Regional pages had to be built outside the CMS. 4 of 7, plus both speakers at kickoff.
3. **No path to an enquiry.** Contact takes many clicks and asks the visitor to know their requirement; enquiries land in info@; no CRM link, so nobody knows what happens after a form. 4 of 7 plus KO.
4. **Strong content, weak use of it.** Video and social are Mammoet's strength, but video lives on YouTube and social is a footer link. Case studies and news are not linked to services, equipment or regions. 5 of 7.
5. **The CMS blocks the team.** Slow publishing, no preview, no unpublish, rigid blocks, forms hard to build; the team works around it with Unbounce and Canva. 5 of 7. This is mainly a FocusReactive (build) topic, but it shapes how flexible our sections must be.

Only one respondent (Ilse) finds the look and feel acceptable; Jana finds the start page "neat and tidy". Nobody names a design element to keep.

## 2. Issues on the public site

| # | Issue | Who (count) | Evidence | Confidence | Design question it feeds |
|---|---|---|---|---|---|
| S1 | Homepage does not show what Mammoet does at a glance; no "wow" | David, Ilse, Patricia, Justin (4) | Hero text and image unchanged since at least Jan 2024 (H9) | confirmed + observed | Homepage block structure; RQ2 |
| S2 | Site speaks for the global company, not for a visitor's country or market | Justin, Damira, Patricia, Wesley (4); Justin and Patricia at KO [18:26, 20:11] | Chile page exists but sits in no menu (H9); 290 cases tagged by country but never filtered by it (H9) | confirmed | Local relevance model; RQ3 |
| S3 | Core services (heavy lifting, transport, crane rental, industrial solutions) are buried under About us | Damira (1, stated twice); Patricia's deck says the same | Verified in main menu (H9) | observed | Services-first vs sectors-first menu; RQ5 |
| S4 | Navigation is confusing: a menu item does different things depending on where you click; no clear line between dropdowns and pages; "information is hidden" | David, Damira (2) | Behaviour not checked by us | reported | Navigation pattern, session 2; RQ5 |
| S5 | Sector structure does not fit new markets. Data centres, semiconductor fabs, biotech, hydrogen have no entry; sub-sector categories are poor | Jana, Damira (2) | Data centres has 5 pages but is not in the sector menu (H9; homepage source has no link, checked 20 Oct) | observed | Sector list and how new markets enter the IA; RQ5 |
| S6 | Contact is hard: many clicks to reach the form; the visitor must already know whether they need a crane or heavy lifting, and know their sector | Patricia, Jana (2); Patricia at KO: people reach contact, no key event follows, they go back and forth [18:26] | Checked 20 Oct: Get in touch → A new or existing project → channel (phone, email, LinkedIn, WhatsApp) → service + sector + country → named local people. 5 to 6 steps. Service list uses Mammoet terms (Crane lifting, Jacking, Skidding...), no crane rental option, no "not sure"; Data centres missing from sectors. The end screen is good: 5 named people for NL Civil, "reply within 24 hours" | confirmed + observed | Contact flows and form design (Stage 3); RQ4 |
| S7 | Enquiries reach the wrong place: general mail to info@, form receipts went to the wrong address, bots fill the forms | Patricia (FB + KO) (1) | Client statement | confirmed | Form routing by region and service; RQ4 |
| S8 | Office finder is not easy; a big map with pins or regions would help | Wesley (1); Patricia's deck asks for an office map like the Nordics Kontakt page | Checked 20 Oct: Contact → "Finding my nearest Mammoet location" → country dropdown with offices. No map, no service filter; /locations/ returns 404 | observed |  Locations template (Stage 4), contact flow |
| S9 | Video is underused: hard to embed, plays on YouTube and takes people off site; team wants video on landing pages and case studies, targeted by country | Wesley, David, Patricia, Justin (4); KO [55:23] | Kiruna page: 417 words, 4 photos, no video, no link to a 435K-view film (H9); homepage video opens a Vimeo pop-up (H9) | observed | Video sections, hero; RQ7 |
| S10 | Social content (posted almost daily via Sprout Social) does not reach the site; social is hard to find | David, Patricia (2); KO [61:10] | 2 of the last 10 LinkedIn posts linked to the site (H9, 9 Oct) | observed | Social or news feed section; RQ7 |
| S11 | Case studies lack structure, technical depth, filters and links to services and equipment; cases should sit higher on the homepage | Damira, David (2) | 290 cases with messy tags (countries in the wrong field, duplicate benefit tag) (H9) | observed | Case study template and filtering (Stage 3); tag model to raise with FocusReactive |
| S12 | News holds project content (awards, milestones) but is buried under About us and not linked to industries, services or regions | Damira (1) | News is in the About Mammoet menu group as "Insights and news" (checked 20 Oct); about 1.6 items a month, no dates shown (H9) | observed | Where project news lives in the IA; RQ5, RQ7 |
| S13 | Equipment pages are outdated (images, data); need technical data and filters by type, capacity, application; images on the equipment branding page cannot be enlarged | Wesley, Damira (2); Patricia's deck: "brochure-like" | Not checked by us beyond the deck | reported | Equipment and equipment-inside templates (Stage 2) |
| S14 | Not mobile first; text columns in case studies are narrow on desktop and worse on phones | David, Wesley (2) | Not checked by us | reported | Responsive rules, reading width |
| S15 | Site search is too literal; needs filters for projects, services, equipment, industries, locations; "guided" suggestions | Jana, Damira, Patricia (3). Ilse likes that search exists | Not checked by us | reported | Search results and filters as sections; AI search itself is out of scope |
| S16 | Copy uses too much marketing jargon and lacks technical depth (Damira); copy is long but usable, shorten it (Justin at KO [56:46]) | Damira, Justin (2) | Client statement | confirmed | Content guidance only; copywriting is out of scope |
| S17 | New brand is not on the site; it looks old-fashioned | Ilse, Patricia, Justin (3) | Brand book not read by us yet | confirmed | Visual concepts |
| S18 | SEO: sector sub-pages were written for search terms, success unknown; people searching equipment by name are often not buyers; local SEO needed | David, Damira (2) | No analytics access yet | reported | Page titles and URL structure per region; check in GA when access comes |

## 3. Bugs and reliability (reported, none checked by us)

- Deleting a piece of content took the whole site down, more than once (Patricia).
- Images stopped showing, including on the equipment branding page (Patricia, Wesley).
- Page showed in German while set to English (Wesley).
- Preview fails when a carousel is on the page (Jana).
- Form receipts sent to the wrong address; bot submissions (Patricia).

These are build and platform issues for FocusReactive. For design they mean: the language switch and form confirmation states need to be designed explicitly.

## 4. CMS and editor issues

Raised by 5 of 7 (Wesley, David, Jana, Damira, Patricia). Patricia's answer is the most detailed.

- Slow: about an hour to publish a press release (David); every block published one by one (Patricia); many clicks (Jana).
- No live preview of the page while editing (Patricia).
- No unpublish; the team deletes pages instead (Jana, Patricia).
- Rigid blocks that serve one purpose; layout fiddling so blocks do not look misaligned (Patricia, Damira, Justin).
- Forms are hard to build (Jana); landing pages built in Unbounce because the CMS cannot (Damira, Patricia, KO [24:25]).
- Media library cluttered, no sign of duplicates or unused files (Patricia); an extra Canva step for images (David).
- Wish: one CMS for all landing pages and forms, with step-by-step guidance (Jana); regional editors creating their own country pages (Damira).

What this means for design: sections must work with real, uneven content (missing images, long and short titles) and be combinable without visual breaks; a landing page should be assemblable from our sections so Unbounce can go. Editor tooling itself is FocusReactive's scope.

## 5. Wishes that fall outside the SOW

Record as roadmap items. Do not promise. Decide with Anya who answers the client and when.

| Wish | Who | SOW status |
|---|---|---|
| AI search, guided search ("case studies from nuclear projects in Germany") | Jana, Patricia, Ilse, Justin ("AI support") | Not in SOW. AI workflows are editorial only |
| Chatbot or dialogue with users | Patricia | Excluded ("no chatbot") |
| CRM connection (Microsoft Dynamics) | Patricia, Damira, KO | Forms not routed into CRM unless requested |
| Country and language prompt ("we assume you are in the Netherlands, is this correct?") | Patricia | Regional behaviour is in SOW and agreed during build. Wording of our research plan ("geo-IP redirect out of scope") needs a recheck against this |
| Personalised video by country; site that learns from browsing "like YouTube recommendations" | Wesley, David, Justin ("over time") | Regional content in scope; behavioural personalisation not |
| More motion and playfulness | Patricia | Motion is a change request; Justin wants it only where it draws the eye (KO [60:26]) |
| Autoplay video | Wesley | Design decision, no scope issue. Check accessibility |
| Regional performance dashboards, campaign attribution | Damira, Justin (KPIs) | Analytics setup is limited; KPIs still to be defined by Justin and Patricia |

## 6. Tensions to resolve in the sessions

1. **Sectors vs services vs audiences.** Damira wants services up front; Jana wants new markets as sectors; Justin wants journeys built around what customers try to achieve "rather than around our internal service structure"; Patricia wants the site to ask "do you want to rent a crane, do you need project support". These are four different first-level menus. Session 2 topic.
2. **Shorter vs deeper copy.** Justin and Wesley want less to read; Damira wants more technical depth. A possible answer is short pages with depth one click away (case study detail, tech sheets), but this is our hypothesis, not yet backed.
3. **More motion vs motion only where it matters.** Patricia asks for more movement; Justin praises Audi F1 for using it sparingly.
4. **How local.** Justin: "we don't want 150 countries" (KO [23:35]); Damira wants editors to create country pages on their own. Which markets get their own page is open (RQ3).
5. **Overall verdict.** Ilse and Jana are mild ("neat", "oke"); Damira, Wesley and Patricia are harsh. Worth knowing who in the team will review.

## 7. What to keep

- Content: the copy (shortened), case studies and news migrate (KO [56:46], [57:06]).
- Photo and video library, which the team rates as its strongest asset (Jana, Patricia, David).
- A visible search (Ilse).
- Nothing from the current design (Patricia, KO [56:28]).

## 8. Open questions from this synthesis

- What is "the red elephant" Wesley wants to burn? Most likely the red mammoth mark next to the MAMMOET wordmark (seen in the site footer, 20 Oct). That is brand work, outside our scope; note it for the brand agency.
- Damira says the 2,000-character form limit cut her list short and asks for a proper discussion. Invite her to working session 1, or to a short call with Sasha?
- Roles of Wesley, David, Ilse, Jana and Damira. Who among them reviews which deliverable?
- Which countries have their own sales team and crane rental, so "local" has a real person behind it (Justin offered to share this by email, KO [42:05]).
- Analytics: which pages Patricia's "back and forth" on contact refers to. Ask when GA access arrives.

Internal only (do not show the client): Anya's kickoff slide listed "personalized content" as a change request, while the SOW includes regional personalisation for behaviour agreed during the build. Align with Anya before session 2.

## 9. Not verified by us

S4 (menu behaviour), S13 (equipment data), S14 (mobile layout), S15 (search behaviour), S18 (SEO), all of section 3. To check during the Mammoet self-scoring on 21 Oct.

## 10. Academy (added 20 Oct, from FB-A, one respondent)

Annette Hack-Vermeij answers for academy.mammoet.com. Input for the Academy brainstorm (27 Oct).

| # | Issue | Evidence | Confidence | Design question |
|---|---|---|---|---|
| A1 | Homepage cluttered and confusing; unclear where to find things | Annette. Our check: mostly Dutch, news empty since 2021, COVID page, placeholder text (H9) | reported + observed | Academy home structure |
| A2 | Course pages: a lot of scrolling before any information; returning customers who rebook the same course take too long | Annette | reported | Course detail template: key facts (dates, location, book) first |
| A3 | Built on mammoet.com templates not made for the Academy, which limited how information can be shown | Annette | reported | Academy needs its own sections inside the 50 (SOW: course model with sessions, dates, locations, enrolment enquiry) |
| A4 | UK and USA academies each have one very long page, hard to read | Annette | reported, not checked | Location level inside the Academy site |
| A5 | Client list ("which companies train with us") sits on a separate, unfriendly page; wanted as a small homepage section | Annette | reported | Logo strip section |
| A6 | Contact form brings emails meant for other departments; wants Academy-only contact with several inquiry options | Annette | reported | Same routing problem as mammoet.com (S6, S7) |
| A7 | Editor fear: worried about changing the mammoet.com site by mistake; changes need an external company | Annette | reported | Separate site and roles in Payload (FocusReactive) |

**Wishes:**
- A homepage carousel of courses, one click to each course, editable by the team, with photos and icons or logos.
- Click through to other country academies (UK, USA).
- Chat integrated with Teams (out of SOW: no chatbot; record as roadmap).
- Integrated landing page creation (same wish as the marketing team).

**Annette's mock-up** (received 20 Oct, `client_docs/Academy training page mock-up (Annette) 2026-10-20.png`, Dutch): course "Hoogwerker 3A en 3B (IPAF)". Menu: TCVT opleidingen en bijscholingen, SSVV opleidingen, Overige opleidingen, Over ons, Worldwide, Contact. Page: title, "Terug naar homepage", photo left; key facts with icons on the right: duration (2 days), max group size (6), entry requirements (VCA certificate, 18+, own PPE), location (Hoogvliet, Rotterdam), learning outcomes with "lees verder"; eligibility badges (SOOB, code 95).
- What it tells us: key facts first, no scrolling (answers A2); menu by certification scheme; "Worldwide" is her route to the UK and USA academies; subsidy and code 95 eligibility matter to buyers.
- What it does not show: dates or sessions, price, and a booking or enquiry button (an editor toolbar covers the area below the facts, possibly a button). SOW scope is sessions, dates, locations and an enrolment enquiry, so these must be added. Ask on 27 Oct.

