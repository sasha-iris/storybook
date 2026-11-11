# Stripe: reference card

- URL: https://stripe.com/en-nl
- Type: inspiration (not a competitor, not scored)
- Checked on: 2026-10-20, logged out, desktop browser at 1024 px.

## Client's words

- "visual and modular design. Hierarchy, modular components, clarity"

## What the pattern is and how it works

### Homepage, top to bottom ([stripe.com/en-nl](https://stripe.com/en-nl))

1. **Header**: Products, Solutions, Developers, Resources, Pricing (dropdowns), plus "Sign in" and "Contact sales".
2. **Hero**: a small live counter "Global GDP running on Stripe: 1.73543184%". Headline in two tones: the first clause dark ("Financial infrastructure to grow your revenue."), the rest lighter grey. Two buttons: "Get started" and "Sign up with Google". An animated colour wave on the right (the page has 5 `<canvas>` elements).
3. **Logo strip**: OpenAI, amazon, Booking.com, Google, felyx and more.
4. **"Flexible solutions for every business model."** A bento grid of product cards in two sizes: one wide card ("Accept and optimise payments globally"), one tall card ("Enable any billing model"), then a row of smaller cards (agentic commerce, card issuing, stablecoins and crypto, embed payments). Each card has a title, a product UI illustration (invoice, usage meter, chart, phone terminal) and an expand icon in the corner.
5. **Card expand**: clicking the icon opens a large overlay for that product: heading, a short paragraph, four check-mark benefits, two buttons ("Explore Billing", "See pricing details") and bigger UI illustrations. Escape closes it.
6. **"The backbone of global commerce"**: four big numbers with one-line labels: 135+ currencies and payment methods, US$1.9tn payments volume in 2025, 99.999% historical uptime, 200m+ active subscriptions.
7. **"Powering businesses of all sizes."**: segment blocks (enterprises, startups, SaaS platforms). The enterprise block has a claim ("50% of Fortune 100 companies have used Stripe"), customer stories (Hertz, URBN, Instacart, Le Monde) with "Read the story", and story stats (Hertz: 160 countries, 11k+ locations, products used). Photography shows real places where a shape forms the Stripe logo (image alt text, for example a Paris newspaper kiosk).
8. **"Reliable, extensible infrastructure for every stack."**: three sub-blocks (Connect to existing systems; Scale with confidence with 500m+ API requests per day, 10k+ per second, 150k+ transactions per minute; Choose an integration path, including a "Don't code?" option).
9. **"What's happening"**: a rail of news and content cards (annual letter, Black Friday numbers, a benchmark report, an interview, product news) ending with "Book of the week".

### Why it reads clearly

- One message per section. Every section opens with a bold heading sentence and a lighter grey continuation in the same line.
- The same few building blocks repeat: heading pair, card grid, number row, story card, rail.
- Numbers are used as visual anchors, not buried in text.
- Product UI is drawn as illustration inside cards, so cards look different while the frame stays the same.
- Expand-in-place means the homepage stays short, while depth is one click away.

## Section types it implies

1. Hero with live counter, two-tone headline, two actions, animated background
2. Logo strip
3. Bento product grid with mixed card sizes
4. Card that expands into a detail overlay (benefits list, two actions)
5. Big-number stats row (4 figures)
6. Segment block with claim and customer stories
7. Customer story card with stats
8. Three-column capability block with inline stats
9. "No-code / other path" alternative block
10. Content rail (news, reports, interviews)

## Fit for Mammoet

**Adopt the system, adapt the look.** Mammoet's own numbers (tonnes, countries, cranes, years) suit the stats row. The bento grid with expand-in-place fits the service list (crane rental, project services, engineering, transport). Replace product UI illustrations with real crane and project photography, which Mammoet has in quantity.

## Scope flags

- Animated canvas background and live counter: custom animation, performance cost. Optional.
- Expand-to-overlay cards: custom interaction, but one reusable component.
- All other sections are standard CMS sections.

## Not verified

- Mega menu contents (Products, Solutions, Resources): not checked.
- How the "Powering businesses" block switches between segments (tabs or scroll): not checked.
- Mobile layout: not checked.
- What the live GDP counter is computed from: not checked.
