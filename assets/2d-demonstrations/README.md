# Independent 2D demonstrations

| Package | Separate assets |
| --- | --- |
| Agents | [Planning network](agents/planning-network-v01.svg), [tool coupler](agents/tool-coupler-v01.svg), [feedback loop](agents/feedback-loop-v01.svg) |
| Video | [Keyframe window](video/keyframe-window-v01.svg), [time easing](video/time-easing-v01.svg), [shape morph](video/shape-morph-v01.svg) |
| Hardware | [Processor die](hardware/processor-die-v01.svg), [architecture layers](hardware/architecture-layers-v01.svg), [parallel bus](hardware/parallel-bus-v01.svg), [contact grain](hardware/contact-grain-v01.svg) |

These are hypothetical editorial graphics. Each file has a transparent
background. Contact grain is a seeded overlay with no seamlessness claim.
The [manifest](manifest.json) records purposes and provenance.

Run `node generate.mjs` from a fresh output copy containing only the
generator. It produces the SVGs with exclusive writes and refuses to overwrite.
Edit the authored geometry or the texture seed and count to explore variants.

Open the [studio](../../templates/art-director/index.html), expand Imported
assets and select a file. Controls update a layer independently. Save JSON
to preserve layer order and embedded sources. The importer accepts PNG and
a restricted SVG geometry subset. Recolor through the editable SVG source.
The transparency preview toggle also omits the background fill from export.
For an isolated PNG, hide the built-in art and texture, clear the text and
keep only the target layer visible before exporting. Production PNG files
are not included in this demo set.
