# Bloo Art Direction Studio

For time-based editorial work, open [Bloo Motion Studies](motion.html).
The [motion guide](motion.md) documents editable timelines, sound and export.

Open [index.html](index.html) directly in a modern desktop browser. There
are no build steps, network requests or accounts. Choose one of three
fictional packages, select its image and open a control group. Save JSON
to preserve editable settings. Load restores the package and selected card.
Duplicate adds an editable variation. Export SVG downloads the current
composition. Export PNG rasterizes it at the specified width and height.

| Demo | Graphic construction | Content purpose |
| --- | --- | --- |
| Hardware | Perspective-projected three-layer mesh | Show separate modules on a shared assembly axis |
| Education | Editable SVG feedback construction | Show observation feeding the next plan |
| Video, two cards | Ordered frame diagram and separate dashed access boundary | Explain timing and invitation scope independently |

The mesh uses actual 3D coordinates, camera projection and face shading
through a compact software renderer. Exports contain projected SVG polygons.
Material presets are illustrative shading models. Exact font metrics and
PNG text depend on the browser and installed fonts. Outfit and DM Sans
fall back to system sans-serif when absent. The studio includes a text
label in place of an approved logo asset. Preview contrast and clipping
need a visual check. The layer system covers background, texture, hero
graphic, copy and metadata. Individual shape editing, drag handles, asset
import, physically based lighting and Blender export are future refinements.

## Demonstration manifest

The following SVG proofs were generated from the same renderer with stub
font measurements. Use the studio for final browser font layout.

| ID and proof | Proposed material and texture | Concept decision |
| --- | --- | --- |
| [HW-01](examples/HW-01.svg) | Ceramic shading, seeded dots | Spaced depth makes assembly readable. An outlined section view was considered for a flatter explanation. |
| [ED-01](examples/ED-01.svg) | Flat vector, seeded lines | A return path shows feedback. A linear checklist would hide the return relationship. |
| [VD-01](examples/VD-01.svg) | Flat vector, seeded lines | Three positions establish time through sequence. |
| [VD-02](examples/VD-02.svg) | Flat vector, seeded dots | A dashed boundary and invitation motif communicate limited access. |

All are original prototype constructions generated in index.html. The mesh
offers ceramic, alloy and resin presets for exploration. The comparisons
above concern these four samples only. Production approval is open.

## Configuration version 1

The saved JSON object contains integer `version` set to 1, a `packages`
array and integer selectors `p` and `c`. Each package has string `id`,
string `name` and a `cards` array. Card IDs map to editorial image IDs.
Preserve original IDs for production handoff and use variant IDs for
exploration. Every card includes the fields listed below. The controls
declare exact value ranges and enumerations used on import.

| Group | Properties |
| --- | --- |
| Dimensions and layout | w, h, layout, alignment, margin, spacing |
| Copy and type | headline, subhead, body, label, number, meta, size, weight, leading, tracking, bodySize |
| Palette and graphic | ink, paper, accent, art, artOn, x, y, scale, angle, opacity |
| Texture | texture, seed, grain, textureScale, textureAngle, blend |
| Mesh | spin, tilt, distance, light, intensity, material, roughness, metalness, alpha, shadow |

Keep the JSON and this renderer version together for deterministic SVG
construction. Store final image files separately and link their paths from
the [art direction handoff](../../contracts/art-direction.md).
