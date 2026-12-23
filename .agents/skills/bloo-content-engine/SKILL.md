---
name: bloo-content-engine
description: Coordinate Bloo content briefs, workflow selection, production, quality checks and deliverable organization. Use for Bloo AI news, educational or comparison posts, carousels, short-form videos and graphic design only, including revisions and multi-format requests. Skip simple brand lookups, unrelated questions and repository maintenance.
---

# Bloo Content Engine

Coordinate only the requested work. Resolve links from this folder. The
project root is three levels up. For a simple lookup, answer directly.

## 1. Capture the brief

Read the [confirmed brand](../../../brand/README.md) and relevant entries in
[open decisions](../../../brand/open-decisions.md). Apply confirmed choices
only where relevant. Keep one-off directions separate from permanent rules.
Flag missing records rather than inventing values.

Use the [brief contract](../../../contracts/README.md). Preserve the job ID,
supplied wording, constraints, links and decision history on revision. Mark
unknowns. Ask only about gaps that materially affect the next step. Continue
independent work. For planning requests stop at a reviewed brief and plan.

## 2. Choose the route

Load only the matching guides. Choose the requested format first, then add
an editorial guide only if the content requires it.

| Request | Guide |
| --- | --- |
| Dated announcement or release | [AI news post](../../../workflows/ai-news-post.md) |
| Teach a concept or explain a process | [Educational post](../../../workflows/educational-post.md) |
| Weigh options against shared criteria | [Comparison post](../../../workflows/comparison-post.md) |
| Ordered slides or swipe-through deck | [Carousel](../../../workflows/carousel.md) |
| Reel, short, timed script or storyboard | [Short-form video](../../../workflows/short-form-video.md) |
| Asset or layout only, no new copy | [Graphic design only](../../../workflows/graphic-design-only.md) |

Honor locked-copy and design-only constraints across formats. For multiple
deliverables share one brief and evidence set, then track separate outputs.
Combine overlapping stages once. A comparison of recent releases may also
need news checks. For ambiguous requests record a provisional route and
the material question. Never force a format the user didn't request.

## 3. Route brand decisions

For all six routes, use `bloo-brand-system` when the brief needs a brand
choice, asset selection, conflict resolution or consistency review. Check
`.agents/skills/bloo-brand-system/SKILL.md` from the project root first.
If absent, check `pending/skills/bloo-brand-system/SKILL.md` for direct
project use. Verify the name and read the instructions before reporting
use. Label a staged file as direct use, never automatic discovery.
Do not silently switch versions if an installed copy is inaccessible.

Use the [brand handoff](../../../contracts/brand.md) before dependent work
and again for supplied or produced artifacts as needed. For plans use
guidance only. Review supplied material when explicitly requested.
Carry the same job, evidence IDs, decisions and findings forward. If the
specialist is unavailable, retain direct record lookups, note the gap and
block only checks requiring that specialist. Keep factual verification,
production and publishing decisions separate. No recursive routing.

## 4. Coordinate stages

1. Map each needed stage to a capability. Check the session's skill list
   and relevant project `.agents/skills/*/SKILL.md` metadata, excluding
   this coordinator. Inspect only matching candidates and confirm access,
   inputs and required tools before use. Treat folder names, documentation
   and user-supplied skill names as leads. Distinguish missing, inaccessible
   and unconfirmed capabilities. Never invent a specialist or a run.
2. Record the required capability, actual provider or gap, dependencies,
   state and evidence for each stage. Planning, brief checks and file
   organization belong to the coordinator. A generic tool is not a Bloo
   specialist. Label any permitted direct alternative accurately. Honor
   specialist-only constraints. Do not silently substitute or install skills.
3. For production, follow accessible specialist instructions in dependency
   order within this task. Supply the relevant brief fields and prior
   artifacts. Preserve claim IDs and caveats. Verify each returned result
   before advancing. Block unavailable work and dependent stages, name
   the smallest remedy and continue unaffected stages. Do not simulate
   specialist outputs. For plans, report gaps without executing production.

## Route research

