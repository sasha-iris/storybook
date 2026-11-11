# Kiwa: reference card

- URL: https://www.kiwa.com/
- Type: inspiration, sister company of Mammoet (not a competitor, not scored)
- Checked on: 2026-10-20, logged out, desktop browser at 1024 px, non-essential cookies denied. Browser time zone Europe/Kiev; the request did not come from the Netherlands. A separate curl request was served by a Cloudflare edge in Vienna (`cf-ray ...-VIE`).

## Client's words

- "localization efforts"
- Screenshot: banner "Hey! It looks like you are visiting us from Netherlands. We recommend the local Kiwa website(s)" with buttons Go to Netherlands (Nederlands), Go to Netherlands (English), Stay on Kiwa Global website, Choose a different website.

## What the pattern is and how it works

### 1. The geo suggestion prompt (did not appear for us)

- The banner did **not** appear on our visit. Our request was not from a country Kiwa serves with a local site, so this is expected.
- The page's server-rendered data contains `"countrySiteSuggestionComponent":null` for our request ([kiwa.com](https://www.kiwa.com/), page source 2026-10-20). So the server decides, per request, whether to send a suggestion. The country is worked out on the server (geo-IP), not in the browser.
- The front-end code that draws the prompt is in `HeaderTools.component-*.js` ([kiwa.com bundle](https://www.kiwa.com/)). What it shows us:
  1. If the server sends suggestion data, a modal opens on page load (`useState(!!suggestion)`).
  2. The modal is not dismissable by clicking outside (`isDismissable:!1`). The visitor must choose.
  3. Body: one primary button per suggested local site (for the Netherlands, two: Nederlands and English), then an outline button "Stay on current site".
  4. Footer: a button "Go to country site selector", which opens the full list.
  5. "Stay" closes the modal. Whether the choice is remembered (cookie) is not visible in the code we read.
- This matches the client's screenshot: four buttons, two local language versions, stay, choose another.

### 2. Country site selector (what we could see)

1. Header: Solutions, Insights, About Kiwa, Social Responsibility, Contact, a globe icon, search ([kiwa.com](https://www.kiwa.com/)).
2. The hero also has a "Find your location" button next to "Kiwa is represented in over 35 countries".
3. The globe opens a side panel: current site "Kiwa Global (English)", a search box "Choose location", a list "Suggested locations" (for us only "Kiwa Global (English)"), and "All locations".
4. "All locations" opens a full-screen overlay "Choose location", grouped by region: Global, Europe, North America, South America, Asia, Oceania.
5. 42 entries. Each entry is "Country (Language)", so a country with two languages has two lines: Netherlands (Nederlands) `/nl/nl/`, Netherlands (English) `/nl/en-nl/`; Belgium Nederlands and Français; Canada English and Français; Korea 한국어 and English; Latvia has a Russian version `/ru/lv/` ([kiwa.com](https://www.kiwa.com/), DOM 2026-10-20).
6. URL pattern: `/<country>/<language>/`, for example `/de/de/`, `/de/en-de/`, `/us/en-us/`. Global is `/en/`.
7. The front end also calls `/api/countrySiteSelector/...` and `/api/languageSiteSelector/...`, so the list comes from the CMS.
8. Platform hints: cookies `EPiStateMarker` and `EPiServer_Commerce_AnonymousId` mean Optimizely (Episerver) CMS, the same family as mammoet.com today.

## Section types it implies

1. Location suggestion modal (server decided, 2 to 4 buttons)
2. Header location panel (current site, search, suggested, all)
3. Full-screen location directory grouped by region, with country and language pairs
4. Hero with a "Find your location" action
5. Language switch inside a country (when the country has two languages)

## Fit for Mammoet

**Adapt.** Mammoet has offices in 46 countries but only EN and DE today, and no country pages that a selector could point to (see `research_notes/Mammoet discovery research/current_ia_audit.md`, section 3). Copy the suggestion pattern only once local pages exist. A softer version (a dismissable bar, "Mammoet in Canada: local contacts and projects") fits better than a blocking modal for a B2B audience.

## Scope flags

- Geo-IP detection on the server or CDN (for example a Cloudflare or Vercel country header). Not a standard CMS feature. Must not auto-redirect (SEO and crawler risk).
- Remembering "Stay on global" needs a cookie and consent check.
- Country and language matrix: each pair is a separate locale in the CMS. Content and translation cost, not just design.
- Blocking modal on first visit: accessibility and bounce risk; flag to client.

## Not verified

- The banner itself: not seen, because our request was not from a Kiwa country. Screenshot evidence is the client's own.
- Which countries trigger a suggestion, and whether it is IP or browser language based: the code shows server data only; not checked.
- Whether "Stay on Kiwa Global" is remembered on the next visit: not checked.
- Country site content depth (local projects, people): not checked.
- Mobile behaviour: not checked.
