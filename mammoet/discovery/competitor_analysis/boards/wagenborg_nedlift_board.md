# 9. Wagenborg Nedlift - competitor board

Source: `sites/wagenborg_nedlift.md` (desk review 20 Oct 2026, request location not recorded, logged out, raw HTML fetched with curl, no browser render, no screenshots). Template: `_board_template.md`. Client's words: none. The client PDF lists "Wagenborg Nedlift" with a link and no comment.

## 1. Value proposition

| Question | Stickies |
|---|---|
| Who is the site for? | Crane rental and heavy transport customers in the Netherlands and northern Germany. Dutch edition on .nl, English on .com, German on wagenborg.com/de. ([home](https://www.wagenborgnedlift.nl/)) |
| | Also repeat rental customers: WagenborgOnline, an online crane-ordering app, is in the main menu. ([WagenborgOnline](https://www.wagenborgnedlift.nl/wagenborgonline)) |
| What problem or job does it solve? | Horizontal, vertical and heavy transport. Two service menus: Expertise (Branches, Engineering, Load testing, Machineverhuizing) and Verhuur (cranes, heavy transport, jacking and skidding, lifting systems, road plates). |
| What value does a crane rental customer get? | A phone button in the hero, FAQs on rental pages, and an online tool to pick a suggested crane and book a date (per the page text). ([Kraanverhuur](https://www.wagenborgnedlift.nl/verhuur/kraanverhuur)) |
| What value does a project customer get? | 13 cases with a tag filter and name search, and an autoplay project video on the homepage. No country filter, no dates on cards. ([cases](https://www.wagenborgnedlift.nl/cases)) |
| What is its main competitive advantage, as the site tells it? | Home-market reach: 9 branches in the Netherlands plus one in Germany. H2 "Jouw specialist in horizontaal, verticaal en zwaar transport". ([contact](https://www.wagenborgnedlift.nl/contact)) |
| What does it try to do better than the alternatives? | Self-service rental: WagenborgOnline banners on home and equipment pages ("Kraan huren? Regel het handig met WagenborgOnline!"). **So what:** Mammoet's direct home rival already treats standard crane rental as an online product. |

## 2. User jobs and needs

| User type | Job | How the site handles it | Support |
|---|---|---|---|
| Crane rental customer | 1. Find the right crane near me | 12 equipment classes with "Meer informatie". Crane choice is pushed to WagenborgOnline. Local town pages exist but only through site search. | poorly supported (WagenborgOnline not checked) |
| | 2. Check specs and availability | Telescopic crane page: SEO text and FAQ ("vanaf 50 ton tot en met 700 ton"). No model list, no spec table, no PDF. Availability only in WagenborgOnline (not opened). | not supported on the site |
| | 3. Ask for a quote from the local branch | Phone and email in the hero (0 clicks). Contact form has no topic or branch field. All branches share one email. | poorly supported |
| Project manager | 1. Find proof of a similar project in my region | 13 cases, 12 tags that mix service, sector and topic. No country filter. Cases name places (Veendam, Wesel, Pärnu, Duisburg, Salzbergen). | poorly supported |
| | 2. Understand the services and engineering | Expertise menu with Engineering, Load testing and Machineverhuizing pages. Sector strip of 8 that all go to one page. | well supported for services, poorly for sectors |
| | 3. Reach the right person | Named regional account managers (Noord, Oost) on the crane rental page, but both link to the central number. Branch list has no names. | poorly supported |
| Used equipment buyer | 1. Find a unit with specs | No used equipment section found. | not supported |
| | 2. Ask for a price or tech sheet | | not supported |
| Investor | 1. Find results, reports, governance | None on the site. Parent Royal Wagenborg not checked. | not supported |

## 3. Experience / user journey

| Stage | Stickies | Screenshots to take |
|---|---|---|
| Arrive | Autoplay hero video (Vimeo), short H2, a "Bel ons +31 88 050 5100" button, then 3 cases and 3 news. Content-first without heavy copy. | Home, first screen with the video ([home](https://www.wagenborgnedlift.nl/)) |
| | No location-aware suggestion. Request location not recorded, so the geo answer is not known. | |
| Orient | Services first: Expertise and Verhuur lead the main menu. Short menu, two levels. Closest to Mammoet's brief in this group. | Menu open on Expertise and Verhuur |
| | Sector strip "Oplossingen in jouw branche" has 8 sectors that all link to the same /expertise/branches page. Looks like navigation, delivers none. | Sector strip on home; [Branches](https://www.wagenborgnedlift.nl/expertise/branches) |
| Local relevance | Language select only (NL, EN, DE), three hosts, no country routing. EN news has items not in the NL list. | Language select open; [EN news](https://www.wagenborgnedlift.com/news) |
| | Local town page "kraanverhuur in Enschede" exists but is not linked from navigation. **So what:** local content that only Google can find. Mammoet should link local pages from the site. | [Kraanverhuur Enschede](https://www.wagenborgnedlift.nl/diensten/kraanverhuur/kraanverhuur-enschede) |
| | Contact lists 9 branches with addresses, one shared email, mostly one central number. No map found in the HTML. | [Contact](https://www.wagenborgnedlift.nl/contact) |
| Proof | 13 cases over 2 pages, 12 tags plus All, name search. No country filter, no dates on cards. "Werken bij" (careers) is one of the case tags. | [Cases](https://www.wagenborgnedlift.nl/cases), with a tag selected |
| | Project videos are posted as news items, for example the Veendam transformer transport (19 June 2026). | [News](https://www.wagenborgnedlift.nl/nieuws) |
| Equipment | 12 class tiles. Class pages are SEO text and FAQ, no specs. The online tool replaces the spec sheet. **So what:** easy to beat on specs, but the online booking sets a bar for rental. | [Materieel](https://www.wagenborgnedlift.nl/materieel); [Mobiele telescoopkraan](https://www.wagenborgnedlift.nl/materieel/mobiele-telescoopkraan) |
| Contact and enquiry | Phone in the hero (0 clicks), WagenborgOnline (1 click). Contact form has no topic or branch field. | Contact form (do not submit); [WagenborgOnline page](https://www.wagenborgnedlift.nl/wagenborgonline) |
| | Named account managers Noord and Oost on the crane rental page, both linked to the central number. | Account manager block on [Kraanverhuur](https://www.wagenborgnedlift.nl/verhuur/kraanverhuur) |
| After enquiry | Not checked (no form submitted, WagenborgOnline flow not walked). | |
| Search and AI | Keyword search works: "rupskraan" returned 16 results. WagenborgOnline is a guided crane selector, not tested. | [Search "rupskraan"](https://www.wagenborgnedlift.nl/zoeken?search=rupskraan) |

## 4. Features and relevance for Mammoet

| Feature | Relevance for Mammoet |
|---|---|
| Online crane ordering app (WagenborgOnline) in the main menu | A strong "crane rental bigger and bolder" move. Mammoet could pilot it for standard rental. Flow not checked. |
| Autoplay project video hero with a short headline | Content-first, as the Audi F1 reference asks. Adopt. |
| FAQ block on each rental page | Answers price, lead time, operator and hybrid questions in place. Adopt. |
| Named regional account managers on a service page | Good idea. Adapt: give each person a direct line and link them from the branch list. |
| Case tag filter plus name search | Base for a project library. Adapt: separate service, sector and country facets, and add dates. |
| Sector strip where all 8 sectors go to one page | Avoid. |
| Local SEO pages not linked from the site; dead footer link (`#`); 404 on the old branch URL | Avoid. Small breaks erode trust. |

## 5. Visual quality and design

Not filled yet: needs Sasha's screenshots. No browser render was done in the desk review.

| Criterion | Stickies |
|---|---|
| Visual hierarchy | not checked |
| Typography | not checked |
| Content design | Equipment pages are SEO text and FAQ, not specs. |
| Brand expression | not checked |
| UI consistency | not checked |
| Interaction details | not checked |
| Motion and micro-interactions | Autoplay hero video on the homepage (seen in the HTML, not watched). |
| Overall perceived quality | Dead footer link "Werken bij Wagenborg" (`#`) and 404 on [branch-offices](https://www.wagenborgnedlift.com/branch-offices). Rest not checked. |

## 6. Questions after the analysis

| Question | Stickies |
|---|---|
| What does everyone already have, without which Mammoet would not be competitive? | Services before sectors. A phone number on the first screen. A branch list. A case library with some filter. |
| What does this competitor do especially well? | Online crane ordering in the main menu. Video-first homepage. FAQs on rental pages. Named regional account managers. |
| What does the market solve poorly? | Specs on the equipment page. Routing to a local person. Sector pages that are real pages. Visible freshness (no news for 4 months). |
| Where can Mammoet create a better experience? | Rental that pairs online booking with real specs: an equipment page with specs, photos and project links that hands off to a quote or booking, routed to a named regional person with a direct line. |

Open questions: how WagenborgOnline works end to end; visual and mobile quality; whether the contact page shows a map after cookie consent; HSEQ and ESG pages; German edition content; what the homepage shows from a Dutch IP.
