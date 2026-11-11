# Mammoet.com home page and navigation: brief for a clickable prototype

Read this file first. It overrides older documents in this package where they conflict.

## 1. The job

Build a clickable prototype of the mammoet.com home page and main navigation, desktop and phone, strictly on the Mammoet brand book.

Client: Mammoet (heavy lifting and transport). Agency: Habitat. Design lead: Sasha. Approver now: Justin Vreugdenhil. Patricia Alonso is the main stakeholder, on leave for 2 weeks from 30 Oct.

Justin gets updated designs with a Loom by end of Friday 6 Nov and replies before Monday 9 Nov midday.

Starting point: `04_reference/mammoet_home_final_2026-11-04.html`. Open it at 1440 wide. It has the structure, the real grid, working menu and sample content. Keep the structure and the logic. Raise the visual craft and interaction quality. Do not restart.

Justin's words: the concepts are "ninety ninety-five percent there". Do not reinvent.

## 2. What must be clickable

Full pages only. Never fragments.

1. Home page with three hero options, switchable from a small review control:
   - A: full width moving hero, title on it, CTA.
   - B: video in a frame on a red field, wider than 16:9, title above it.
   - C: full width hero with the I need strip along its bottom. In C the choice tiles below the hero are hidden, because the strip offers the same four choices.
2. Two menu options, switchable from the same review control, labelled Menu row and Menu button. Both open the same big menu content. Show both, because Justin's written preference is unclear (section 9). Menu row is described next. Menu button: logo, Search, location, Contact, Menu at every width. It opens a full height menu under the header: main items in 3 columns on the left, the content of the selected item in the middle 6 columns, More from Mammoet in the last 3 columns. Page behind does not scroll.
3. Menu row option: horizontal main menu from 1200 px up: Crane rental, Projects, Equipment, About us, News, then Search, location and a Contact button on the right. Chevrons on every item with a dropdown. News is a plain link with no chevron.
4. Click opens a big dropdown across the full width. Click again, Esc, click outside, or scroll closes it. Header row must not move or resize between states. All dropdowns have one height.
5. Below 1200 px, in both options: Menu button, full screen menu, items expand in place on the phone.
6. Header is transparent on the hero, solid red with the white logo after scrolling.
7. Location prompt on first load: We assume you are in Canada. Is this correct? Yes, Change. These are Patricia's words.
8. Quick quote form with focus, error and sent states. Sent state says a reply within 24 hours and a copy to you.
9. Yellow hover on tiles, cards and CTAs.

Pages other than the home page are out of scope for now. Links that lead elsewhere can go to a simple stub page with the page title and the same header and footer. Sasha has not confirmed this, so say what you did.

## 3. Sample visitor and content

Sample visitor: Canada, English. Use the copy already in the HTML. It comes from the concepts the client has already seen (see `04_reference/concept_v1_page1_render.png` and the HTML).

Important: names, phones and figures such as Alex Lindqvist, 140 people, 184 projects, 4,200 T are sample content from our own concepts. They are not verified Mammoet facts. Never present them as real, and do not invent more. Marketing provides final copy.

Photos are in `02_brand/photos_brand_book` and `03_concepts_photos`. They are not matched to the projects named next to them.

## 4. Page order

Priority order comes from the client's votes on 29 Oct (`05_project_knowledge/homepage_block_structure_v1.md`) plus Justin's feedback.

1. Hero
2. Clear choices in the grid: Crane rental and Projects as large tiles, Used equipment and Investors smaller
3. Happening near you: vertical project cards, plus a local contact card
4. Latest from our sites: social posts read on the site, instead of news
5. Flexible block for this market: editors choose a campaign, a sector such as nuclear in Canada, or a seasonal Academy note
6. Quick quote, next to one line on what Mammoet does: From first move to final position
7. Careers: small, not at the top
8. Mammoet in Canada at a glance, half and half with a photo in a frame, then local offices
9. Footer with every entry point, including all sectors

## 5. Menu content

