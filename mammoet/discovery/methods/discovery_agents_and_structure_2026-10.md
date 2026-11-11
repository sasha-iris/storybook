# Subagents and folder structure for the Mammoet discovery

Checked on 2026-10-20. Every link below was opened on that date, except where marked. Nothing was installed, run or activated. Draft agent files are in `discovery/methods/agent_drafts/`. They are not active, because Claude Code only loads agents from `.claude/agents/`, `~/.claude/agents/`, plugins or the `--agents` flag.

## Part 1. Subagents

### 1.1 What the official docs say (October 2026)

**File format.** A subagent is a Markdown file with YAML frontmatter. The body is its system prompt. Only `name` and `description` are required. Other fields that matter for us:

| Field | Use here |
|---|---|
| `tools` | Allowlist. If you leave it out, the agent inherits every tool, including MCP tools. Always set it. |
| `disallowedTools` | Removes tools from the inherited set. |
| `model` | `sonnet`, `opus`, `haiku`, `fable`, a full model ID, or `inherit`. |
| `skills` | Preloads full skill content at startup. It does not block other skills. |
| `memory` | `user`, `project` or `local`. Gives the agent a persistent notes folder. It also turns on Read, Write and Edit. |
| `permissionMode`, `maxTurns`, `effort`, `color`, `background`, `isolation`, `hooks`, `mcpServers`, `omitClaudeMd` | Optional. |

