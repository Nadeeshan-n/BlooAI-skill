# Production standards

Use distinct silhouettes and geometry for distinct ideas. Align and group
related components. Use contrast and consistent strokes to keep paths legible.
Compare construction, composition and metaphor with relevant prior work.
Change the mechanism for a meaningful variant. State the scope of comparison.

- SVG: use one named asset per root, a tight viewBox, editable paths or groups,
  and no unintended backdrop, clipping or hidden objects. Keep references local
  and IDs namespaced. Omit scripts, event handlers and remote resources.
  Check XML, bounds, rendering, contrast and legibility at intended size.
- PNG: preserve alpha for isolated elements. Check actual transparent pixels
  and composite on light and dark backgrounds for matte fringes. Default to
  2048 pixels on the longest side for substantial graphics if unspecified.
  Export opaque full-bleed textures only when intended.
- Texture: export independently. Record seed, density, scale, rotation,
  opacity, color and generator version. Verify repeated edges before labeling
  a texture seamless. Record exposure limits rather than assuming legibility.
- Motion handoff: keep pivots, editable groups, bounds and variant alignment
  explicit. Separate texture from geometry unless the surface is inseparable.
- Data: require source values and units before plotting. Use appropriate scales
  and a text equivalent. Keep verified proportions and qualifiers intact.

Use content-specific geometry within Bloo's approved palette. Treat emerging
texture and illustration styles as proposals. Do not promote a test asset
to the approved shared library.