Every dropdown is four blocks of 3 columns each, on the page grid: links, two cards, More from Mammoet. No grey boxes inside. See the HTML.

- Crane rental: Rent a crane in Canada, quick quote, crane types, two local contacts.
- Projects: Case studies, Your country first, Filter by sector, Heavy lifting, Heavy transport, Industrial solutions, Training for your crew, two project cards.
- Equipment: Cranes, Transport, Special equipment, Fleet by capacity, two cards of used equipment for sale. This idea matters to Sasha: the menu itself shows what is for sale.
- About us: About Mammoet, Ethics and compliance, Safety, Sustainability, Investors and financial information.
- Contact: What do you need?, Locations, contact people.
- More from Mammoet, in every dropdown: Mammoet Academy with next course, Used equipment, Careers, Store.
- Off-white row at the bottom of the dropdown: Mammoet in Canada, offices, Locations, Change location.

## 6. Brand rules, all checked in the brand book

Full book: `02_brand` holds key pages as PNG and the text extract. The full PDF is separate (see section 11).

Grid (p. 31, 32):
- Margin = page diagonal / 48. Gutter = 75% of margin. 12 x 12. Narrow layouts can use 6 x 12, 12 x 6, 12 x 4.
- 1440 x 900: margin 35, gutter 26. 390 x 844: margin 19, gutter 15. 1920 x 1080: margin 46, gutter 35.
- "Stick to the grid. Align type, images, and elements." Every block edge sits on a column line. This is the point Sasha checks first.
- In CSS: `--m: round(hypot(100vw,100vh)/48, 1px); --g: calc(var(--m)*.75);`

Frames (p. 33, 34, 36, 37): a photo inside a colour field with an even margin around it. Splits 1/3 + 2/3, 1/4 + 3/4, 1/2 + 1/2, 5/12 + 7/12, 100%. Case thumbnails use the vertical formats. The HTML uses half the page margin inside frames. That value is our reading of the book, not a confirmed rule.

Colour (p. 17, 18, 21):
- Primary: red #FF0000, black #000000, white #FFFFFF.
- Secondary: off-white #F0EFEE, silver #8C8C8C, signal yellow #F7FF00. Yellow is for highlights, CTAs and hover.
- Pairs: red on black, red on white, black on red, black on white, white on red, white on black.
- Justin wants more off-white and silver to break up the dark.

Type (p. 13, 14, 15): Helvetica Neue LT Pro. No licensed font file is in this package. Use it if you have it, otherwise fall back to Helvetica Neue and say so.
- Title: 95 Black, all caps, tracking -25, leading 85%. No period at the end. Never break or hyphenate words.
- Sub-header: 75 Bold, caps or lowercase, tracking -25, leading 100%.
- Body: 55 Roman, tracking -10, leading 125, 140 or 150%.
- Caption: 75 Bold and 55 Roman, tracking -10.
- Big type draws attention, small type delivers detail.

Logo (p. 7, 8): `02_brand/logo`. Grey animal, white wordmark on red and black. Grey animal, red wordmark on white. Grey differs on red and on black. Do not redraw it.

Photography (p. 39, 41, 42): the world of big. Negative space, big versus small, natural colours, no HDR, no dramatic angles, emphasise the red, real people on the job, no models.

Icons (p. 47, 48): Google Material icons, plus Mammoet custom icons shown on p. 48.

Video titles (p. 60, 61): all caps, white or red, no plate. Subtitles signal yellow.

Note: p. 59 Website inspiration still shows sectors and arrows. The client's later decisions override it.

## 7. Client decisions

Justin, email 2 Nov (`01_client_inputs/email_justin_2nov.txt`, images in the folder next to it):
- The hero matters most. Moving footage, dynamic, can differ per country, a strong local title. Reference: Audi Revolut F1 site.
- A large title like the brand book cover "should not go on the homepage". The hero title stays strong, not huge. Video can be less tall and not 16:9.
- "Clean menu bar, elegant use of hero, clear choices below without being to direct as in the I NEED example."
- Push the bento grid, using Mammoet's grid, without Audi's rounded corners.
- "No arrows over the photo, no additional lines or unnecessary overlays."
- Home page structure liked.

