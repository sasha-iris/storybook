# Maersk: reference card

- URL: https://www.maersk.com/
- Type: inspiration (not a competitor, not scored)
- Checked on: 2026-10-20, logged out, desktop browser at 1024 px, "Essential only" cookies. Language EN.

## Client's words

- "a complex global company that tries to help people get to where they want to be"
- Homepage entry cards: How to get started / Ready to book / Become a logistics expert.
- "Maersk differentiates between Industries and Services" in the mega menu.
- "Ask Maersk" AI search panel with popular searches, common tasks, FAQ topics.
- The client wants Mammoet to show "Crane rental and Project services first, bigger and bolder".

## What the pattern is and how it works

### 1. Homepage, top to bottom ([maersk.com](https://www.maersk.com/))

1. Hero carousel. Today: "Go the distance with seamless inland transport", buttons "Explore our services" and "Contact us". Other slides are about customs and warehousing.
2. Alert bar: "Middle East Situation. Stay up to date with our latest information, links and guidance here." with "Read updates" and a Close button.
3. Three entry cards, side by side, each with one button:
   - "How to get started": "Whether you need to find prices, place a booking, submit documents, or track your cargo, our step-by-step guides will help you find your way around." Button "Get started" to `/support/get-started`.
   - "Ready to book?": "Sign up to book, manage and pay your shipments online..." Button "Register now" to `/portaluser/register/`.
   - "Become a logistics expert": "Discover insights, introductory videos, explanatory articles..." Button "View all explainers" to `/logistics-explained`.
4. "Be ready for anything to go all the way" with "Logistics services and solutions".
5. "The Maersk East-West Network".
6. "The Logistics Trend Map".
7. "Industry sectors": 8 tiles: FMCG, Retail, Fashion & Lifestyle, Chemicals, Perishables, Automotive, Pharma & Healthcare, Technology.
8. "Latest insights" and "Latest news". The news block showed "No featured articles found" and "Error occurred" on our visit.

The three cards split visitors by stage, not by product: new (guide), ready (account), learning (explainers). Each card has one action.

### 2. Mega menu: services and industries

Top-level items in the header menu (DOM 2026-10-20): Prices, Book, Schedules, Tracking, Manage, Services, Company. Utility: Ask Maersk, language (EN plus 12 languages), notifications, Support, Contact Us, Register, Login.

"Services" opens columns ([maersk.com](https://www.maersk.com/)):
- **Transport**: Ocean Transport, Inland Transport, LCL, Air Freight, Maersk Ground Freight Transport. Each with a one-line benefit ("Ship with stable rates and assured space").
- **Store**: Warehousing, Depot, Cold Storage.
- **Clear & Protect**: Maersk Customs Services, Cargo Risk Management.
- **Logistics Management**: Digital Services, Maersk E-Commerce, Cold Chain Logistics, Lead Logistics, **Maersk Project Logistics** ("Large-scale industrial projects"), Decarbonising Logistics.
- **By Industry**: FMCG, Fashion & Lifestyle, Retail, Chemicals, Automotive, Technology, Pharma & Healthcare, Perishables.
- A promo slot: "Inland Transport. Move your cargo seamlessly by road, rail, or barge..." with "Our Services".
- "View all Logistics Services" to `/logistics-solutions`.

So "industries" are not a separate top-level menu. They are the last column inside Services. Services come first and are grouped by job (transport, store, clear, manage). Each item has a short benefit line.

"Book" opens: Ocean Transport (Containers), LCL, Air Freight, a "Features" list, Register / Log in.
"Company" opens a "Help" column: Why Maersk?, Get Started With Maersk, Local Information, Support, Contact Us.

### 3. Ask Maersk panel

1. Header icon "Ask Maersk" (links to `/search` without JS) opens a right-side panel over the page ([maersk.com](https://www.maersk.com/)).
2. Top: a yellow notice "Maersk Operations updates on situation in the Middle East." with "Read more".
3. A large text box "How can I help?" with a 0 / 100 character counter and a send button. Hint below: "Use our AI search to explore services, track shipments and get logistics help."
4. Below, before typing, three link lists:
   - **Popular searches**: MyFinance, Tare Weight Finder, Local Information & Routes, Verified Gross Mass (VGM), Careers.
   - **Common tasks**: Find a Price, Request Delivery Order, View Shipment Details, Buy Additional Freetime, View Open Invoices.
   - **FAQ topics**: Prior to booking, Booking, Documentation, Cargo/Container.
5. Footer box: "Looking for a specific support topic or guide? Visit our Help centre."

The useful part for Mammoet is the empty state: before anyone types, the panel already offers the top tasks. That works even without AI.

## Section types it implies

1. Hero carousel with two actions
2. Dismissable alert or notice bar
3. Entry cards by visitor stage (3 cards, one action each)
4. Services overview grid
5. Network or coverage map block
6. Industry tile grid
7. Insights rail
8. News rail
9. Mega menu with grouped service columns, benefit lines, an industry column and a promo slot
10. Search panel with empty-state lists (popular searches, common tasks, FAQ topics)
11. Help centre link block

## Fit for Mammoet

- Entry cards by stage: **adopt**. Mammoet can use "Rent a crane", "Plan a project", "Learn how heavy lifting works" (Piet explains) as three doors.
- Services first, industries as a column: **adopt**. This is exactly the client's ask. Put Crane rental and Project services as the two biggest columns or a two-tile split above the rest, with sectors in a side column.
- Benefit line under each menu item: **adopt**.
- Ask Maersk empty state (task lists): **adopt** as a search overlay with curated links.
- AI answer box: **adapt** or defer. Mammoet's tasks (quote, find an office, find a crane spec) are fewer than Maersk's; a curated search may be enough at launch.
- Account, booking and pricing tools: **avoid** unless Mammoet plans online rental booking (to confirm with the client).

## Scope flags

- AI search: needs a search index, an LLM, content governance and answer quality testing. Outside a standard CMS build. Curated empty-state lists are standard.
- Mega menu with promo slot: needs CMS-managed menu content. Standard but design-heavy.
- Network map and Trend Map: interactive maps are custom builds.
- 13 language versions: translation cost.
- Alert bar: standard, needs a global CMS setting.

## Not verified

- What Ask Maersk returns after typing a question: not checked (we did not submit a query). We cannot say whether it answers in prose, shows links, or both.
- Whether the panel content changes by country or login: not checked.
- The "East-West Network" and "Logistics Trend Map" blocks: headings seen, interaction not checked.
- The Maersk Project Logistics page itself: not checked.
- Mobile menu: not checked.
