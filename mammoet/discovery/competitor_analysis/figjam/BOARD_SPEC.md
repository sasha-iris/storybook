# Competitor board spec (for FigJam), v2, 20 Oct 2026

Context: Habitat (design agency) redesigns mammoet.com. Mammoet = world's largest heavy lifting and heavy transport company (HQ Schiedam NL). The board compares ONE competitor's website with what Mammoet's visitors need. Audience: the client's marketing team. Language: English. Structure adapted from Habitat's TP Hotels Discovery Jam board.

Mammoet's personas (use these names in block 2):
- Pieter: project engineer at an EPC or asset owner, long path (months to a year), wants proof of similar projects near him and a named local expert. Variant 1b: power or data centre developer moving a 50 to 200+ t transformer.
- Dana: site manager who needs a crane fast from the nearest branch, mobile, prefers phone. Crane rental.
- Omar: buyer of used cranes, wants units near him, specs, quick price.
- Claire: investor or analyst, wants financials, ESG, governance.

Mammoet today (baseline, checked 20 Oct, for contrast in "So what" stickies): sector-first menu, core services under About us; contact flow reaches named local people only after 5 to 6 steps and has no crane rental option; case filter lists every country in the world; no office map (country dropdown inside Contact); video on YouTube/Vimeo pop-up; social = footer icons; no investor page.

## Output: one JSON file

```json
{
  "company": "Sarens",
  "url": "https://www.sarens.com/",
  "type": "Direct, global",
  "why_chosen": "1 to 2 sentences",
  "scores": {"D1 IA": 2, "D3 Locale": 1, "D4 Geo content": 2, "D5 Local routing": 2, "D6 Content": 1, "D7 Fresh": 3, "D8 Social": 1, "D10 Projects": 1, "D12 Equipment": 2, "D13 Proof": 2, "D15 Satellites": 2},
  "checked": "20 Oct 2026, from Ukraine, logged out",
  "blocks": [
    {"block": "1. Value proposition", "rows": [
      {"row": "Who is the site for?", "stickies": [
        {"title": "short bold label or empty", "text": "1 to 3 short sentences", "colour": "yellow", "support": "", "source": "URL, checked 20 Oct"}
      ]}
    ]}
  ]
}
```

## Blocks and rows (use exactly these, in this order)

1. Value proposition. Rows: Who is the site for? / What job does it solve? / Value for a project buyer / Value for a crane rental customer / Main advantage, as the site tells it / What it tries to do better than alternatives / Segments it pushes (e.g. wind, nuclear, power, oil and gas, data centres)
2. User jobs and needs. Rows: Pieter (project) / Dana (crane rental) / Omar (used equipment) / Claire (investor). Each sticky = one job: title "1. Find a similar project near me" etc., text = how the site handles it, support = one of "well supported", "poorly supported", "not supported", "not checked". Jobs: Pieter 1 find a similar project near me, 2 understand the service and engineering, 3 reach the right local person. Dana 1 find the nearest branch and a phone, 2 check crane specs, 3 ask for a quote. Omar 1 find a unit near me with specs, 2 ask for a price. Claire 1 find results, reports, governance.
3. Journey. Rows: Arrive (homepage first screen, entry points) / Orient (menu, services vs sectors, what-do-you-need entry) / Contact (path to a person or form) / After enquiry (confirmation, reply time; only if visible) / Search and AI. Add a "screenshots" list on the row object with file names from screenshots/<company>/ that belong to that row.
4. Local first. Rows: Languages / Country or region pages / Location suggestion / Office finder / Named local people / Where the enquiry goes.
5. Content and proof. Rows: Project library and filters / Video on site / Social on site / Freshness and dates / Safety and sustainability.
6. Enquiry and CTA. Rows: Label / Placement / Paths (rental vs project) / Form / Routing / Alternatives (phone, WhatsApp, chat, app) / After submit. Never submit a form. Routing and after-submit only if visible on the page or in its HTML; otherwise one sticky "not checked".
7. Patterns for Mammoet. Each row = one pattern. Row name = pattern. Stickies: first yellow = what they do (with source), second white = "Adopt / Adapt / Avoid: why, and which Mammoet section or page it feeds".
8. Visual quality. Rows: Visual hierarchy / Typography / Content design / Brand expression / UI consistency / Interaction details / Motion and micro-interactions / Imagery and video / Mobile / Overall perceived quality. Fill ONLY from screenshots you actually looked at (Read the png/jpg files). Source = screenshot file name.
9. Questions after the analysis. Rows: What does everyone already have, without which Mammoet would not be competitive? / What does this competitor do especially well? / What does the market solve poorly? / Where can Mammoet create a better experience? White stickies, our analysis.

## Sticky rules

- One idea per sticky, max about 35 words. Observation first. Where useful add a separate white sticky "So what for Mammoet: ...".
- Yellow = observed fact. White = our analysis, conclusion or note.
- Every yellow sticky has a source: full URL plus "checked 20 Oct" if you opened it today, or "8 Oct notes" if taken from earlier notes without rechecking. Search-snippet-only facts: add "[snippet]". Paywalled: "[unverified]".
- No evidence = no sticky. If a row has nothing, one white sticky "Not checked" or "Not present" (and say which).
- Plain ASCII only: straight quotes, no em or en dashes, no special spaces, no line breaks inside fields, no markdown. Single spaces only.
- No figures you did not see. No guessing of form routing.
- Do not mention internal agency or scope matters.
