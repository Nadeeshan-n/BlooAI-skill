# Studio regression

The prior report records Chrome and Edge headless failures. Phase 11 produced no rendered DOM, screenshot, console trace or export from either page. JSON checks and SVG parsing remain separate from browser results.

1. From the repository root in PowerShell run `python -m http.server 48732 --bind 127.0.0.1`. Open `http://127.0.0.1:48732/templates/art-director/index.html` and `http://127.0.0.1:48732/templates/art-director/motion.html` in a functioning modern browser. Enable Preserve log in Network and Console before reload. Capture both first renders, document status, console exceptions and failed requests.
2. Load the educational, model release and comparison templates. Select cards by ID. Change a headline, size and layout control. Capture before and after and check only the selected card changes.
3. Import one generated SVG, duplicate the selected layer, then reorder, hide and transform it. Verify the original layer and locked text retain their values. Exercise an invalid reference without modifying source files.
4. Save to a new JSON file. Load that file in a fresh page and compare card selection, IDs, copy, layer order, visibility and transforms.
5. Export SVG and PNG for the selected card at 1080 × 1350. Parse SVG width, height and viewBox. Read PNG intrinsic pixel dimensions and inspect clipping and font fallback on both.
6. In Motion Studies choose Agent Feedback, scrub before and after frame 120, play with sound, and compare captions, cues and transitions. Save and reapply timeline JSON before replay.
7. Record WebM, verify the downloaded codec, approximate duration, playable frames and intended audio. Allow rights-cleared inputs only. Save actual artifacts and logs in a new evidence folder.

| Case | Status | Observation |
| --- | --- | --- |
| S01 | BLOCKED | Prior headless Chrome/Edge probes failed before producing a rendered page. No usable browser observation was obtained for Phase 11. |
| S02 | BLOCKED | Prior headless Chrome/Edge probes failed before producing a rendered page. No usable browser observation was obtained for Phase 11. |
| S03 | BLOCKED | Prior headless Chrome/Edge probes failed before producing a rendered page. No usable browser observation was obtained for Phase 11. |
| S04 | BLOCKED | Prior headless Chrome/Edge probes failed before producing a rendered page. No usable browser observation was obtained for Phase 11. |
| S05 | BLOCKED | Prior headless Chrome/Edge probes failed before producing a rendered page. No usable browser observation was obtained for Phase 11. |
| S06 | BLOCKED | Prior headless Chrome/Edge probes failed before producing a rendered page. No usable browser observation was obtained for Phase 11. |
| S07 | BLOCKED | Prior headless Chrome/Edge probes failed before producing a rendered page. No usable browser observation was obtained for Phase 11. |

## Phase 11.1 import attempt

**BLOCKED** S03. Chrome was launched with a fresh scratch profile. Its GPU process repeatedly exited with code -1073741790 before navigation, followed by a DevTools WebSocket error. No studio import or layer behavior was observed. Once a browser can load the studio, exercise manual import with the planning-network SVG and the branching-plan SVG on the Agents planning card. The importer takes individual SVG files rather than OBJ files.
