# 2D graphics evaluation

| Case | Expected | Result |
| --- | --- | --- |
| 1. Geometric SVG | One editable object in one file | Generated, structure checked |
| 2. Five separate assets | Five paths for five purposes | Ten paths checked |
| 3. Three variants | Separate geometry and files | Proposed |
| 4. Transparent PNG | Real alpha | Pending |
| 5. Overlay | Separate texture file | Generated |
| 6. Seamless texture | Repetition without edge seam | Proposed |
| 7. Editorial illustration | Subject-specific metaphor | Demo source reviewed |
| 8. Technical illustration | Meaningful connections or layers | Demo source reviewed |
| 9. Verified chart | Original values, units and scales | Proposed |
| 10. Parameters | Seed and density affect texture | Generator supplied |
| 11. Determinism | Same seed matches, altered seed changes | Passed in JavaScript |
| 12. Studio import | One file produces one layer | Browser verification pending |
| 13. Manipulation | Transform and reorder one layer independently | Browser verification pending |
| 14. Multi-image | Stable image associations and distinct assets | Demo manifest supplied |
| 15. Originality | Different constructions across topics | Source comparison only |
| 16. Brand | Use project palette, keep styles provisional | Source checked |
| 17. SVG safety | Valid root, viewBox, no active or external content | Root and markup scan passed, XML parser pending |
| 18. Transparency | No full-canvas backing geometry | Source checked, raster inspection pending |
| 19. Missing generator | Use available vector tools or report gap | Vector fallback exercised |
| 20. Master routing | One specialist handoff with per-asset checks | Instructions written, live test pending |

The JavaScript check operated on generated artifact contents before applying
the patch. Local shell setup failed, so independent on-disk validation,
visual inspection and bundled skill validation were unavailable.
