# Phase 11 readiness

Phase 11 static preparation can begin. Use the corrected active master before measuring the active-only regression. Browser and native runtime verification remain open.

| Check | Result | Evidence |
| --- | --- | --- |
| Skill metadata and file discovery | PASS | Ten active files. Required fields match folder names and local name and description constraints. |
| Instruction-based routing | PASS | All nine named targets resolve. The installed master’s active-only policy separately fails pending application of the patch. |
| Local Markdown file paths | PASS | 219 tracked source link occurrences resolved. Heading anchors were outside this check. The recovered historical overview separately has one known missing report target. |
| JSON and SVG | PASS | Eight tracked JSON files parsed. Twenty-three tracked SVG files parsed as XML. This is syntax validation. |
| JavaScript syntax | PASS | Three JS files, two MJS files and the index page inline script passed node --check. |
| Generator reproduction | PASS | Scratch runs generated ten 2D and eighteen 3D files. All matched checked-in bytes. |
| Brand integrity | PASS | No differences under brand/ against 1810d62. |
| Native discovery in this session | BLOCKED | The exposed skill catalog did not list the ten Bloo skills. A complete native project picker was not available here. The npm Codex wrapper also failed due to its missing Windows binary package. |
| Explicit invocation and implicit activation | NOT RUN | Require separate fresh project-root sessions and selected-skill evidence. |
| Runtime specialist dispatch | NOT RUN | Static routes and instruction reads establish neither a separate worker nor its execution. |

## Phase 11 cases

1. Open the Bloo root in Codex and start a fresh project thread. Open the skill picker and search for each folder name under .agents/skills/. Record ten picker entries or list the missing names. For any available CLI, launch it after changing to the repository root and inspect the skill menu there.
2. In a fresh thread per skill, select its native picker entry and provide a brief within its documented scope. Record evidence of the selected skill and its observable output. Keep direct file reads separate.
3. In fresh threads without skill names or paths, request a five-slide educational carousel about AI prompts and a review of a draft that uses an unapproved logo. Record the selected skills and distinguish automatic activation from a coordinator reading specialist instructions.
4. Run the news, educational, comparison, carousel, short-video and graphic-only workflows with controlled fixtures. Save stage evidence, handoff IDs, output status and blocked dependencies. Use original copy in the graphic-only case and verify it survives unchanged.
5. In a disposable checkout outside managed protected directories, omit one active specialist while retaining its backup. Expect unavailable, no backup use and only dependent stages blocked. Repeat for missing sources, missing assets and unapproved brand decisions. An unrelated factorial request should invoke no Bloo workflow.
6. For any claimed runtime dispatch, capture the actual run event and returned result. Record instruction-based routing separately. No dispatcher is required for these tests.