Locations and priority: managed settings, then `--agents`, then `.claude/agents/` (project), then `~/.claude/agents/` (user), then plugins. A project agent with the same name beats a user agent. Source: [Claude Code docs, Subagents](https://code.claude.com/docs/en/sub-agents) (no page date; read 2026-10-20).

**How delegation works.** Claude reads each `description` to decide when to delegate. "Use proactively" in the description makes delegation more likely. Keep descriptions short. Claude Code warns when all custom descriptions together pass 15,000 tokens. Put detail in the body, which loads only when the agent runs. Same source.

**What a subagent gets.** Its own system prompt, preloaded skills, CLAUDE.md and git status, and whatever the main session passes in the prompt. It does not see the conversation. It cannot ask the user questions (AskUserQuestion is removed). It returns a summary. Sources: [Subagents](https://code.claude.com/docs/en/sub-agents), [Extend Claude Code](https://code.claude.com/docs/en/features-overview).

**Docs advice on design.** Focused system prompts. Limit tools on purpose. Check project agents into version control. Send cheap work to a cheaper model. The read-only examples use `tools: Read, Grep, Glob`. Source: [Subagents](https://code.claude.com/docs/en/sub-agents).

### 1.2 Agent, skill, plugin, CLAUDE.md, hook: which one

From [Extend Claude Code](https://code.claude.com/docs/en/features-overview) and [Steering Claude Code](https://claude.com/blog/steering-claude-code-skills-hooks-rules-subagents-and-more) (Anthropic blog, 18 Jun 2026):

- **CLAUDE.md**: rules Claude must always follow. Loads every session. Keep it under 200 lines.
- **Skill**: a method or checklist you reuse. Runs in the main conversation. Only the name and description load until it is used. Best when you want to see and steer the work.
- **Subagent**: a side task that reads a lot and returns a short result. Own context, own tool limits. Best for checks, parallel reviews, and work you do not need to watch.
- **Plugin**: packaging. Use it when the same set of skills and agents must go to a second project or to colleagues. Every enabled plugin adds its descriptions to every session ([Plugins](https://code.claude.com/docs/en/plugins)).
- **Hook**: something that must happen every time. An instruction in CLAUDE.md or an agent is a request, not a guarantee. A hook is enforcement.
- **Combine**: an agent can preload a skill (`skills:`), and a skill can run inside an agent (`context: fork`) ([Skills](https://code.claude.com/docs/en/skills)).

Rule for this project: the method lives in a skill; the project rules and sources live in the agent. The agent preloads the skill and adds "which files, which evidence rules, where to write". That avoids copying method text.

### 1.3 Read-only vs write, and verification

- **Reviewers and checkers are read-only** (`Read, Grep, Glob`, plus web tools when they must check live pages). They return findings. The main session decides what to change. This keeps the person who wrote a draft separate from the one who checks it. Anthropic calls this the evaluator and optimizer pattern ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), 19 Dec 2024).
- **Builders get Write, not Edit, and one output folder.** Each writes a new dated, versioned file. The output path is set in the prompt only. If you need a hard block on other paths, add a PreToolUse hook. Instructions alone are not enforcement ([Extend Claude Code](https://code.claude.com/docs/en/features-overview)).
- **No Bash in any of the drafts.** None of these tasks needs a shell.
- **Brief the agent fully.** Anthropic's research system found that each subagent needs an objective, an output format, guidance on tools and sources, and clear limits. Vague briefs caused repeated work and gaps. They also used a separate citation step after research ([How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system), 13 Jun 2025).
- **Short returns.** Subagents should return a condensed result, often 1,000 to 2,000 tokens ([Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), 29 Sep 2025).
- **Skills from other people.** Review them before use. A skill can carry instructions or code you did not expect ([Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills), 16 Oct 2025).

### 1.4 What is installed already (do not duplicate)

Checked in `~/.claude/skills/`, `.claude/skills/` and `~/.claude/plugins/installed_plugins.json` on 2026-10-20.

| Need | Already covered by | Gap a new agent fills |
|---|---|---|
| Persona method | project `ux-personas`; `pm-market-research:user-personas`; `design:user-research` | Project evidence rules, no-interview labelling, source per line |
| Journey method | project `journey-mapping`; `pm-market-research:customer-journey-map` | Patricia's current and target flows as the backbone, three-site crossings |
| Competitor method | `pm-market-research:competitor-analysis`; `product-management:competitive-brief` | Our site card template, one card per site, in parallel |
| Synthesis | `design:research-synthesis`; `product-management:synthesize-research` | None. Use as is |
| UI and IA review of built pages | `review-ux`, `ux-heuristics-review`, `design:design-critique` | Review of sitemap and block structure documents |
| Spec and assumptions | `review-ba` | Contract (SOW) and "do not say" check |
| Client-facing prose | `humanizer`, `ux-writer`, `design:ux-copy`, `product-management:stakeholder-update` | None. See below |
| Accessibility, QA | `a11y-review`, `review-qa` | Not needed in discovery |
| Diagrams | `figma:figma-generate-diagram`, `figma:figma-use-figjam` | None |

**No client-facing writer agent.** Writing for Patricia needs back and forth with Sasha, and the docs say that kind of work belongs in the main conversation. Use `humanizer` plus `ux-writer` in the main session, then run `scope-guard`.

### 1.5 Proposed agents (7)

All drafts are in `discovery/methods/agent_drafts/`. To activate one later, copy it to `.claude/agents/` and restart the session.

| Agent | Purpose | Triggers | Tools | Reads | Writes |
|---|---|---|---|---|---|
| `evidence-verifier` | Checks every factual claim in a draft against its source, verdict per claim | Proactively before anything leaves the team; after any agent reports facts | Read, Grep, Glob, WebFetch, WebSearch (opus) | The draft, `client_docs/`, `meetings/`, `research_notes/verification/`, live pages | Nothing. Returns a table, ready to paste into the evidence log |
| `competitor-site-reviewer` | Fills one site card per run | A card is needed or is stale; run in parallel | Read, Grep, Glob, WebFetch, WebSearch, Write (sonnet) | Template, `HANDOFF.md` s.10, client competitor PDF, framework report | `discovery/competitor_analysis/sites/<slug>.md` |
| `persona-builder` | Proto-personas with source and evidence strength per line | User profiles needed, or new client input on user types | Read, Grep, Glob, Write; preloads `ux-personas` | Patricia's deck, `meetings/`, `personas_evidence.md`, audiences notes | `discovery/personas/YYYY-MM-DD_proto-personas_vNN.md` |
| `journey-flow-mapper` | Journeys per user type plus Mermaid task flows, today and target | After personas exist | Read, Grep, Glob, Write; preloads `journey-mapping` | Latest personas, Patricia's flows, IA audit, `HANDOFF.md` s.9 | `discovery/journeys/YYYY-MM-DD_journeys_vNN.md` |
| `ia-sitemap-reviewer` | Reviews sitemap, navigation and homepage block drafts against journeys, evidence and the 50-section cap | Proactively after a sitemap draft changes; before session 2 and readout | Read, Grep, Glob (opus) | Draft under `discovery/ia/`, journeys, personas, IA audit, `HANDOFF.md` s.4 and s.9 | Nothing. Returns findings and a verdict |
| `scope-guard` | Checks any client-facing item against SOW facts and the "do not say" list | Proactively before anything is shown or sent to the client | Read, Grep, Glob (opus) | `HANDOFF.md` s.4, 5, 12; `CLAUDE.md` | Nothing. Returns a table and a verdict |
| `workshop-prep` | Session pack: agenda, hypotheses, questions, board frames, spoken intro | Preparing sessions on 26 and 29 Oct, the AC/UE brainstorm, the readout | Read, Grep, Glob, Write | `HANDOFF.md` s.6, all `discovery/` outputs, `meetings/` | `discovery/workshops/YYYY-MM-DD_<slug>/session_plan_vNN.md` |

Notes:
- `scope-guard` cannot open the SOW. It is a Google Doc read through Sasha's Chrome. It works from the SOW summary in `HANDOFF.md` section 4 and says "check SOW wording" when exact text matters.
- WebFetch cannot see script-rendered pages (contact forms, case filters). The two web agents mark those rows "not checked: needs a browser". The main session checks them in Chrome, as `CLAUDE.md` requires.
- Subagents load `CLAUDE.md`, so they inherit the tone and scope rules. They answer the main session, which speaks Ukrainian with Sasha. Files stay in English.
- `memory:` is left off. The evidence log is the shared memory, and it is visible to people.
- Order of use in a typical day: builder agent, then `evidence-verifier`, then `scope-guard` if it goes to the client, then `humanizer` in the main session.

## Part 2. Folder structure

### 2.1 Practices that apply

- **Atomic research.** Tomer Sharon's Polaris at WeWork stores research as nuggets: an observation, its evidence, and tags ([Democratizing UX](https://www.wework.com/ideas/democratizing-ux), 12 Jan 2017). Daniel Pidcock's model adds layers: experiments, facts, insights, conclusions or recommendations, each linked to the one below ([Maze, Atomic research](https://maze.co/collections/user-research/atomic-research/), 7 Jan 2025). Dovetail's rule: every insight should be traceable to specific observations. Dovetail also says full atomic systems suit teams that research all the time, and lighter methods suit one-off projects ([Dovetail, Atomic research vs thematic analysis vs affinity mapping](https://dovetail.com/research/atomic-research-vs-thematic-analysis-vs-affinity-mapping/), updated 2 Jun 2026). For us: a light version. One evidence log with IDs, and insights that cite IDs. No database tool.
- **Research repository.** Store reports, insights, study materials, recordings with transcripts and raw notes. Keep insights as their own items, and keep raw notes too. A document library is easy to add to but hard to search. An insight database is easy to search but harder to keep up. You can combine them: insights link to the study folder they came from. Start with a few broad tags ([NN/g, Research Repositories 101](https://www.nngroup.com/articles/research-repositories/), Maria Rosala, 5 Jul 2024).
- **One context file for AI work.** NN/g's UX-context design article proposes a UX.md: research findings written as insights, interaction standards, a glossary of user and domain terms, user models and world models. Plain Markdown next to the work. A human curates it. It is never finished. It can also act as an index to other context files ([NN/g, Context Is the New UX Deliverable](https://www.nngroup.com/articles/ux-context-design/), Tony Alicea, 24 Jul 2026). NN/g presents UX.md as an idea, not a standard.
- **Proto-personas are hypotheses.** Personas made with no new research must be treated as hypotheses and revised as the team learns ([NN/g, 3 Persona Types](https://www.nngroup.com/articles/persona-types/), Page Laubheimer, 21 Jun 2020).
- **CLAUDE.md and notes files.** Keep CLAUDE.md under 200 lines. `@path` imports load at launch, so they do not save context. Paths with spaces need a backslash before each space to import ([Claude Code docs, Memory](https://code.claude.com/docs/en/memory)). Anthropic recommends agents keep structured notes outside the context window, such as a NOTES.md, and use folder names, naming and dates as signals of purpose ([Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), 29 Sep 2025).
- **Naming.** ISO 8601 dates (YYYY-MM-DD), no spaces, no special characters, version numbers in the name, names that make sense outside their folder ([Queen's University Library, Name and organize](https://guides.library.queensu.ca/dv-deposit-guidelines/review/name-and-organize), updated 20 Apr 2026).

### 2.2 Assessment of the current structure

Good already:
- Raw client files are apart from our work (`client_docs/`).
- Meetings use dated folders with transcript and summary side by side.
- `research_notes/verification/` keeps checked facts apart from the reports.
- The site card template forces a URL behind every score. That is atomic research in practice.
- CLAUDE.md is short (27 lines) and points to HANDOFF.md.

Gaps:
1. **No single evidence log.** Facts live in HANDOFF.md, four verification files and two reports. An agent or a deliverable cannot cite a fact by ID, and nobody can see when a fact was last checked.
2. **No home for client-facing deliverables.** Drafts, internal notes and what the client saw would mix in `discovery/`. There is no record of what was sent, when, and in which review round. The SOW counts review rounds, so this matters.
3. **HANDOFF.md does three jobs.** It holds project state, a fact base and user knowledge (sections 7, 8, 9, 11). At 183 lines it is fine now, but it will grow every day of discovery.
4. **No folders yet for personas, journeys, IA and workshops,** which this week will produce.
5. **Names with spaces** in `research_notes/` and `reports/`. Minor, but they break `@` imports and are awkward in agent prompts.
6. **Not under its own version control.** The git root is `~/experiments`, and `mammoet/` is untracked there. Overwritten drafts cannot be recovered.

### 2.3 Target structure

New items are marked NEW. Nothing existing moves.

```
mammoet/
  CLAUDE.md                    Always-on rules: tone, scope, verification, folder map, naming rules. Under 200 lines.
  HANDOFF.md                   Project state: people, links, contract summary, open issues, next steps. Dated. Updated at session end.
  UX.md                        NEW. Curated user and domain context: glossary, user types, world model, top insights with evidence IDs.
  client_docs/                 Raw client files exactly as received. Never edited or renamed.
    _index.md                  NEW. One row per file: name, received date, from whom, what it is, version.
  meetings/
    YYYY-MM-DD_<meeting>/      transcript.md and tool summaries (raw), plus notes.md (ours) and decisions.md.
  kickoff/                     Our kickoff prep (speech, questions). Frozen after 19 Oct.
  reports/                     Early October desk research. Frozen. Leads, not evidence.
  research_notes/              Raw notes behind the reports. Frozen.
    verification/              Fact checks of 9 Oct.
  discovery/                   Working synthesis. Drafts live here.
    evidence/                  NEW
      evidence_log.md          One row per fact (format below). The single place facts are cited from.
      insights.md              Insights and hypotheses, each citing fact IDs.
    competitor_analysis/       Template, one card per site, references.
    personas/                  NEW. Dated, versioned proto-persona drafts.
    journeys/                  NEW. Journeys and task flows (Mermaid), dated and versioned.
    ia/                        NEW. Current IA, sitemap drafts for all three sites, homepage block structure.
    workshops/                 NEW
      YYYY-MM-DD_<session>/    Plan, board export, outcomes.
    reviews/                   NEW. Saved outputs of verifier, scope-guard and IA reviews worth keeping, dated.
    methods/                   Research plan, method notes, agent drafts.
  deliverables/                NEW. Only what the client sees, final for a round.
    _sent_log.md               NEW. Date, file, sent to, review round, feedback due, feedback received.
    YYYY-MM-DD_<deliverable>_vNN.<ext>
  .claude/
    skills/                    Project skills.
    agents/                    NEW, later. Approved agent files copied from discovery/methods/agent_drafts/.
```

Three layers, in one direction: raw inputs (`client_docs/`, `meetings/`, `research_notes/`) feed synthesis (`discovery/`), which feeds `deliverables/`. Nothing in a lower layer is edited by work in a higher one.

### 2.4 Evidence log format

One Markdown table in `discovery/evidence/evidence_log.md`:

| ID | Fact | Source | Type | Checked | By | Confidence | Used in |
|---|---|---|---|---|---|---|---|
| F-0001 | 290 case studies on mammoet.com | /api/casestudy | site data | 2026-10-19 | Claude, re-checked Sasha | high | personas_v01, ia_v01 |

- `Type`: client said, client document, site data, competitor site, desk research.
- IDs never change and are never reused. A wrong fact gets "superseded by F-0123", it is not deleted.
- Insights in `insights.md` use I-001 and list the F-IDs behind them. Deliverables cite F or I IDs in speaker notes or footnotes.
- Seed it from HANDOFF.md section 9 and `research_notes/verification/`. Do not retype the reports.

### 2.5 How CLAUDE.md, HANDOFF.md and UX.md relate

- **CLAUDE.md** says how to work. Rules only. It points to the other two and to the evidence log. It does not import them with `@`, because HANDOFF.md is about 20 KB and imports load every session.
- **HANDOFF.md** says where the project is. State, people, links, contract summary, open issues, next steps, date at the top. Over time it replaces fact paragraphs with "see F-0012 to F-0040" pointers.
- **UX.md** says what we know about users and the domain. Short, curated by Sasha, cites F and I IDs. It is what personas, journeys, IA and future design agents read first. Start it small, as NN/g suggests: a glossary and the five user types.
- **evidence_log.md** holds the facts. The other three cite it and never restate numbers without an ID.

### 2.6 Naming rules (put a short version in CLAUDE.md)

1. Dates first, ISO format: `YYYY-MM-DD_<topic>`. For dated folders and dated files.
2. Lowercase, words joined by hyphens inside a slug, underscore between parts: `2026-10-26_session-1`.
3. No spaces, no brackets, no special characters in anything we create.
4. Versions as `_v01`, `_v02`. Never overwrite a version that someone outside the team has seen.
5. Client files keep their original names. `client_docs/_index.md` maps them.
6. Underscore prefix for helper files that are not content: `_index.md`, `_site_card_template.md`, `_sent_log.md`.
7. Deliverable names say what they are without the folder: `2026-11-03_discovery-readout_v01.pdf`.

### 2.7 Moves I would suggest, and why

None are required. In order of value:

1. **Track the folder in git** (Sasha's or the main session's call, not done here). It is untracked in the parent repo now. Versioned files help, but git is what makes a lost draft recoverable.
2. **Rename the two folders in `research_notes/` that have spaces**, for example to `competitor-research-framework/` and `discovery-research/`. Reason: `@` imports and agent prompts break on spaces. A search on 2026-10-20 found the old paths in at least 10 files: three notes inside `research_notes/` itself, site cards and reference cards in `discovery/competitor_analysis/` (for example `references/audi_f1.md`), and three of the agent drafts. A rename means updating all of them in the same step. Low priority. Skip it if anyone is working in those folders the same day.
3. **Do not move** `kickoff/` into `meetings/2026-10-19_kickoff/`. It would be tidier, but HANDOFF.md and CLAUDE.md point to `kickoff/` and the gain is small.
4. **Do not rename client files.** Raw inputs stay exactly as received, so anyone can match them to the email or Notion they came from.

## What was not verified

- The NN/g repository article URL was reached at `/articles/research-repositories/`; its title on the page is "Research Repositories 101".
- Tomer Sharon's original Medium posts on nuggets could not be found. The WeWork article by Sharon (2017) was used instead. Daniel Pidcock's own article (prototypr.io) returned 403, so his model is cited through Maze.
- The Dovetail blog URL `dovetail.com/blog/atomic-research` returned 404. The Dovetail research page above was used.
- The Claude Code doc pages show no publish date. They were read on 2026-10-20 and match Claude Code as installed today.
- The draft agents have not been run. Test each one on a real file before copying it to `.claude/agents/`.
