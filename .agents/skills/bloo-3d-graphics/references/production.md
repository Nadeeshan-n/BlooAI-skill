# 3D production guidance

Choose a semantic construction first. Use branching for alternatives, a
keyed connection for compatibility, repeated positions for time and aligned
exploded layers for assembly. Compare form, silhouette, topology and intended
meaning against available Bloo history. Camera, scale and palette changes
alone are variations. Report the originality scope.

| Pipeline | Use and checks |
| --- | --- |
| Blender | Detect executable or configured Windows path and version. Use an isolated scene with editable geometry, film transparency and matched lights. Preserve BLEND when supported. |
| Three.js | Check installed renderer and exporter before promising GLB. Use object-local geometry, meaningful origin, material and light controls, and test reload. |
| Image generation | Request one isolated object per generation. Validate alpha and edges. Record available settings and classify as generated 3D-style raster. |
| Projected SVG | Use lightweight geometric forms. Keep native source separately when available. Check vector bounds and avoid scripts or external dependencies. |

Prefer transparent PNG for realistic surfaces. Start at 2048 pixels longest
side when unspecified. Fit the object with useful padding. Check real alpha
and composite on approved light and dark backgrounds. Separate optional
shadow and reusable maps. Record map color space and any documented packed
channels. Preserve object-only export even if a shadow is requested.

Use orthographic views for dimensional comparisons and moderate perspective
for depth. Record field of view or scale, pose, target and output size.
Use soft key and fill for broad forms, rim light for separation, and
controlled reflections for glass or metal. Record light color and energy,
exposure and tone mapping. Check transparent surfaces on the actual target
background. Ceramic, resin, metal, paper and polymer are proposed treatments.
For physically based materials record applicable roughness, metalness,
transmission, IOR, thickness and texture paths. For motion document pivot,
units, topology and reusable components.

References for production decisions include the [Blender film settings](https://docs.blender.org/manual/en/latest/render/cycles/render_settings/film.html),
[Three.js materials](https://threejs.org/docs/#api/en/materials/MeshStandardMaterial),
[Khronos glTF](https://www.khronos.org/gltf/) and [Agent Skills specification](https://agentskills.io/specification).
The demo uses original mesh construction and a software projection inspired
by standard procedural modeling and depth ordering. It imports no external
geometry, render engine, library code or texture dependencies.
