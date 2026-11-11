# 4. Barnhart - competitor board

Source: `sites/barnhart.md` (desk review 20 Oct 2026, from Kyiv Oblast, Ukraine, logged out; raw HTML with curl, blog also rendered in a browser). Template: `_board_template.md`. Client's words: none; the PDF lists "Barnhart" with a link and no comment.

Context: family-owned US heavy lift and heavy haul firm from Memphis, founded 1969. 71 branch cards: 62 in the US, 9 in Western Canada (ex-NCSG). Clicks were counted from links in the HTML, not clicked through.

## 1. Value proposition

| Question | Stickies |
|---|---|
| Who is the site for? | US and Western Canada customers who need a lift or a heavy haul from a nearby branch. US English only. ([home](https://www.barnhartcrane.com/)) |
| | Also job seekers (Careers, off-domain), surplus buyers and people checking a data incident: "Notice of Data Security Incident" sits in the utility row. |
| What problem or job does it solve? | Lift and move heavy things. Lift covers Crane Service, Heavy Lift Cranes, Innovative Rigging, Machinery Moving; Transport is the second line. ([lift](https://www.barnhartcrane.com/lift/)) |
| What value does a crane rental customer get? | A quote in 1 click from home, or 2 via a branch with the branch pre-filled. ([locations](https://www.barnhartcrane.com/locations/)) |
| What value does a project customer get? | A Major Project form on the contact page and 128 videos on site. Project pages are short text only. ([contact](https://www.barnhartcrane.com/contact/), [videos](https://www.barnhartcrane.com/videos/)) |
| What is its main competitive advantage, as the site tells it? | A dense branch network ("Over 70", 71 listed), each branch with its own yard fleet and quote link. ([locations](https://www.barnhartcrane.com/locations/)) |
| What does it try to do better than the alternatives? | Get the lead to the right branch without asking the visitor. The branch rides into the quote form as a hidden field. **So what:** the cleanest local routing in our set; Mammoet should adopt it. |

## 2. User jobs and needs

| User type | Job | How the site handles it | Support |
|---|---|---|---|
| Crane rental customer | 1. Find the right crane near me | Locations page with Mapbox map, address or ZIP search, "Find Me", 71 cards. Branch pages list the local yard fleet (e.g. Decatur). ([Decatur](https://www.barnhartcrane.com/decatur-alabama/)) | well supported |
| | 2. Check specs and availability | 34 equipment cards with Category and Sub-Category filters. Detail pages are one line, no specs, no load chart. No availability. ([CC8800](https://www.barnhartcrane.com/cc8800/)) | poorly supported |
| | 3. Ask for a quote from the local branch | GET A QUOTE on every branch card and page passes the branch (`?Branch=002 Decatur, AL`) into a hidden Formstack field. Routing after submit not verified. | well supported |
| Project manager | 1. Find proof of a similar project in my region | 155 projects, alphabetical by job type, no filter, no date, duplicates. Branch pages have no local projects. | not supported |
| | 2. Understand the services and engineering | Service pages under Lift and Transport; videos filter by category and industry. Project pages are short text. | well supported |
| | 3. Reach the right person | Contact splits into Crane & Rigging, Heavy Transport, Major Project, General Information forms. No named person anywhere. | poorly supported |
| Used equipment buyer | 1. Find a unit with specs | Surplus on-domain with a type filter, linked in the footer only. ([surplus](https://www.barnhartcrane.com/surplus/)) | not checked in depth |
| | 2. Ask for a price or tech sheet | | not checked |
| Investor | 1. Find results, reports, governance | None. Family-owned, no investor page seen. | not supported |

## 3. Experience / user journey

| Stage | Stickies | Screenshots to take |
|---|---|---|
| Arrive | Homepage shows 4 "Featured Videos". No location-aware suggestion seen from Ukraine; US and Canada not checked. ([home](https://www.barnhartcrane.com/)) | Home, first screen |
| Orient | Services first: Lift, Transport, then Industries, Locations, Videos, Contact. Projects, Equipment, News and Surplus live only in the footer. | Main menu; footer |
| | Quote links carry their context: Lift's "Get a Quote" passes `?interest=Service:Crane And Rigging Services`. ([lift](https://www.barnhartcrane.com/lift/)) | Lift page with "Get a Quote" |
| Local relevance | Decatur branch page: history, 15 towns served, local yard fleet. **So what:** good base; add local projects, a named rep and local video. ([Decatur](https://www.barnhartcrane.com/decatur-alabama/)) | Decatur branch page |
| | Edmonton branch page: two generic paragraphs, no local projects. A local Edmonton video exists but is not linked from it. ([Edmonton](https://www.barnhartcrane.com/edmonton-alberta/), [video](https://www.barnhartcrane.com/video-352-tires-and-745-kilometres-heavy-haul-through-edmonton/)) | Edmonton branch page |
| | Canada loops across two domains. Locations sends to ncsg.com, ncsg.com links back, Edmonton links out to an NCSG page whose phone link dials a different number than it shows. **So what:** avoid; one domain, one phone per branch. ([NCSG Edmonton](https://ncsg.com/location/edmonton/)) | ncsg.com home; NCSG Edmonton page with the phone link |
| | No French, no hreflang, no language or country selector. | |
| Proof | 128 videos on site (Wistia) with category and industry filters. List is undated. ([videos](https://www.barnhartcrane.com/videos/)) | Videos page with a filter applied |
| | 155 projects, alphabetical, no filter, no date, duplicates ("Bridge Girder Set" twice). Project pages have prev/next only. ([projects](https://www.barnhartcrane.com/projects/), [example](https://www.barnhartcrane.com/bowl-mill-remove-and-replace-arizona/)) | Projects list; one project page |
| | Blog: latest post 13 Jul 2026, nothing in the last 3 months. Footer NEWS redirects to Blog. ([blog](https://www.barnhartcrane.com/blog/)) | Blog list with dates |
| Equipment | 34 cards with two filters, but detail pages are one sentence ("nominal capacity of 1600 tons"). No specs, load chart, projects or quote. ([equipment](https://www.barnhartcrane.com/equipment/), [CC8800](https://www.barnhartcrane.com/cc8800/)) | Equipment list; CC8800 detail page |
| Contact and enquiry | Branch quote via hidden Branch field in Formstack, filled from the URL. ([form](https://barnhart.formstack.com/forms/branch_quote_form)) | Branch quote form opened from Decatur (do not submit) |
| | Contact page splits by need into 4 forms. ([contact](https://www.barnhartcrane.com/contact/)) | Contact page |
| After enquiry | Not checked (no form submitted). | |
| Search and AI | No site search box seen in the header HTML. A JavaScript search was not checked. | Header, rendered |

## 4. Features and relevance for Mammoet

| Feature | Relevance for Mammoet |
|---|---|
| Branch carried into the quote form as a hidden field | Adopt. The lead reaches the right office without the visitor choosing one. |
| Service carried into the quote form (`?interest=Service:...`) | Adopt. Same routing logic for services; fits "services first". |
| Locations page with map, address search, "Find Me" and a quote per branch | Adapt for the ABB-style office map. Add a named person per branch. |
| Branch page with local fleet and areas served | Adapt. Add local projects, a named rep and local video. |
| Video library with category and industry filters | Adapt. Link videos to branch and equipment pages, and show dates. |
| Contact split by need (crane, transport, major project, general) | Adapt for "what do you need" entry points. |
| Two domains for one country, with loops | Avoid. |
| One-line equipment detail pages | Avoid. No specs, no proof, dead end. |

## 5. Visual quality and design

Not filled yet: needs Sasha's screenshots. Only the blog was rendered in a browser.

| Criterion | Stickies |
|---|---|
| Visual hierarchy | not checked |
| Typography | not checked |
| Content design | Project list sorted alphabetically by job type, with duplicates and no dates. |
| Brand expression | Two brands for Canada: Barnhart on barnhartcrane.com, "Barnhart - NCSG" on ncsg.com. ncsg.com says "Over 60 Branches", barnhartcrane.com "Over 70". |
| UI consistency | not checked |
| Interaction details | Blog sidebar has a Facebook like box with no posts. |
| Motion and micro-interactions | not checked |
| Overall perceived quality | not checked |

## 6. Questions after the analysis

| Question | Stickies |
|---|---|
| What does everyone already have, without which Mammoet would not be competitive? | Services before sectors in the menu. A quote within 1 to 2 clicks. A branch or office list. |
| What does this competitor do especially well? | Local routing: branch and service carried into the quote form. A locations map with "Find Me". A filterable on-site video library. |
| What does the market solve poorly? | Projects by region, dated and filtered. Equipment detail with specs. A named local person. |
| Where can Mammoet create a better experience? | Take Barnhart's branch routing and add what it lacks: on each local page, local projects, local videos and a named person, all feeding the same pre-filled quote. |

Open questions: geo behaviour for US or Canadian visitors; JavaScript menus or search in the header; whether branch quotes are really routed; video dates; Surplus depth; visual and mobile quality.
