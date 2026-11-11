# ABB office locations: reference card

- URL: https://www.abb.com/global/en/company/locations
- Type: inspiration (not a competitor, not scored)
- Checked on: 2026-10-20, logged out, desktop browser at 1024 px, all non-essential cookies refused.

## Client's words

- "Map with office locations"

## What the pattern is and how it works

1. Page title "ABB OFFICE LOCATIONS" under the breadcrumb "Locations" ([abb.com locations](https://www.abb.com/global/en/company/locations)).
2. Filter row: "Select a country or territory" dropdown, "Select a city" dropdown (enabled after a country is chosen), "Use my location" button, "Find ABB Location" button.
3. The country list has about 104 countries and territories, alphabetical (Algeria, Angola, Argentina, Australia...).
4. Below the filters, a Google Map (Maps JavaScript API) with Map / Satellite toggle, fullscreen, zoom and Street View controls. Before a search it shows the whole world with no pins.
5. Choosing Netherlands and pressing "Find ABB Location" sets the URL to `#location=NL` (so a country view can be linked), shows "Search Result: 9", zooms the map to the country and shows clustered pins with counts.
6. Under the map, a list of result cards. Each card: office or entity name (for example "REGIONAL HEAD OFFICE", "ABB B.V.", "EV Charging Infrastructure", "ABB Robotics Netherlands B.V.", "ABB-Service"), street address, phone, fax. Several cards have empty Phone and Fax fields.
7. Phone numbers are plain text, not `tel:` links. No email, no named person, no opening hours, no "get directions" link per card, and no filter by business or service was seen.
8. The map still loaded with all non-essential cookies refused.

## Section types it implies

1. Location finder filter bar (country, city, use my location, search)
2. Interactive map with clustered pins
3. Location result list (cards with name, address, phone)
4. Result count and deep-linkable country state

## Fit for Mammoet

**Adapt.** The map plus list is the right idea, and Mammoet already holds office data centrally (`/api/offices/locations`, 46 countries, see `research_notes/Mammoet discovery research/current_ia_audit.md`). Improve on ABB: clickable phone and email, a service filter (crane rental, project services, academy), named regional contacts, and a real URL per country (not a hash) so it can link to future country pages.

## Scope flags

- Map provider (Google Maps, Mapbox or similar): API key, usage cost, cookie consent review.
- "Use my location": browser geolocation, needs a permission prompt and a fallback.
- Clustering and sync between map and list: custom component.
- Office data must come from one source (existing API or CMS collection); decide who maintains it.

## Not verified

- "Use my location" behaviour: not checked (it triggers a browser permission prompt).
- City dropdown contents and city-level results: not checked.
- What happens when a pin is clicked (info window or list scroll): not checked.
- Whether the result list syncs with map pan and zoom: not checked.
- Mobile layout: not checked.
