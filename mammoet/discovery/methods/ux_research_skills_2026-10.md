# UX research skills and methods for Claude, October 2026

Checked on 2026-10-20. Every link below was opened. Dates are the last commit or the page date. Nothing was installed or run.

Project lens: B2B corporate website redesign, three sites, multi-country. Discovery only: competitor analysis, lightweight personas from client material and desk research (no interviews), journeys and flows, IA and sitemap, client workshops.

## Top 5 for this project now

1. **miguelclavel/ux-research-skills** (competitive-analysis, user-personas, journey-map, card-sort-tree-test, stakeholder-interviews). The closest match to our discovery tasks, and it forces every persona claim to cite a source with a confidence level. That is what we need with no interviews.
2. **Anthropic knowledge-work-plugins: product-management/competitive-brief** plus **design/research-synthesis**. Official, maintained, good for structured competitor briefs and for turning client documents into themes.
3. **Figma MCP + skills (figma-generate-diagram, figma-use-figjam)**. Official Figma. Draws user flows and sitemaps as FigJam diagrams, ready for client workshops.
4. **Miro plugin (official, in the Anthropic marketplace)**. Lets Claude read and write Miro boards, if the client workshops run in Miro.
5. **phuryn/pm-skills: pm-market-research** (competitor-analysis, customer-journey-map, user-personas, market-segments). Very popular and active. Useful second opinion for competitor and segment framing. Its personas assume research data, so use with care.

Method rule for all five, from NN/g 2024 to 2026: AI can organize evidence we already have. It must not invent users, quotes or feelings. Mark personas as proto-personas and every unsourced claim as an assumption.

## A. Skills, plugins and MCP servers

Fit: **Now** = useful in the current discovery phase. **Later** = useful once we test or have research data. **No** = not relevant.

