# Individual 2D asset manifest

## 3D extension

Reuse the entry and exports array. Add classification, editableSource,
geometry and parameters, material, texturePaths, lighting, camera, shadow,
renderer and color management when known. Use separate export paths for
each view. A separately reusable component or variant gets its own entry
and keeps the parent relationship. An editable source supplements the
primary isolated PNG or SVG.

Extend the [art direction handoff](art-direction.md). Save generated job
assets within the job's output directory. Store shareable examples separately
from approved reusable assets. Use one entry per asset variant and an exports
array when the same asset has SVG and PNG versions.

| Group | Fields |
| --- | --- |
| Identity | asset ID, content ID, creative project ID, image IDs, name, category, variant of |
| Intent | purpose, concept, related image objective, compatibility and originality scope |
| Files | relative path, format, dimensions, transparency, palette |
| Editability | editable properties, construction method, generator version, parameters, seed |
| Provenance | origin, source, rights or license |
| Checks | per-file technical findings, preview inspection and review status |

Use null for inapplicable information. Circle, line or path parts of one
semantic object can share a file. A standalone texture or alternate geometry
gets its own file. Link the actual files in the coordinator inventory.
