# Mammoet web ecosystem: verified inventory

Checked: 9 October 2026, between 10:00 and 11:00 CEST. Method: curl with a desktop Chrome user agent (redirects followed), DNS lookups, certificate transparency, and a separate tab in the built-in browser for pages behind Cloudflare (tab closed afterwards).

Status key: **CONFIRMED** = seen today with the evidence given. **CORRECTED** = the earlier claim was wrong or incomplete; the right fact is given. **UNVERIFIED** = could not check; reason given.

## 1. Sources used to find candidates

| Source | Result |
|---|---|
| certspotter API (`api.certspotter.com/v1/issuances?domain=mammoet.com&include_subdomains=true&expand=dns_names`), 2 pages, 178 certificates | 68 hostnames. New compared with the earlier list: `toys`, `workwear`, `used`, `usa`, `*.store`, `craneconfigurator` (via `*.app`), `motbot.ai`, `staffbase`, `redbox`, plus `int-*` / `prep-*` staging copies of academy, benelux, nordics, usedequipment, world |
| crt.sh | 502 Bad Gateway on two attempts. Not used |
| hackertarget hostsearch | 50 hosts (free-tier cap). Adds `gulfcoastrental`, `solliciteren`, `motbot.genai`, `hfm`, `bounces` |
| Web search `site:mammoet.com -www` | Search engine ignored the operator; returned only third-party pages. No new hosts |
| Header, footer and sitemap links of every live Mammoet site | Adds `craneconfigurator.app.mammoet.com`, `store.mammoet.de`, `www.mammoetstore.com` |
| Other domains (34 TLDs and names tried) | See section 4 |

Internal infrastructure was identified and left out of the inventory: vpn hosts, autodiscover, intune*, servicedesk, cloudportal, webmail, sap*, app/appdev/appqas, daisy, mbg1/2, micollab, ssp, global-protect, redbox (redirects to Microsoft sign-in for heavylifting.sharepoint.com), staffbase (Staffbase Studio employee-comms login), `int-*` and `prep-*` staging hosts.

## 2. Public web properties (live)

### 2.1 www.mammoet.com (corporate site): CONFIRMED
- URL: https://www.mammoet.com/ (`mammoet.com` redirects here). 200.
- Title: "Mammoet provides solutions to any heavy lifting or transport challenge".
- Languages: `lang="en"`; German at https://www.mammoet.com/de/ (`lang="de"`, 200). hreflang lists only `en` and `de`. XML sitemap: 1,098 URLs, 340 of them under `/de/`. No other language.
- Platform: Optimizely/Episerver (`/*episerver*` in robots.txt, `epi-` assets). HTML comment: "Version 5.0.3042.0, development by 4net" (same build string as Benelux and Nordics).
- Newest dated content: sitemap lastmod 2026-09-28 for https://www.mammoet.com/news/first-kozvagohid-railway-bridge-installed-over-one-weekend/ (news articles themselves show no visible date). Also lastmod 2026-09-24 (electric monopile transport) and 2026-09-22 (COO Jan Kleijn to leave).
- Outbound links to other Mammoet properties: header block "More from Mammoet" and footer "More from Mammoet" both list Mammoet Academy, Mammoet Store, Used Equipment. Main nav "Careers" goes to jobs.mammoet.com. On `/de/` the Store link points to `store.mammoet.de` in one place and `store.mammoet.com` in another.

### 2.2 academy.mammoet.com: CONFIRMED
- 200, title "Mammoet Academy – Prepare for a professional future!". `lang="nl"`, visible text Dutch (course names TCVT, SSVV, IPAF, "Welkom bij Mammoet Academy"); a "Worldwide" menu with English pages About us, Locations, Americas, Middle East & Africa, United Kingdom.
- Serves: companies and individuals booking certified crane/lifting training, mainly in the Netherlands.
- Platform: Episerver.
- Linked from mammoet.com: header "More from Mammoet" and footer.
- Newest dated content: sitemap lastmod 2026-07-10 (home), 2026-03-10 (Hoogwerker 3A en 3B IPAF page). The `/nieuws/` page shows "Geen resultaten gevonden" (no news items) in its server HTML.
- Also reached from `mammoetacademy.com` → `www.mammoettrainingcenter.com` → academy.mammoet.com (CONFIRMED chain).