| Name | Link | What it does | Last updated | Maintainer | Trust | Fit |
|---|---|---|---|---|---|---|
| ux-research-skills (18 skills) | https://github.com/miguelclavel/ux-research-skills | Research plan, stakeholder interviews, competitive analysis (patterns and gaps per flow), evidence-based personas with source and confidence, journey map with evidence, card sort and tree test, synthetic users labelled "not evidence", usability test plan and analysis, readout. | 2026-10-16 | Miguel Clavel (senior product designer) | Community. New (created 2026-10-09), 0 stars, MIT. Content is method-sound but unproven. Read SKILL.md before use. | **Now**: competitive-analysis, user-personas, journey-map, stakeholder-interviews, card-sort-tree-test, research-plan. Later: usability. |
| claude-skills-for-designers (sister repo, 10 design skills incl. research-synthesis) | https://github.com/miguelclavel/claude-skills-for-designers | Design skills and the full catalog of 28 skills by job. | 2026-10-16 | Miguel Clavel | Community, 0 stars, very new. | Now (research-synthesis for client material) |
| knowledge-work-plugins: design | https://github.com/anthropics/knowledge-work-plugins/tree/main/design | Skills: user-research (plans, guides, surveys), research-synthesis (themes, insights, segments), design-critique, accessibility-review (WCAG 2.1 AA), ux-copy, design-system, design-handoff. | Plugin folder 2026-09-21; repo 2026-10-20 | Anthropic | Official. Repo 30.6k stars, very active. | **Now**: research-synthesis on client docs. Later: design-critique, accessibility-review. |
| knowledge-work-plugins: product-management | https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management | Skills: competitive-brief (competitor or feature area, parity vs differentiation), synthesize-research, stakeholder-update, write-spec, product-brainstorming. | 2026-09-21 | Anthropic | Official. | **Now**: competitive-brief, stakeholder-update. |
| anthropics/skills | https://github.com/anthropics/skills | Reference skills: frontend-design, canvas-design, brand-guidelines, doc-coauthoring, pptx, docx, xlsx, pdf, skill-creator. No UX research skill. | 2026-10-09 | Anthropic | Official. 182k stars. | Now for deliverables only (pptx for workshop decks, xlsx for competitor matrix, skill-creator to make our own). |
| claude-plugins-official (marketplace) | https://github.com/anthropics/claude-plugins-official | Official plugin directory (315 entries). Design-relevant entries: figma, miro, canva, exa (web research). No dedicated UX research plugin. | 2026-10-20 | Anthropic | Official, 43k stars. Third-party entries are curated, not written, by Anthropic. | Directory to install from. |
| Figma MCP server + skills | https://github.com/figma/mcp-server-guide | Read design context from Figma files. Write to the canvas (beta). Skills include figma-generate-diagram (flowcharts and other diagrams), figma-use-figjam, figma-use-slides, workflow skill generate-project-plan (PRD to FigJam board). | 2026-10-19 | Figma | Vendor official. 2.1k stars. Listed in Anthropic marketplace. Canvas write is beta. | **Now**: user flows and sitemap as FigJam diagrams. |
| Miro plugin (Miro MCP) | https://github.com/miroapp/miro-ai/tree/main/claude-plugins/miro | Remote MCP at mcp.miro.com (OAuth). Reads board context, creates diagrams, stickies, tables, docs. Bundled skills are code-oriented (code explain, review, spec). | 2026-09-17 | Miro | Vendor official. 163 stars. Listed in Anthropic marketplace. | **Now** if workshops run in Miro (read workshop output, draft journey boards). |
| pm-skills: pm-market-research | https://github.com/phuryn/pm-skills/tree/main/pm-market-research | competitor-analysis, customer-journey-map, user-personas (3 personas with JTBD), market-segments, user-segmentation, market-sizing, sentiment-analysis. Also stakeholder-map in pm-execution. | 2026-10-16 | Pawel Huryn (Product Compass) | Community, popular. 27k stars, MIT, active. Product-management lens, not UX-specific. | **Now**: competitor-analysis, customer-journey-map, stakeholder-map. Personas: only as proto-personas. |
| awesome-ux-skills | https://github.com/tommyjepsen/awesome-ux-skills | Single-file skills: ux-heuristics-review (10 heuristics), journey-mapping, ux-personas, empathy-mapping, design-analysis, ux-research-methods, double-diamond, cognitive-load-conversion. | 2026-08-10 | Tommy Jepsen | Community. 273 stars. Simple, readable. | **Now**: ux-heuristics-review for the client's current three sites. |
| claude-skills: ux-researcher-designer | https://github.com/alirezarezvani/claude-skills/tree/main/product-team/skills/ux-researcher-designer | Toolkit: data-driven persona, journey map, usability test plan, research synthesis. | Skill 2026-07-03; repo 2026-08-30 | Alireza Rezvani | Community. Large mixed collection, 28k stars. Breadth over depth. | Optional. |
| ux-research-skills (interview pipeline) | https://github.com/uh-joan/ux-research-skills | From interview transcripts: empathy maps, user journey, NN/g-style persona-generator, JTBD, scenarios, storyboards, journey-figma-creator. | 2026-10-07 | Joan Saez-Pons | Community. 1 star, MIT. | **No** now (needs transcripts). Later if interviews are added. |
| neo-user-journey | https://github.com/Cornjebus/neo-user-journey | User journeys plus Playwright testing and design critique. | 2025-12-14 | Cornjebus | Community. 22 stars. Stale for 10 months. | No. |
| Dovetail MCP | https://developers.dovetail.com/docs/mcp | Search a Dovetail workspace (projects, data, highlights, tags, docs). Remote endpoint or local STDIO. | Docs 2026-09-24 | Dovetail | Vendor official. | Only if the client or agency stores research in Dovetail. |
| Maze MCP | https://help.maze.co/articles/3603930517-maze-mcp | Search Maze studies, responses and transcripts, find themes and quotes. Connector in Claude settings. | Page says "updated 2 months ago" (about Aug 2026) | Maze | Vendor official. A third-party roundup calls it beta. | Later (tree tests for the new IA). |

## B. Methods and practices that matter now (2025 to 2026)

### AI-assisted research: what holds up
- AI helps most in planning and analysis: drafting plans, questions, summaries. It cannot observe behavior, so it should not run or judge usability tests. Every output needs human review. Source: NN/g, Moran and Rosala, "Accelerating Research with AI", 2024-09-27, reviewed 2026-01-21. https://www.nngroup.com/articles/research-with-ai/
- Keep the learning with the team. Let AI do logistics (transcripts, formatting). Keep sense-making and debriefs human. Source: NN/g, Rosala, "Don't Outsource the Learning", 2026-07-17. https://www.nngroup.com/articles/human-led-research-still-matters/
- One AI output is an example, not an evaluation. Run the same prompt on several inputs and repeat before trusting a skill. Source: NN/g, 2026-08-14. https://www.nngroup.com/articles/eval-ai-output/
- Research output is becoming context for AI. NN/g proposes a "UX.md" file with research findings, glossary, user models and standards that teams feed to their AI tools. For us: keep one living project context file (personas, glossary, sites, countries). Source: NN/g, Alicea, "UX-Context Design", 2026-07-24. https://www.nngroup.com/articles/ux-context-design/
- Industry picture: 69% of respondents use AI in some research projects (up 19 points). Main uses are transcription, synthesis and question drafting. 82% say human judgment matters most for nuance and emotion. Source: Maze, "Future of User Research Report 2026", 2026-03-11, about 500 respondents. https://maze.co/blog/future-user-research-2026/

