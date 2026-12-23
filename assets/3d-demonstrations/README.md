# Individual 3D demonstrations

Each link opens a standalone transparent SVG projected from a separate mesh.
The neighboring OBJ contains editable geometry. Import the OBJ into a 3D
application and use the manifest for material and camera references.

| Package | Production vectors |
| --- | --- |
| AI agents | [Branching plan](agents/branching-plan-v01.svg), [tool coupler](agents/tool-coupler-v01.svg), [return loop](agents/return-loop-v01.svg) |
| AI video | [Frame gate](video/frame-gate-v01.svg), [timeline steps](video/timeline-steps-v01.svg), [morph ribbon](video/morph-ribbon-v01.svg) |
| AI hardware | [Processor die](hardware/processor-die-v01.svg), [compute stack](hardware/compute-stack-v01.svg), [parallel backplane](hardware/parallel-backplane-v01.svg) |

See the [manifest](manifest.json) for individual source paths and purposes.
Copy generate.mjs into a fresh directory and run `node generate.mjs`
to reproduce the SVG and OBJ files. Existing files are protected from
overwrite. The generator uses a fixed geometry catalog with no random seed.

Open the [existing studio](../../templates/art-director/index.html) and
choose a procedural object under Graphic. Spin, tilt and distance change
the projection, and studio JSON retains the selection and camera settings.
The nine objects use fixed illustrative lighting and material colors.
Other material controls still belong to the older stack preview.
Import the exported SVG as a separate flat layer when independent
positioning or duplication is needed. This studio does not load OBJ.
The SVG and OBJ outputs use lightweight illustrative geometry. They have
no UV, PBR or texture requirements. PNG, shadow passes and GLB are pending.
