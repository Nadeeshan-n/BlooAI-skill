# Bloo Content Engine architecture

**Phase 1 decision** — Keep the system in one Git repository. Use readable
files for shared knowledge, instructions and handoffs. The coordinator
and brand specialist share one brief. The researcher shares evidence through the [research handoff](contracts/research.md). Other production roles are proposals.
No scheduler, service, database or publishing integration is required.

## What Codex provides

| Mechanism | Documented behavior | How Bloo uses it |
| --- | --- | --- |
| Project instructions | Codex assembles applicable instructions from the project root toward the working directory at session start. Closer instructions can override broader ones. | Keep shared rules in the root [AGENTS.md](AGENTS.md). Add narrower instructions only if a directory genuinely needs them. |
| Local skill discovery | Codex scans `.agents/skills/` in the current directory and its ancestors through the repository root. | Put shared skills at the root under `.agents/skills/<name>/SKILL.md`. Use unique, descriptive names prefixed with `bloo-`. |
| Skill loading | Codex can select skills by task or by explicit mention. It loads full instructions on selection. The initial list can omit descriptions. | Make names meaningful on their own. Describe when to use and skip the skill. Test both explicit and implicit selection. |
| Skill package | Each `SKILL.md` requires YAML front matter with `name` and `description`, followed by Markdown instructions. | Start with instructions. Add private `references/`, `assets/` or `scripts/` only when useful. Optional `agents/openai.yaml` can configure presentation, invocation policy or tool dependencies. |

Official OpenAI documentation reviewed on 22 December 2026
— [Build skills](https://developers.openai.com/codex/skills/) and
[Custom instructions with AGENTS.md](https://developers.openai.com/codex/guides/agents-md/).

## What Bloo adds

A skill is a set of instructions that Codex can follow. A reference to
another skill does not launch a worker or guarantee that the skill is
available. Codex follows the selected workflow and carries the handoff
forward in the current task. The roles below describe responsibilities,
not separate running processes.

| Role | Receives | Returns |
| --- | --- | --- |
| Master, `bloo-content-engine` | User request, available capabilities and relevant brand decisions | Brief, selected workflow, outstanding questions and an honest status for each step |
| Brand, `bloo-brand-system` | Brief scope, constraints, assets or draft | Sourced choices, eligible resources, review findings and unresolved dependencies |
| Research and fact-checking, `bloo-ai-news-researcher` | Topic, date range, source material | Claim-by-claim evidence, links, dates, disagreements and uncertainty |
| Strategy and writing, `bloo-content-writer` | Audience, purpose, format and reviewed evidence | Angle, outline and draft with claim references |
| Creative direction | Brief, draft and confirmed brand choices | Visual brief, asset needs and proposals for unresolved choices |
| Production | Visual brief, copy and available resources | Requested 2D or 3D assets, post, carousel or motion draft and preview |
| Editorial and visual review | Brief, evidence, draft and rendered output where relevant | Specific findings, affected claims or frames, required revisions and review status |

The master selects only the stages a request needs. A single-purpose task
can go directly to a specialist once that skill exists. Specialists own
their methods. The master owns the brief, stage order and final summary.
Keep review separate so a reviewer can trace a claim back to the source or
a design choice back to the brief.

## Brand integration

For any route that needs identity decisions the coordinator resolves
`bloo-brand-system` in the project discovery directory. Before placement
it can read the staged file directly and report that access method. Use
the [brand handoff](contracts/brand.md) for planning guidance, asset
selection and review of actual material. Any future specialist can use
the same handoff without starting the coordinator again.

The brand specialist owns the comparison against the current record.
The coordinator keeps the findings and dependencies in the original
brief. For example, missing logo artwork blocks a required logo export
while a separate text review can finish. A review can be complete while
the design remains blocked. No review changes the owner's decisions.

## Shared files and handoffs

- [Brand knowledge](brand/README.md) owns confirmed decisions. Consult
  [open decisions](brand/open-decisions.md) before turning an assumption into a design choice.
- [Workflows](workflows/README.md) define which stage follows which, including
  when a revision returns to an earlier stage. [Contracts](contracts/README.md)
  define the information each stage receives and returns.
- [Assets](assets/README.md) supply reusable inputs. [Templates](templates/README.md)
  define how content fits a format. Skill-specific examples can stay inside
  the skill. Shared resources have one maintained copy.
- [Tests](tests/README.md) cover selection, missing inputs, evidence quality
  and output review. A passed check does not grant brand or publication approval.

Use the repository root as the base for shared file references in a brief.
For small tasks the handoff can stay in the conversation. If work needs to
resume later, save the brief, evidence and drafts under `outputs/<job-id>/`
and retain the same job and claim identifiers across revisions. This local
directory is ignored by Git. Move reusable resources into the appropriate
shared directory deliberately, with their provenance and approval status.

## Example route

Suppose an editor asks for a carousel explaining an AI feature announced
today. This is a hypothetical request.

1. The master records the audience, language, platform and publication date
   if provided. It identifies any gaps affecting the request.
2. Research checks the announcement and release notes. If access is limited
   to a beta, the evidence must distinguish the announcement from broad availability.
3. Writing links factual slides to the evidence. If availability remains
   disputed, flag the claim for a decision or omit it.
4. Creative direction consults the brand record. A proposed layout stays
   provisional. Production uses only the resources needed for this carousel.
5. Review sends a misleading claim back to research or writing and a clipped
   caption back to layout. Recheck changed slides and their dependencies.
   Deliver a draft with remaining limitations and review status.

**Current scope** — The coordinator can plan this route, inspect available
capabilities, check supplied artifacts and organize files. It cannot infer
that any specialist is available from this example. For production, follow
the applicable specialist instructions only when accessible and record
actual results, missing prerequisites and review limits. For a plan, stop
at the checked brief. See [setup](README.md#start-in-codex) for discovery.
