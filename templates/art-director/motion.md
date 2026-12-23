# Bloo Motion Studies

Open [motion.html](motion.html) from the existing studio folder. Select a
study, edit the timeline JSON and apply it. Use Play with sound to preview,
the slider to inspect frames and Save JSON to keep the editable project.
The browser recorder exports WebM with a synthesized tap mixed into a
separate audio stream. Download tap WAV keeps the independent effect.
Use a foreground tab when recording. Actual duration and cadence depend
on the browser. Review the file and transcode with an available tool when
MP4 is required.

| Project | Editable configuration | Treatment |
| --- | --- | --- |
| AI agents | [agent-feedback.json](motion-examples/agent-feedback.json) | Progress arc and projected 3D assembly |
| Technology desk | [tech-desk.json](motion-examples/tech-desk.json) | Authorized local photograph or footage with quiet title overlay |
| Model comparison | [model-comparison.json](motion-examples/model-comparison.json) | Two hypothetical tasks with fixed scales and no universal ranking |

Media stays local. The desk demo requires the user to attach cleared media.
Retain its original file and license record alongside the JSON. Browser
preview footage is muted and loops. The demo supports one local media file
per session. Playback and recording must be verified on the target browser.

The demo defaults to 1080 × 1920 and targets 30 fps. The palette matches
the recorded brand colors. Outfit, Space Grotesk and DM Sans depend on
local availability. Font fallback is disclosed. No logo file is supplied.
The visual and sonic treatments are proposals.

| Audio asset | Provenance | Format and use |
| --- | --- | --- |
| bloo-precision-tap | Original procedural tone generated locally | Mono 48 kHz PCM WAV, 120 ms. Used once per scene at the configured cue frame. Peak sample magnitude below 0.18. |

The renderer keeps source scenes and independent effect generation editable.
It does not supply MP4, narration, music tracks, finished subtitles, a
Remotion project or pre-rendered videos. For broader production use the
[motion handoff](../../contracts/motion.md) and available render tooling.
