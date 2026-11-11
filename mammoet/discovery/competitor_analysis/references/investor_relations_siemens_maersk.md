# Investor pages: Siemens and Maersk, reference card

- URLs: https://www.siemens.com/en-us/company/investor-relations/ and https://investor.maersk.com/
- Type: inspiration (not competitors, not scored)
- Checked on: 2026-10-20, logged out, desktop browser at 1024 px. Maersk IR returned HTTP 403 to WebFetch, so it was read in a browser.

## Client's words

- "for the investors page". Note sections and structure.

## What the pattern is and how it works

### Siemens: a hub page that routes ([siemens.com IR](https://www.siemens.com/en-us/company/investor-relations/))

1. Breadcrumb: Home > Company > Investor Relations. It lives inside the main site.
2. Hero: "Investor Relations" and one sentence ("Explore the latest information on Siemens AG, including financial data, company news and corporate governance details."). A "Q3 FY26" link to the latest results.
3. "Explore Investor Relations resources": seven links, also as a "Select..." dropdown: Why invest in Siemens?, Financial Results and Publications, Siemens Shares, Bonds and Rating, Corporate Governance, Sustainability, Annual Shareholders' Meeting, Investor Services.
4. Four resource tiles: Siemens Equity Story (PDF), Share Price Center (link), Business Fact Sheets (PDF), Sustainability at Siemens (link).
5. "Frequently asked questions" teaser with "Learn more".
6. "Upcoming and recent events": one event card, "Siemens in the third quarter 2026, Munich, August 6, 2026", with a document pack: Webcast (recording), Earnings Release and Financial Results (PDF), Financial Results in Excel, Press Release (PDF), Presentation (PDF).
- No live share price, no key figures and no IR contact on the hub page itself. It is short and points elsewhere.

### Maersk: a standalone IR site with data on the page ([investor.maersk.com](https://investor.maersk.com/))

1. Separate subdomain with its own nav: IR Home; News & Events (Announcements, Events); Stock (Analyst Coverage, Consensus Estimates, Stock Quote & Chart, Historic Price Lookup, Major Shareholders, Capital Allocation & Dividend Policy); Financials (Financial Reports, Presentations); Governance (Corporate Governance, Board Committees, Policies & Charters, Captive, Annual General Meeting); Sustainability; Debt (Bond Information, EMTN Programme, Green Finance, Credit Ratings); IR Resources (Contact Us, FAQs, Email Alerts, Shareholder Portal); EN.
2. Next event: "5 November 2026, Interim Report for the 3rd Quarter 2026", "View event", "View all events".
3. Lead news: "Strong demand in container market, and volume growth in all segments" (Sep 22, 2026), a short summary and "View details". "Investor News" with "See all news".
4. "Financial highlights of Q2 2026": six key figures in tiles: Revenue 15.8bn, EBIT 1.6bn, ROIC LTM 5.0%, EBITDA 3.0bn, Free cash flow 0.5bn, NIBD -1.5bn (USD). Then a document row: Download Presentation, Interim report, Webcast, Earnings release.
5. An embedded PDF viewer showing the Q2 2026 financial presentation, and an embedded YouTube video (iframes in the DOM).
6. "Stock Exchange Announcements": a carousel of dated cards (mostly "Trading in own shares", 13 Aug to 19 Oct 2026).
7. "Environmental, Social, Governance": one paragraph and "Our ESG approach".
8. "Investor Resources": three cards: IR Contacts ("Contact us"), Shareholder Portal ("Access portal"), Subscribe to Press Releases ("Sign up").
- Platform hint: asset paths contain `nasdaq_kms` and `nir_pid2142`, which points to the Nasdaq IR website platform. Charts use Chart.js.

## Section types it implies

1. IR hero with latest-results link
2. IR sub-navigation (link list plus dropdown)
3. Resource tiles (PDF or link)
4. Next event card (date, title, link)
5. Results event card with document pack (webcast, PDF, Excel, press release, presentation)
6. Key figures grid (6 tiles, period label, currency note)
7. Embedded document viewer (PDF)
8. Dated announcement carousel or list
9. ESG summary teaser
10. Investor contact and subscribe cards
11. FAQ teaser

## Fit for Mammoet

**Adapt, Siemens-style.** Mammoet is owned by SHV and is not listed (per `HANDOFF.md`), so share price, analyst coverage, buy-back announcements and a shareholder portal do not apply. A short hub inside the main site fits: annual or financial highlights (key figures grid), report downloads, ESG and governance links, any debt or rating information if it exists, and one contact card. Maersk's key figures grid and document pack are the parts worth copying.

## Scope flags

- Live share price, stock charts, consensus data, regulatory announcement feed: third-party IR data feeds. Not needed if Mammoet is unlisted.
- Embedded PDF viewer: optional; a download link is standard.
- Email alert subscription: needs a mailing tool integration.
- Investors page is in Notion Scope Stage 2 but missing from the SOW (`HANDOFF.md`). Confirm before designing.

## Not verified

- Siemens sub-pages (Share Price Center, Financial Results, Investor Services): not checked.
- Maersk event and announcement detail pages: not checked.
- What financial information Mammoet or SHV publishes today: `https://www.mammoet.com/financial-information/` returned 404 to WebFetch on 2026-10-20; the correct current URL was not checked.
- Whether Mammoet has public bonds or a credit rating: not checked.
- Mobile layouts: not checked.