### 2.3 usedequipment.mammoet.com: CONFIRMED
- 200, title "Mammoet Used Equipment", `lang="en"`, English.
- Purpose: sale of used fleet (counts on home page today: mobile cranes 17, trucks 10, trailers 10, other 10, crawlers 9, SPMTs 2), prices in EUR and USD.
- Platform: Episerver. Linked from mammoet.com header and footer.
- Newest dated content: sitemap lastmod 2026-10-08; a listing shows "Last maintenance 16 September 2026" (Grove GMK 4080-1).
- Footer links to `https://www.mammoetstore.com/` (which redirects to store.mammoet.com) and YouTube `@MammoetHeavyLifting`.

### 2.4 jobs.mammoet.com: CONFIRMED
- Redirects to https://jobs.mammoet.com/careers-home (200). Title "Careers Home", `lang="en-US"`; German view via `?lang=de-DE` (linked from mammoet.com/de/).
- Platform: iCIMS Jibe (hundreds of "jibe"/"iCIMS" references in source).
- Linked from mammoet.com main nav "Careers" and footer.
- Newest dated content: jobs API sorted by posted date shows 169 open roles; newest posted 2026-10-07 (Compliance Coordinator, Rosharon, US; SHEQ Advisor, Velsen, NL).

### 2.5 store.mammoet.com (Mammoet Store): CONFIRMED (via browser)
- curl gets 403 "Just a moment..." (Cloudflare bot check). In the browser: title "Mammoet Store", `lang="nl"` by default, with Nederlands / English (`/en/`) / Deutsch (`/de/`).
- Purpose: licensed merchandise e-commerce: scale models (1:18 to 1:87), clothing, workwear, safety shoes, toys, "Mammoet club", 5% member discount, a physical shop in Schiedam.
- Platform: not identifiable (not Shopify; no generator tag). Uses OneTrust, Hotjar, GTM, TikTok/LinkedIn/Meta pixels.
- Own socials: facebook.com/mammoetmerchandise, instagram.com/mammoetmerchandise, a separate YouTube channel.
- Linked from mammoet.com header and footer.
- Aliases that land on the same store home page (browser, today): `toys.mammoet.com`, `workwear.mammoet.com`, `mammoetstore.com` (all Cloudflare-challenged for curl, then land on https://store.mammoet.com/).

### 2.6 store.mammoet.de: UNVERIFIED
- Linked as "Mammoet Store" from the https://www.mammoet.com/de/ header. DNS resolves (89.41.171.180). curl 403; in the browser the Cloudflare "Just a moment..." page did not clear after waiting, and bot checks were not bypassed. Content unknown.

### 2.7 benelux.mammoet.com: CONFIRMED, one CORRECTION
- 200, title "Mammoet Benelux | Vind direct de juiste kraan voor jouw project!", `lang="nl"`, Dutch.
- Serves: customers in the Netherlands and Belgium (phone +31 88 650 2010, +32 9 342 3540, sales.nederland@ / sales.belgium@mammoet.com) and Dutch job seekers ("Werken bij Mammoet" block links to werkenbij.mammoet.com).
- Nav: Hoe wij helpen, Over ons, Crane Configurator, Contact. Footer "Andere Mammoet websites": Mammoet Global, Used Equipment, Academy, Mammoet World, Store.
- Platform: Episerver (EPiServerForms, `dl.episerver.net/13.6.1`), hosted on Azure App Service behind Cloudflare (ARRAffinity cookies), build "5.0.3042.0, development by 4net".
- Newest dated content: sitemap lastmod 2026-07-10 (home), 2024-07-08 (contact), 2024-01-31 (crane configurator), 2022-04-07 (Hoe wij helpen, Over ons).
- **"Benelux [NEW]": CORRECTED.** The string is literally in the HTML, as the text of the logo link: `<a class="logo-link" href="/">Benelux [NEW]</a>`. It is **not visible on screen**: CSS sets `text-indent: -15984px` and shows the MAMMOET logo image instead (checked by computed style and screenshot). It does show up in text extraction, screen readers and any copy-paste of page text. Fair to call it a leftover label, not a visible badge.

### 2.8 Crane Configurator (benelux.mammoet.com/crane-configurator/): CONFIRMED that it loads; inputs/output UNVERIFIED
- https://benelux.mammoet.com/crane-configurator/ (200, title "Mammoet - Crane configurator") is an Episerver shell that injects an iframe: `https://craneconfigurator.app.mammoet.com/p/BNL` (desktop) or `/p/BNL_mobile` (mobile user agents).
- The app is a Mendix application (`mxclientsystem/mxui/mxui.js`) hosted on SAP BTP Cloud Foundry, eu10 (`craneconfigurator.app.mammoet.com` → `api.cf.eu10.hana.ondemand.com`). Cache-bust value converts to 22 August 2025 (last app build).
- Start screen (English, even on the Dutch site; toggles "Dutch" and "Mobile"): "Crane Configurator. Easy 2 step tool to find the right crane", a START button, a required checkbox "By using this application, the user confirms its understanding and acceptance of the following terms and conditions", and Google Play / App Store badges.
- START does nothing until the terms checkbox is ticked. I did not accept the terms (that needs the user's own go-ahead), so **the two steps, their inputs and the result screen are not verified**. A web search found no Mammoet configurator listing on Google Play or the App Store. To finish: tick the box by hand and record steps 1 and 2.
- Linked only from benelux.mammoet.com (nav and a home-page block). Not linked from mammoet.com or nordics.

### 2.9 nordics.mammoet.com: CONFIRMED
- 200, title "Mammoet Nordics", `lang="da"`, Danish.
- Serves: customers and job seekers in Scandinavia (Mammoet Denmark A/S, Brande; Swedish branch in Kungälv; +45 9718 1346).
- Nav: Om os, Hvordan vi hjælper, Arbejde hos Mammoet, Kontakt. Same "Andere Mammoet websteder" footer as Benelux. Logo link text is "Nordics" (hidden the same way).
- Platform: Episerver, same 4net build as Benelux.
- **Newest dated item:** the home-page block "Seneste Nyheder" (Hywind Tampen, "Se videoen her") links to LinkedIn post `urn:li:ugcPost:6952277840276942851`, whose ID decodes to **11 July 2022**. No other dated content found on the home page or on /om-os/, /hvordan-vi-hjaelper/, /arbejde-hos-mammoet/, /kontakt/. No XML sitemap (`/sitemap.xml` returns the site's 404 page).
- A link to `/en/corporate-home/` leads to the 404 page ("Denne side findes ikke længere").

### 2.10 werkenbij.mammoet.com: CONFIRMED
- 302 to https://werkenbij.mammoet.com/solliciteer-monteur-benelux/ (200), title "Werken bij Mammoet | Monteur", Dutch (no `lang` attribute).
- Purpose: recruitment landing page for mechanics (Monteur) in the Benelux; WhatsApp apply link, web form, sibling page `/solliciteer-rigger-benelux/`, `/groeipad/`.
- Platform: Unbounce (CNAME `…unbouncepages.com`).
- Linked from benelux.mammoet.com home ("Werken bij Mammoet"). Not linked from mammoet.com.

### 2.11 motbot.ai.mammoet.com: CONFIRMED (public login-type app)
- 200, title "Mammoet AI Tender Management", empty React/Vite shell. Internal business tool, not marketing. Not linked anywhere public.

## 3. Hosts that exist but serve nothing public

| Host | Today | Status |
|---|---|---|
| world.mammoet.com | 403, body "You do not have permission to view this directory or page." (browser and curl). `mammoetworld.com` 302s to it | CONFIRMED (403) |
| Mammoet World link `/link/8c824e7133814e4cb5cc917c77280698.aspx` on benelux and nordics | Both return the site's own 404 page ("Deze pagina bestaat niet meer" / "Denne side findes ikke længere") **with HTTP status 200** (soft 404) | CONFIRMED, with that nuance |
| canada, europe, apac, latam, mea, discover, usa, used .mammoet.com | 404 "The requested URL was not found on this server." (Cloudflare) | CONFIRMED |
| onoffhire.mammoet.com | 404 "Error: Page not found" (Azure Front Door) | CONFIRMED |
| gulfcoastrental.mammoet.com | HTTP: 301 (DNS Made Easy redirect) to https://www.mammoet.com/. HTTPS: no response | CORRECTED: it is a redirect to mammoet.com, not a separate site |
| solliciteren.mammoet.com | No response on HTTP or HTTPS (DNS resolves to 176.62.171.70) | UNVERIFIED (dead) |
| cranefinder-backend.mammoet.com | No response on HTTP or HTTPS | UNVERIFIED (dead/backend) |

**Does Mammoet World resolve anywhere?** No. The only known homes (world.mammoet.com, mammoetworld.com, the /link/ alias on Benelux/Nordics) are 403 or soft-404 today. A Middle East Construction News article (meconstructionnews.com/44463) says the magazine, printed since 2001, went digital at world.mammoet.com; no launch date given. Benelux and Nordics still promote it in a home-page block and in the footer.

## 4. Other domains and TLDs

| Domain | Today | Mammoet-owned? |
|---|---|---|
| mammoet.de | 302 → https://www.mammoet.com/de/ | Yes (redirect) |
| mammoet.com.au | → https://www.mammoet.com/about-us/australia/ | Yes (redirect) |
| mammoet.se | → mammoet.com/se/ → https://www.mammoet.com/ | Yes (redirect) |
| mammoetworld.com | → world.mammoet.com (403) | Yes (redirect) |
| mammoetacademy.com | → mammoettrainingcenter.com → academy.mammoet.com | Yes (redirect) |
| mammoetstore.com | → store.mammoet.com | Yes (redirect) |
| mammoet.nl | 301 → https://www.cavallino-toys.com/en (a scale-model maker whose site carries Mammoet models) | Owner not established (registered 1998, reseller JRNY BV, Cloudflare DNS). Do not present as a Mammoet property |
| mammoet.co | Redirects to agile.mammoet.co "Sign In, Mammoet Admin Dashboard" | Not established; looks unrelated. Exclude |
| mammoet.us, mammoet.in | Parking "/lander" redirect | No (parked) |
| mammoet.fr, mammoet.net, mammoet.cn | "Domain for sale" pages | No |
| mammoet.be, mammoet.es, mammoet.pl, mammoet.ru | Registrar/parking pages | No |
| mammoet.eu | Cloudflare error 1001 | No |
| mammoet.ca, mammoet.co.uk, .dk, .it, .com.br, .sg, .org, .world, .jobs, .no, .ae, .sa, .com.my, mammoet-sk6000.com, werkenbijmammoet.nl, mammoetstore.nl | No response | No live site |
| sk6000.com | Unrelated Chinese entertainment link page | No |

## 5. Answers to the specific questions

1. **Is "Benelux [NEW]" literally on benelux.mammoet.com?** In the HTML, yes; on screen, no. It is the hidden text of the logo link (text-indent -15984px). Visible to screen readers and text scrapers.
2. **Does the crane configurator work?** It loads (Mendix app on SAP BTP, iframe `craneconfigurator.app.mammoet.com/p/BNL`) and shows a 2-step start screen. It is gated by a terms checkbox that I did not accept, so inputs and output are unverified.
3. **Newest dated item on nordics.mammoet.com:** a LinkedIn post (Hywind Tampen video) dated 11 July 2022, decoded from the post ID.
4. **Does Mammoet World resolve?** No. 403 at world.mammoet.com; soft-404 (HTTP 200, 404 page) at the /link/ alias.
5. **Are Benelux/Nordics linked from mammoet.com?** No. Zero mentions of "benelux", "nordics.mammoet", "werkenbij" or "Mammoet World" on https://www.mammoet.com/, /contact/, /sitemap/ (772 entries), /de/ or /de/sitemap/, and none in the 1,098-URL sitemap.xml. The only "Nordics" hit is a 2018 news headline ("Mammoet erects biggest Goliath crane in the Nordics"). The link goes one way: Benelux and Nordics link back to mammoet.com.

## 6. Social accounts seen in site footers (not opened)
- Corporate: linkedin.com/company/mammoet, x/twitter @mammoetglobal, facebook.com/mammoetglobal, instagram @mammoetglobal, tiktok @mammoetglobal, YouTube channel UCM1_DM3t-WjlpvNhG58nrWQ.
- Academy: facebook.com/academy.mammoet, instagram @mammoet.academy, linkedin.com/company/mammoet-academy.
- Store: facebook.com/mammoetmerchandise, instagram @mammoetmerchandise, YouTube UCK7cMYay70CFWZw7jFTAdbA.
- Used Equipment links YouTube @MammoetHeavyLifting.
- Social bios were not checked for further links (LinkedIn/Instagram need sign-in). UNVERIFIED.
