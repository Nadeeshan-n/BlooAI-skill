# Post design in the existing studio

Open index.html in a local desktop browser. The Package control includes
three fictional post projects. Each is also available as a loadable JSON file.

| Project | Editable config | Images and source |
| --- | --- | --- |
| Atlas Preview | [demo-release.json](demo-release.json) | One card using the studio's procedural compute stack. [Standalone source asset](../../assets/3d-demonstrations/hardware/compute-stack-v01.svg). |
| AI agents | [demo-agents.json](demo-agents.json) | Three distinct cards with planning mesh, coupler mesh and a feedback diagram. [Planning source](../../assets/3d-demonstrations/agents/branching-plan-v01.svg), [coupler source](../../assets/3d-demonstrations/agents/tool-coupler-v01.svg), [standalone feedback SVG](../../assets/2d-demonstrations/agents/feedback-loop-v01.svg). |
| AI comparison | [demo-comparison.json](demo-comparison.json) | Two isolated bar-chart cards, illustrative values only. Both use a common zero-to-100 scale. |

Use Imported assets for independently movable SVG or PNG elements, textures
and shadows. Use Post proof and export for size presets, a 360 px mobile
proof, the guide overlay, the shared caption and package PNG export.
Keep the JSON, independently generated assets and per-image exports together.
Guides remain in the interface. Browser download settings can require
permission for multiple files. Individual PNG and SVG controls remain available.

Adjust layout, margins and hero position after changing aspect ratio.
Font files are not bundled. Check actual browser font fallback and Sinhala
glyphs before publication. The imported-asset layer editor and copy controls
are available. Fully independent type boxes, arbitrary masks, locks and
undo are pending. Mixed-media SVG embeds imported rasters as images.

See the [handoff](../../contracts/post-design.md) and
[evaluation](../../tests/bloo-post-designer.md).