Justin, call 3 Nov (`01_client_inputs/call_justin_3nov_summary_and_transcript.txt`):
- Stick closer to the brand book and the 12 x 12 grid. Modular blocks of 3, 4 or 6 columns, full width, 4 boxes, 2 boxes.
- Case thumbnails vertical, as in the brand book. Photos in frames.
- Remove dots, the mouse-following dot pattern, lines, arrows, brackets and rectangles around text. Yellow hover is fine.
- Hero footage changes about every two weeks.
- Move closer to Sasha's brochure-style wireframe, do not copy it, keep a large hero.
- He is 50/50 on the black I need bar and prefers cleaner. It was added for Patricia.
- The team said it would look for another way than dimming to keep hero text readable.

Working Session 2, 29 Oct (`01_client_inputs/working_session_2_29oct_notes.md`):
- Sectors leave the main menu. Filters, footer, flexible blocks. Project solutions is now just Projects.
- Crane rental is never fully hidden. Content per country sets the emphasis.
- Local first is the principle. Every page ends in a next step. Never let the user get lost. Motion only where it draws attention, no circus.
- Titles max 2 lines, descriptions max 4 lines.
- Contact prominent, like a call us button, not a block in the middle of the page.
- Social posts replace news on the home page. News in the menu. Investors not prominent.
- Not wanted on the home page: fleet by capacity, records, awards, certificates, store.

## 8. Sasha's own decisions on 4 Nov, which differ from the client's written input

Keep them. Sasha will explain them in the Loom.

1. Both menus are shown. Sasha prefers the horizontal row.
2. Used equipment and Investors tiles stay on the home page, as in Justin's email examples. This reverses the 29 Oct decision.
3. The I need strip stays as hero option C: two levels of text (small I need, large label), about 104 px tall on desktop, no icons, no arrows. Sasha found the icon version overloaded and a single thin line of text too cut down.
4. Tiles replace Patricia's What do you need? quiz.

## 9. Open points

- Menu: Justin wrote "Menu option B is my preference", "menu option B would look really nice here" next to the Audi hero, and "clean menu bar". He never says what B means. The 3 Nov call does not mention it. The only B in the Concepts file is "Variant B · Menu button only", shown open with its big menu, so he may have meant the button, the big open menu, or both. The Audi hero he shows has a burger. Sasha is asking him.
- Hero readability without a dim overlay. Current photos were chosen dark or naturally calm. A and C are not artificially dimmed in the latest HTML. Real footage per country will vary.
- Small ↗ marks on links to separate sites (hypothesis H6) versus Justin's no arrows.
- Hero refresh and per-country video: not yet checked with FocusReactive, the developers.
- Social posts on the site: effort not checked with developers.
- Not read by us: Patricia's feedback and favourites mentioned in Justin's email, Figma comments on the concepts. Sasha decided not to chase them for this round.

## 10. Do not

- No fragments, placeholders in square brackets, or lorem ipsum.
- No rounded corners, gradients, shadows, glass, dots, brackets, decorative lines, arrows on photos, plates under titles.
- No colours outside the palette.
- No sector list in the main menu.
- No em dashes in copy. Short, plain English. No periods at the end of titles.
- Do not invent facts about Mammoet.

Check before handing over: every block edge on a column line at 1440, 1200 and 390. No horizontal scroll. Titles two lines at most on desktop. Keyboard works, focus visible. Contrast AA. Respect reduced motion.

## 11. What is in this package

- `01_client_inputs`: Justin's email and images, 3 Nov call, kickoff, Working Session 2, Used Equipment, Academy, Patricia's deck, marketing feedback, competitors PDF, mock-ups.
- `02_brand`: key brand book pages, text extract, logo SVGs, photos from the book.
- `03_concepts_photos`: photos from our client-facing concepts.
- `04_reference`: latest HTML, wireframe with annotations, the concepts speech, render of concept V1.
- `05_project_knowledge`: full project log, hypotheses H1 to H7, block structure, profiles, journeys, current site issues.