### Synthetic users and their limits
- Useful for desk research on a new domain, piloting an interview guide, and generating hypotheses such as proto-personas. Not useful for validation, final decisions, behavior evidence, or niche populations. Never present them as user research. Source: NN/g, Rosala and Moran, 2024-06-21. https://www.nngroup.com/articles/synthetic-users/
- Newest NN/g test: 120 synthetic vs 604 human respondents reached the same headline answer, but synthetic answers were far less varied (about a dozen labels vs 50+). Rare views and subgroup differences disappear. Source: NN/g, Banawa, 2026-10-16. https://www.nngroup.com/articles/synthetic-users-vs-human-respondents/
- Digital twins (models of specific people) are a desk research aid, not a replacement for customers. Source: NN/g, Budiu, 2025-08-01. https://www.nngroup.com/articles/digital-twins/
- For this project: heavy lifting buyers (engineers, project managers, procurement, multi-country) are a niche, poorly documented online population. Synthetic users are weakest exactly here. Use them at most to stress-test our proto-personas, labelled as hypotheses.

### Lightweight personas without interviews
- Proto-personas are built from existing knowledge and assumptions, often in a 2 to 4 hour workshop. Good for alignment and for surfacing hidden assumptions. Risk: they encode team bias. Treat them as hypotheses. Source: NN/g, Laubheimer, "3 Persona Types", 2020-06-21. https://www.nngroup.com/articles/persona-types/
- AI can sort and summarize existing evidence, but must not fabricate quotes, emotions or a "typical user". Any note without a source is an assumption. Source: NN/g, Krause, "AI Can't Replace Real Research in Empathy Mapping", 2026-08-28. https://www.nngroup.com/articles/ai-empathy-mapping/
- Practice for us: every persona line cites a client document, analytics, sales or support input, or desk source. Unsourced lines are flagged. Run the client workshop to confirm or correct them.

### Journeys and flows
- Journeys cover a larger goal across channels and weeks, with thoughts and feelings. Flows cover one task in one product, actions and system responses, no emotions. Use flows to zoom into one journey step. Source: NN/g, Kaplan, "User Journeys vs. User Flows", 2023-04-16, reviewed 2026-08-27. https://www.nngroup.com/articles/user-journeys-vs-user-flows/
- For us: one journey per proto-persona for the long B2B buying cycle (research, shortlist, RFQ, project, aftercare). Flows for key site tasks (find a capability, find a local office, request a quote, find equipment specs, careers).

### Desk research and competitive review for B2B sites
- B2B site guidance: content for each stage of a long buying process, support for collaborative purchasing and internal justification, both "users" and "choosers", contact and quote paths, international customers. Source: NN/g report "B2B Website Usability", 3rd edition (date not shown on page). https://www.nngroup.com/reports/b2b-websites-usability/
- Baymard expanded UX-Ray 2.0 to 154 heuristics (Jan 2026), with a self-reported 95% match to expert auditors. Their research is ecommerce-focused, so it fits only the parts of our sites with equipment or quote flows. Source: Baymard, "2025 in Review and 2026 Roadmap", 2026-01-27. https://baymard.com/research-articles/year-in-review-2025-and-2026-roadmap
- Practice for us: compare competitors per task and per flow (patterns, conventions, gaps), not as a feature list. Capture screenshots and URLs as evidence for each claim.

### Research ops and democratization
- Demand for research rose (66% report higher demand). Non-researchers now run studies. Support is uneven: 61% give templates, 49% have a repository, 13% give nothing. Source: Maze 2026 report, 2026-03-11. https://maze.co/blog/future-user-research-2026/
- For us: treat skills as templates. Keep one evidence log (source, date, claim) in the repo, so personas, journeys and the sitemap trace back to it.

### General context
- UX Collective editors describe a shift of design decisions toward algorithms and stakeholders, and data replacing some research. Source: Teixeira and Braga, "The State of UX Design in 2025". https://trends.uxdesign.cc/ (no 2026 edition found on the page).

## Not verified / could not open

- **NN/g "State of UX 2026"**: only cited by vendor blogs. No page found on nngroup.com. Not used.
- **Dovetail 2026 research report**: no Dovetail-published report found. Figures in competitor blogs (getperspective.ai, koji.so) are not used.
- **Official Miro MCP outside the plugin**: search returned only community servers (jlromano, k-jarzyna, evalstate). Not listed. Only the official miroapp/miro-ai repo is listed above.
- **UXPin, NN/g skills or MCP servers**: none found. Not listed.
- **https://www.nngroup.com/articles/ai-ux-research/**: returned 404.
- **Skill directories** (mcpmarket.com, skillsdirectory.com, claudedirectory.org, open-design.ai): aggregators. Not opened, not listed. They mirror the GitHub repos above.
- **Per-skill quality**: SKILL.md frontmatter was read for the listed skills. Full bodies were not tested. Run each on a sample before relying on it.
