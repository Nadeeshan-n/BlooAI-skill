# Bloo Content Engine

Work in this repository on Bloo, an AI-focused media brand. Keep the work
within the requested phase. The [roadmap](ROADMAP.md) describes future work
and the [architecture](ARCHITECTURE.md) distinguishes proposals from working
capabilities. Do not start later phases just because they appear there.

## Before changing anything

1. Read the [project overview](README.md) and inspect the relevant files and Git status. Preserve unrelated changes.
2. For content, design or skill work, read the [brand record](brand/README.md) and [open decisions](brand/open-decisions.md).
3. Identify the requested deliverable, the information needed to produce it and how to check it. Ask only for missing information that materially affects the requested work.

## Maintain the brand

- Keep confirmed brand values in the brand record. Reference them from skills, workflows and tests instead of maintaining separate copies.
- A concept, example, generated asset or one-off user preference does not establish a brand rule. Keep proposals clearly labeled. Require an explicit brand decision before recording one as confirmed.
- When a decision changes, record the source and date, update any dependent templates or checks, and remove or revise the corresponding open entry.

## Develop the system

- Keep skills repository-local under `.agents/skills/<skill-name>/SKILL.md`. Give each a distinct task, clear selection boundaries, required inputs, outputs and a way to handle missing evidence.
- Keep reusable sequences in `workflows/`, shared handoff definitions in `contracts/`, and cross-skill resources in `assets/` and `templates/`. Read only what the task needs.
- Check that a skill exists before relying on it. Report planned or skipped steps honestly. A proposed workflow does not run by itself.
- Keep production drafts and exports separate from reusable sources. Exclude credentials and private source material from version control. Do not publish or send content without explicit authorization.

## Review the result

- For news, distinguish source claims, independently checked facts and interpretation. Retain source links, relevant dates and limitations. Flag missing or conflicting evidence before presenting a claim as verified.
- For visuals, check the actual output against the brief and confirmed decisions. Say when a preview could not be inspected.
- Run the relevant [checks](tests/README.md). Update affected documentation and examples in the same change. Report what changed, what was checked, what remains open and any checks you could not perform.