Sent separately because of size: `MMT Brand Guidelines 2026.pdf` (52 MB) and `Concepts.pdf` (40 MB).

Recordings, not transcribed here: Working Session 2 https://app.bluedothq.com/preview/6ae36046b1289b33c9c4348e, Session 1 https://app.bluedothq.com/preview/6adf6bcf0c1a92d3007e19f3, Used Equipment https://app.bluedothq.com/preview/6ae1f2a08b651a75fb0c2470, Academy https://app.bluedothq.com/preview/6ae3439867813c0943b63f42.

Figma: wireframes and final frames https://www.figma.com/design/pLoAnTJWimV5vfY6CoaDbS, page Final home and nav (4 Nov). Concepts https://www.figma.com/design/26AJ196Wzyd2Jz6TfMMjBA/Concepts

Patricia asked that Bram does not receive the Used Equipment notes. Do not quote them in anything Bram might see.

## 12. Interactions, polish and audit

Work in three passes, in this order. Do not start a pass until the one before it works.

### Pass 1: interactions

Client limits: Patricia asks for more video, more motion, a bit more movement. Justin wants it clean and no circus. Principle chosen on 29 Oct: motion only where it draws attention. Yellow hover is approved. The mouse-following dot pattern was rejected.

Build these:
- Hero: moving footage feel, slow and calm. Pause control that really pauses. Title appears once on load, no looping text.
- Hero C strip: yellow hover and visible keyboard focus.
- Header: smooth change from transparent to red on scroll, no jump in height.
- Dropdown: opens on click, quick and short, content arrives without shifting the header. Switching items does not close and reopen with a flash. Chevron turns.
- Phone menu: full screen, items expand in place, page behind does not scroll.
- Tiles and cards: yellow hover on the frame. Photo may scale very slightly inside its frame, never outside it.
- Sections: at most a simple reveal on first scroll, once. No parallax, no scroll hijacking.
- Project and social rows on the phone: swipe with snap.
- Quick quote: focus, error, sending, sent.
- Location prompt: Yes closes it, Change opens a simple country and language choice.

Durations about 150 to 300 ms, one easing throughout. With reduced motion, all of it becomes instant and the hero stays still.

### Pass 2: polish

- Same spacing steps everywhere, all taken from margin and gutter.
- Baselines line up across cards in a row. Text blocks do not jump when a title takes one or two lines.
- Optical alignment of titles on the left column edge.
- Crops: keep negative space and big versus small. No faces or loads cut off. Same photo never twice on one screen.
- No orphans in titles, no broken words, no periods at the end of titles.
- Every state designed: hover, focus, active, open, disabled, error, loading, empty.
- Tablet is designed, not leftover: check 768, 1024, 1199 and 1200.
- Check 390, 1200, 1440 and 1920.

### Pass 3: audit

Audit your own result and report it as a table: item, result, measured value, what you fixed, what is still open. Measure, do not eyeball.

- Grid: left and right edge of every block against column lines at 390, 1200, 1440 and 1920. Margin and gutter values against the formula.
- Brand: colours only from the palette, type sizes, tracking and leading against p. 14, logo version per background, photography rules, no banned elements from section 10.
- Client input: go through sections 7 and 8 line by line, say done or not done, with the source.
- Content: titles at most 2 lines, descriptions at most 4, every block ends in a next step, sample content not presented as verified.
- Accessibility: AA contrast measured, including white on red and text on photos. Keyboard order, focus visible, Esc closes, aria-expanded on menu items, alt text, target size at least 44 px, reduced motion, zoom to 200%.
- Stability: script every open, close and switch action and confirm the header row keeps its position and size. No horizontal scroll at any width.
- Performance: image weight, video does not block first paint.
- Clicks: every link and button does something. List any stub.

White on #FF0000 is about 4:1, which fails AA for small text. The brand book allows the pair. Keep it for large titles, and flag every small-text use instead of changing the brand colour.
