# Failure analysis

## Release-blocking integration issue

**X01 FAIL.** Six asset manifest records share the post package content ID `demo-agents` but reference uppercase `AGENTS-01` through `AGENTS-03`. The corresponding cards use lowercase `agents-01` through `agents-03`. Exact joins fail. This is a manifest-to-card compatibility failure. The browser impact was not observed. See [exact unresolved references](evidence/unresolved-image-ids.json).

Confirm the canonical image ID policy, then align the six existing manifest references with the card IDs while retaining asset IDs. Inspect other consumers before changing the references. If historic IDs must remain accepted, use an explicit alias at the import boundary and verify collisions. Re-run X01 and browser import and save/load after correction.

## Missing observations

The native picker and fresh-session activation runs and all seven browser cases remain blocked. Keep the browser and native gaps distinct from source defects. Separate worker dispatch was not attempted because the project provides instructions and handoffs without a dispatcher. The active-only policy passed a static check and a disposable guided scenario. It has yet to pass a native runtime negative control.

The first static harness pass exposed a Windows default-decoding issue and counted only 3D SVG exports although the contract stores OBJ paths under editableSource. Corrected the harness to read UTF-8 and validate the documented source field independently. The planned byte and format checks still apply. The clean run is the reported result.

## Phase 11.1 correction

**X01 PASS on rerun.** The original failure and its six unresolved mappings remain above and in the original evidence file. The authoritative image IDs are `agents-01`, `agents-02` and `agents-03` in `templates/art-director/demo-agents.json`. The built-in post catalog agrees. Both geometry generators emit only asset files. The new manifest regeneration source derives card casing from the saved post catalog and updated the six manifest values. Its check also rejects orphaned content and card IDs, duplicate IDs in scope, and missing files.

All six joins now resolve exactly. Thirteen existing references in the standalone video and hardware scopes were validated separately and retained. Regenerating both manifests from baseline metadata in scratch reproduced the corrected bytes. See [Phase 11.1 evidence](evidence/phase-11-1.json).
