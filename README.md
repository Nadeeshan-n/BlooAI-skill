# Bloo Content Engine

Bloo Content Engine is a repository of instructions and shared references
for producing AI media with Codex. The goal is to take a story idea through
research, writing, design and review while preserving the evidence behind
each claim and the decisions behind each design.

The coordinator routes six content workflows. Its first specialist,
`bloo-brand-system`, applies the shared brand record to briefs, assets
and reviews. Both are instruction-based and need no added runtime packages.
The AI news researcher provides discovery, verification and a
[research handoff](contracts/research.md). The writer creates [editorial packages](contracts/editorial.md). Design specialists are planned.

## Start in Codex

From the project root, use either prompt while the skills are staged.

> Follow pending/skills/bloo-content-engine/SKILL.md. Plan a five-slide
> educational carousel for students about AI prompts. Use the brand
> specialist for guidance and report any missing capabilities.

> Follow pending/skills/bloo-brand-system/SKILL.md. Check a graphic that
> claims Arial is Bloo's primary typeface and requires a final logo.
> Give the available correction and identify any unresolved checks.

### Local installation

Codex discovers repository skills under `.agents/skills/`. Staged folders
under `pending/skills/` work by explicit file reference. To move the staged skills from
the project root, use a PowerShell session with write access to the
discovery directory. The following leaves existing destinations untouched.

```powershell
$root = (Get-Location).Path
$destination = Join-Path $root '.agents/skills'
[void][System.IO.Directory]::CreateDirectory($destination)
foreach ($name in 'bloo-content-engine','bloo-brand-system','bloo-ai-news-researcher','bloo-content-writer') {
    $source = Join-Path $root "pending/skills/$name"
    $installed = Join-Path $destination $name
    if (Test-Path -LiteralPath $installed) {
        Write-Warning "Already present, check for duplicate versions of $name"
        continue
    }
    if (!(Test-Path -LiteralPath "$source/SKILL.md")) { throw "Missing $source/SKILL.md" }
    Move-Item -LiteralPath $source -Destination $installed -ErrorAction Stop
    Get-Item -LiteralPath "$installed/SKILL.md"
}
```

After placement, repeat the prompts by name using `$bloo-content-engine`
and `$bloo-brand-system`. Check implicit selection independently using the
[acceptance tests](tests/README.md). Direct use does not prove discovery.

## Project map

The staged motion designer provides editable timelines and a browser export
path. See [Bloo Motion Studies](templates/art-director/motion.md).

The staged post designer extends the existing studio. See the
[post design demos and export guide](templates/art-director/post-design.md).

The staged 3D specialist provides individual editorial objects. See the
[3D demonstrations and studio guide](assets/3d-demonstrations/README.md)
and [evaluation record](tests/bloo-3d-graphics.md).

The staged 2D specialist produces individual files. See the
[demonstration assets and studio instructions](assets/2d-demonstrations/README.md)
and the [evaluation record](tests/bloo-2d-graphics.md).

Open the [Art Direction Studio guide](templates/art-director/README.md) for
the local editor, demo packages and configuration format. The art director
is staged under `pending/skills/bloo-art-director/` for use by direct path.

| Location | Purpose |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Working instructions for Codex across this repository |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Codex conventions, proposed skill boundaries and an example request |
| [ROADMAP.md](ROADMAP.md) | Development order and completion checks |
| [brand/](brand/README.md) | Confirmed identity and separate open decisions |
| `.agents/skills/` | Codex discovery location for the coordinator and brand specialist |
| [workflows/](workflows/README.md) | Reusable production steps and conditions for stopping |
| [contracts/](contracts/README.md) | Information passed between steps |
| [assets/](assets/README.md) | Shared graphic, type and media resources |
| [templates/](templates/README.md) | Editable layouts and production templates |
| [tests/](tests/README.md) | Acceptance cases and recorded test results |

Generated work belongs in the ignored `outputs/` directory when needed.
Keep reusable inputs separate. See the [brand handoff](contracts/brand.md)
for the review format, [research](brand/research.md) for the design rationale
and [roadmap](ROADMAP.md) for remaining work.
