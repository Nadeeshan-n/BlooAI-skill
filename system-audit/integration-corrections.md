# Phase 10.1 integration corrections

- **PASS** Updated the README, architecture, roadmap wording and foundation checks to reflect active installation and manual backup recovery. The workflow files had no obsolete staged-selection references.
- **FAIL** The installed master still instructs staged fallback for brand, research, editorial, art direction, 2D, 3D, post and motion. Content review already resolves the active path.
- **PASS** Prepared and checked [the unified patch](../proposed-changes/active-skill-resolution.patch) with `git apply --check`. It removes those eight fallbacks and makes missing or inaccessible active skills unavailable. Dependent stages are blocked.
- **BLOCKED** Applying the correction in this session because `.agents/` is read-only. The active master is unchanged.

After reviewing the patch, run from a normal PowerShell session with write access to the active master. The include filter limits writes to its single file. Reverse-check confirms the patch state after applying.

```powershell
$repo = 'D:\AI Companay\skill\ProjectsBloo-Content-Engine'
$patch = Join-Path $repo 'proposed-changes\active-skill-resolution.patch'
$target = '.agents/skills/bloo-content-engine/SKILL.md'
git -C $repo apply --stat $patch
git -C $repo apply --check "--include=$target" $patch
if ($LASTEXITCODE -ne 0) { throw 'Patch check failed' }
git -C $repo apply "--include=$target" $patch
if ($LASTEXITCODE -ne 0) { throw 'Patch application failed' }
git -C $repo apply --reverse --check "--include=$target" $patch
if ($LASTEXITCODE -ne 0) { throw 'Applied patch verification failed' }
git -C $repo diff -- $target
```

