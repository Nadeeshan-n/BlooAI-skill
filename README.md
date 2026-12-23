# Bloo Content Engine

Bloo Content Engine is a repository of instructions and shared references
for producing AI media with Codex. The goal is to take a story idea through
research, writing, design and review while preserving the evidence behind
each claim and the decisions behind each design.

The coordinator routes six content workflows. Its first specialist,
`bloo-brand-system`, applies the shared brand record to briefs, assets
and reviews. Both are instruction-based and need no added runtime packages.
The AI news researcher provides discovery, verification and a
[research handoff](contracts/research.md). The writer creates [editorial packages](contracts/editorial.md). See the project map for the design tools.

## Start in Codex

From the project root, use either prompt.

> $bloo-content-engine Plan a five-slide
> educational carousel for students about AI prompts. Use the brand
> specialist for guidance and report any missing capabilities.

> $bloo-brand-system Check a graphic that
> claims Arial is Bloo's primary typeface and requires a final logo.
> Give the available correction and identify any unresolved checks.

### Active skills and recovery

Use `.agents/skills/` for active Bloo skills. Report missing active skills
as unavailable. The inactive `pending/skills/` backup is for manual
recovery only. In a PowerShell session with permission to write to the
active directory, review the matching backup and copy only the missing
skill folder. Preserve the backup and verify the destination's `SKILL.md`.
Start a fresh Codex session and use the [acceptance tests](tests/README.md)
to check discovery and activation.

## Project map

The motion designer provides editable timelines and a browser export
path. See [Bloo Motion Studies](templates/art-director/motion.md).

The post designer extends the existing studio. See the
[post design demos and export guide](templates/art-director/post-design.md).

The 3D specialist provides individual editorial objects. See the
[3D demonstrations and studio guide](assets/3d-demonstrations/README.md)
and [evaluation record](tests/bloo-3d-graphics.md).

The 2D specialist produces individual files. See the
[demonstration assets and studio instructions](assets/2d-demonstrations/README.md)
and the [evaluation record](tests/bloo-2d-graphics.md).

Open the [Art Direction Studio guide](templates/art-director/README.md) for
the local editor, demo packages and configuration format. The art director
uses the active skill in `.agents/skills/bloo-art-director/`.

| Location | Purpose |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Working instructions for Codex across this repository |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Codex conventions, proposed skill boundaries and an example request |
| [ROADMAP.md](ROADMAP.md) | Development order and completion checks |
| [brand/](brand/README.md) | Confirmed identity and separate open decisions |
| `.agents/skills/` | Codex discovery location for the coordinator and nine specialists |
| [workflows/](workflows/README.md) | Reusable production steps and conditions for stopping |
| [contracts/](contracts/README.md) | Information passed between steps |
| [assets/](assets/README.md) | Shared graphic, type and media resources |
| [templates/](templates/README.md) | Editable layouts and production templates |
| [tests/](tests/README.md) | Acceptance cases and recorded test results |

Generated work belongs in the ignored `outputs/` directory when needed.
Keep reusable inputs separate. See the [brand handoff](contracts/brand.md)
for the review format, [research](brand/research.md) for the design rationale
and [roadmap](ROADMAP.md) for remaining work.
