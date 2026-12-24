# Project checks

## Foundation checks

These checks are manual and need no packages.

1. Confirm the Git root is this project and inspect `git status --short --branch`.
   Verify that local exports and environment files are ignored.
2. Follow the links in the [project map](../README.md#project-map). Check
   that all local links and headings resolve.
3. Compare the [brand record](../brand/README.md) with the owner's brief.
   Check every color code and typeface role. Verify that the brand record lists
   six approved wordmarks and six approved icons. Follow each link to its
   SVG in `assets/logos/`. Confirm that the mascot remains undecided in
   [open decisions](../brand/open-decisions.md).
4. Locate `bloo-content-engine` and `bloo-brand-system` under `.agents/skills/`
   and treat `pending/skills/` as an inactive recovery backup.
   Confirm the folder name matches the front matter, all relative links
   resolve and the six route guides are present.
5. Verify [project setup](../README.md#start-in-codex) and run the
   [coordinator cases](bloo-content-engine.md) and [brand cases](bloo-brand-system.md). Record direct use and
   automatic skill discovery separately.

## Research specialist

Run the [research evaluations](bloo-ai-news-researcher.md). See the
[methodology](ai-research-methodology.md) for sources and design rationale.

## Writer specialist

Use the [writer cases](bloo-content-writer.md) and [methodology](editorial-methodology.md).

## Specification checks

Use the [Agent Skills specification](https://agentskills.io/specification)
and [OpenAI skill guide](https://developers.openai.com/codex/skills/).
Check Markdown after YAML, the matching lowercase skill name with single
internal hyphens and up to 64 characters, a meaningful description of
1–1024 characters, short instructions and direct relative references.
With the official reference CLI available, run
`skills-ref validate .agents/skills/bloo-content-engine` and
`skills-ref validate .agents/skills/bloo-brand-system` after placement. The CLI is optional for running the coordinator.
## Demonstration asset references

From the repository root, run `python assets/sync-demo-manifests.py` to
check exact card IDs, duplicate identifiers, orphaned references and asset
paths. Use `python assets/sync-demo-manifests.py --write` to regenerate
unambiguous manifest card casing from the saved post demo packages.
The SVG and OBJ generators write geometry only. The video and hardware
manifest references belong to standalone demonstration scopes.