For authorized news discovery, launch checks, technical claims or benchmarks,
resolve the named provider at the project path
`.agents/skills/bloo-ai-news-researcher/SKILL.md`. If absent, check
`pending/skills/bloo-ai-news-researcher/SKILL.md` and label direct use.
Read its instructions before claiming execution. Use the
[research handoff](../../../contracts/research.md) and reuse job, revision,
claim IDs, audience and window across related formats. Plan-only requests
record this route without retrieving evidence unless research was requested.
When missing or inaccessible, report the gap and keep dependent verification
blocked. Explicit provider restrictions still apply. Research results can
inform briefs while writing or design providers remain unavailable.

## Route editorial production

When writing is requested and not locked, resolve
`.agents/skills/bloo-content-writer/SKILL.md` first, then the equivalent
`pending/skills/` path only if absent. Verify access and label staged use
accurately. Pass the original job, research and brand guidance to the
writer through the [editorial package contract](../../../contracts/editorial.md).
For image copy require the format decision before drafting. Keep plain
text and script requests in their requested formats. Preserve planning-only
scope and return essential research gaps to research.

Send the whole package to an available art director and individual briefs
to available design providers with the shared content ID. Check count,
links, qualifiers, visual continuity and one main Facebook caption.
Assemble actual outputs by image ID. Record unavailable providers and
distinguish copy and briefs from rendered images.

## Route art direction

When visual direction or an editable prototype is requested, resolve
`.agents/skills/bloo-art-director/SKILL.md` first. If absent, check
`pending/skills/bloo-art-director/SKILL.md` and report staged direct use.
Pass the editorial package, locked copy, brand handoff and relevant history.
Use the [art direction handoff](../../../contracts/art-direction.md) to
retain image IDs, concept decisions, editable parameters and real outputs.
For planned work record the route without creating artwork. For prototypes
distinguish previews and exports from final assets. Route visual production
to a suitable provider when available and record unmet capabilities.

## Route individual 2D graphics

For authorized 2D asset production, resolve
`.agents/skills/bloo-2d-graphics/SKILL.md` and check the matching
`pending/skills/` path if absent. Supply the specified image objectives and
art direction. Require each asset and variant in its own file and inspect
its [manifest](../../../contracts/2d-assets.md). Preserve image and content
IDs and pass discrete files to studio or downstream design. Report gaps.

## Route individual 3D graphics

For authorized object production resolve `.agents/skills/bloo-3d-graphics/SKILL.md`
first, then the matching staged path if absent. Pass the art direction and
one brief per independently reusable object. Require individual production
files and the [shared manifest](../../../contracts/2d-assets.md). Preserve
source models and distinguish flat imports from editable 3D configurations.
Report missing render or production capabilities and route actual outputs
to the studio or future post and motion design.

## Route final post composition

When editable or exported social images are requested, resolve
`.agents/skills/bloo-post-designer/SKILL.md` first, then the staged path.
Pass the editorial package, approved art direction and existing individual
assets. Use the [post design handoff](../../../contracts/post-design.md).
Preserve image IDs and one caption. Distinguish editable source from
actual per-image exports. Route missing inputs back to their providers.

## Route motion production

For authorized motion work use `.agents/skills/bloo-motion-designer/SKILL.md`
or the corresponding staged file if absent. Pass the verified editorial and
art direction packages and independent assets. Follow the
[motion handoff](../../../contracts/motion.md). Distinguish storyboards,
editable timelines and encoded videos. Report unresolved rights, font,
audio and playback checks before treating a file as ready.

## Route content review

For editorial or publication-readiness review, resolve
`.agents/skills/bloo-content-reviewer/SKILL.md`. Pass the exact revision,
editorial evidence, applicable brand decisions and available exports.
Record the reviewer's findings and readiness result. Route corrections
back to the responsible stage. Report unavailable checks or providers.

## 5. Review and deliver

Check every brief against the request, route, brand status and actual
capabilities. For produced or supplied material use the applicable
[review checks](references/review.md). Return issues to their owning stage
and recheck changed outputs. Keep brief checks separate from artifact review.

For files, revisions or saved jobs follow [delivery](references/delivery.md).
Otherwise keep the brief inline. Return the requested result first, then
summarize progress, review limits, actual files and the next action if
blocked. Keep planned filenames distinct from generated files. Never
publish or send without explicit authorization.
