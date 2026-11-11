# 6. Bigge - competitor board

Source: `sites/bigge.md` (desk review 20 Oct 2026, from Kyiv Oblast, Ukraine, logged out, non-essential cookies declined; raw HTML with curl, JavaScript pages read in a browser). Template: `_board_template.md`. Client's words: none; the PDF lists "Bigge" with a link and no comment.

Context: US crane rental and sales company from San Leandro, CA, over 110 years in business. 21 US branches, none in Canada.

## 1. Value proposition

| Question | Stickies |
|---|---|
| Who is the site for? | US buyers who rent or buy cranes, or need parts and service. US English only. ([home](https://www.bigge.com/)) |
| | Also job seekers (Careers on-domain) and crane owners who want to sell ("Sell Your Crane" in the footer). |
| What problem or job does it solve? | Rent, buy or service a crane. Second header row: Crane Sales, Crane Rental, Parts & Service, Crane Charts, Tower Crane & Hoist, Industries Served, Crane Safety. |
| What value does a crane rental customer get? | A searchable fleet with specs and load charts, a quote in 1 click, and a phone number for rental in the header. ([crawler cranes](https://www.bigge.com/crane-rental/crawler-cranes/)) |
| What value does a project customer get? | Little. Engineered heavy lift is mentioned but not shown as a service area. No "project services" entry. |
| What is its main competitive advantage, as the site tells it? | Fleet depth and history: faceted inventory with load charts, over 110 years in business. |
| What does it try to do better than the alternatives? | Get the visitor to the right desk fast. Three intent cards on the homepage: "Call Crane Sales", "Call Crane Rental", "Call Our Parts Team". **So what:** a clear "what do you need" start, close to the client's wayfinding ask. |

## 2. User jobs and needs

| User type | Job | How the site handles it | Support |
|---|---|---|---|
| Crane rental customer | 1. Find the right crane near me | Fleet by type with Equipment Type, Capacity (ton range) and Manufacturer filters. Footer: Rent a Crane by Location, by Type. Location does not filter the fleet. | well supported |
| | 2. Check specs and availability | Detail page: max capacity, boom range, winches, load chart link, "View 2 Available For Sale". Rental availability not shown. ([LR 11000](https://www.bigge.com/crane-rental/cranes/liebherr-lr-11000/)) | well supported |
| | 3. Ask for a quote from the local branch | Branch "Request a Quote" opens a modal with Job Site City and State. No branch field in the form DOM. Local phone on the branch page. ([Houston](https://www.bigge.com/crane-rental/houston-tx/)) | poorly supported |
| Project manager | 1. Find proof of a similar project in my region | 76 "Cranes at Work" stories, topic categories only. The promised filters by location, crane type and industry were not seen. Latest story 9 Aug 2024. ([news](https://www.bigge.com/news-media/)) | not supported |
| | 2. Understand the services and engineering | No project services or engineered lift area. 21 industry pages. | poorly supported |
| | 3. Reach the right person | Contact splits by intent (Rental, Sales, Parts, Something Else), each with a central 713 number. No named people. ([contact](https://www.bigge.com/contact/)) | poorly supported |
| Used equipment buyer | 1. Find a unit with specs | Crane sales on-domain; rental pages cross-link to units for sale. Search facet "Cranes for Sale". | well supported |
| | 2. Ask for a price or tech sheet | Sales phone (713) 595-1071 in the header; load charts hub. Sales form not checked. ([crane charts](https://www.bigge.com/crane-charts/)) | not checked in depth |
| Investor | 1. Find results, reports, governance | None. Privately held. | not supported |

## 3. Experience / user journey

| Stage | Stickies | Screenshots to take |
|---|---|---|
| Arrive | Hero carousel with "New Liebherr All-Terrain Cranes, 12-Month LPO Program" and "Request a Quote". Three intent cards with phone numbers. ([home](https://www.bigge.com/)) | Home, first screen with the carousel and intent cards |
| | Three "Bigge in Action" stories on the homepage, all from Jun to Aug 2024. **So what:** old stories on the homepage signal a dormant site; avoid. | Home, "Bigge in Action" block |
| | No location-aware suggestion seen from Ukraine; US not checked. | |
| Orient | Transaction axis first (Sales, Rental, Parts & Service, Charts), Industries Served sixth. Search box leads the header. | Header, both rows; Company menu open |
| | Most pages opened end with "Can't find what you're looking for?" and a phone number. | Footer of a load chart page |
| Local relevance | 21 branches grouped by region with a map. The map stayed on "Loading map..." after cookies were declined. ([locations](https://www.bigge.com/locations/)) | Locations page with the loading map |
| | Houston branch page: Google map, address, phone, 12 towns served, loading hours, equipment types. No local projects or people. ([Houston](https://www.bigge.com/crane-rental/houston-tx/)) | Houston branch page |
| | No hreflang, no language or country selector. US only. | |
| Proof | News categories: Company News (53), Cranes at Work (76), Press Releases (32) and three more. Only topic categories seen. ([news](https://www.bigge.com/news-media/)) | News page with categories |
| | Latest item 28 Sep 2026, the one before 17 Jul 2025. Latest "Cranes at Work" story 9 Aug 2024. ([cranes at work](https://www.bigge.com/news-media/cranes-at-work/)) | Cranes at Work list with dates |
| | Media Gallery is a historical photo archive. Stories are text with photos. ([media gallery](https://www.bigge.com/media-gallery/)) | Media Gallery |
| Equipment | 42 crawler listings with filters for type, capacity range and manufacturer, card or list view. **So what:** the best equipment browsing in our set; the bar Mammoet must beat. ([crawler cranes](https://www.bigge.com/crane-rental/crawler-cranes/)) | Crawler list with the capacity filter set |
| | Detail page has specs, "Request Rental Quote", load chart, phone, "Report an inaccuracy" and a link to units for sale. No link to projects. ([LR 11000](https://www.bigge.com/crane-rental/cranes/liebherr-lr-11000/)) | LR 11000 detail page |
| Contact and enquiry | Quote modal asks for job site city and state, project details, contact. From a branch page, the branch is not in the form. ([Houston](https://www.bigge.com/crane-rental/houston-tx/)) | Quote modal from the Houston page (do not submit) |
| | Contact splits by intent, each with a central 713 number. ([contact](https://www.bigge.com/contact/)) | Contact page |
| After enquiry | Not checked (no form submitted). | |
| Search and AI | Keyword search with facets. "LR 1300" returns 74 results: Attachments for Sale (21), Cranes for Sale (2), Crane Information (23), General Page (28). Not AI. ([search](https://www.bigge.com/search/?q=LR+1300)) | Search results for "LR 1300" with facets |

## 4. Features and relevance for Mammoet

| Feature | Relevance for Mammoet |
|---|---|
| Faceted fleet inventory with capacity range filter and spec cards | Adopt. The client wants a better equipment page; this is the reference. |
| Equipment detail with quote, load chart and "for sale" cross-link | Adapt. Add "projects this crane did" to beat it. |
| Faceted keyword search across inventory, charts and pages | Adapt as a base for guided or AI search on equipment. |
| Intent entry points (rent, buy, parts) with phone numbers | Adapt. Mammoet would use crane rental and project services. |
| "Can't find what you're looking for?" plus phone at page end | Adopt. A cheap safety net against getting lost. |
| Branch quote without branch context | Avoid. The local page loses local routing at the moment of conversion. |
| Old project stories on the homepage | Avoid. |

## 5. Visual quality and design

Not filled yet: needs Sasha's screenshots.

| Criterion | Stickies |
|---|---|
| Visual hierarchy | not checked |
| Typography | not checked |
| Content design | Phone numbers by intent appear in the header, on the homepage cards and on the contact page. |
| Brand expression | not checked |
| UI consistency | not checked |
| Interaction details | Fleet list switches between card and list view. Detail pages have "Report an inaccuracy". |
| Motion and micro-interactions | Hero carousel on the homepage. |
| Overall perceived quality | Locations map did not load after cookies were declined. |

## 6. Questions after the analysis

| Question | Stickies |
|---|---|
| What does everyone already have, without which Mammoet would not be competitive? | A quote within 1 to 2 clicks. A branch or office list. Service or intent entry points before sectors. |
| What does this competitor do especially well? | Equipment: faceted fleet, specs, load charts, rent and buy cross-links. Faceted search. Intent entry points with phone numbers. |
| What does the market solve poorly? | Linking equipment to projects. Fresh, filterable project proof. Branch routing at the quote. |
| Where can Mammoet create a better experience? | An equipment page at Bigge's level that also shows the projects each crane did and sends the quote to the local branch. Bigge has the specs, but no proof and no routing. |

Open questions: whether the branch quote sends the branch; the Locations map with cookies accepted or from the US; News filters by location, crane type and industry; total fleet count; geo behaviour for US visitors; visual and mobile quality.
