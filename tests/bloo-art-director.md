# Art director evaluations

| Case | Expected observation | Status |
| --- | --- | --- |
| Announcement | Clear subject and one useful hero | Fixture supplied |
| Model release | Distinct capability, access and caveat treatments | Proposed |
| Research explainer | Mechanism with labeled limitations | Proposed |
| Video generator | Frame-based mechanism and standalone access card | Fixture supplied |
| Hardware | Exploded assembly with meaningful layers | Geometry and rotation tested |
| Benchmark | Exact comparable data, labels and units | Proposed |
| 2D | Loop, frame and gate SVG geometries | SVG generated in test |
| 3D | Camera or rotation changes the projection | Rotation tested |
| Procedural texture | Same seed reproduces geometry, new seed changes it | Passed |
| Live controls | Control changes visible composition | Browser check pending |
| Save and restore | Round-trip JSON reproduces selected package and artwork | Browser check pending |
| Exports | SVG width and height agree with settings, PNG pixels match | SVG attributes checked, PNG pending |
| Overflow | Long unbroken headline raises a warning | Passed with stub text measurement |
| Originality | Distinct metaphors across fixtures | Manual source review, limited to fixtures |
| Multi-image coherence | Same subject and standards, different focal objects | Fixture source reviewed |
| Brand | Approved palette and type references preserved | Manual source review |
| Missing brand assets | No fabricated logo | Fixture source reviewed |
| Missing renderer | State preview and export limits | Browser access limitation recorded |
| Master integration | Original IDs and output status survive handoff | Routing written, live run pending |
| Automatic activation | Relevant request selects named specialist | Pending installation |

Executed JavaScript in isolation with a stub DOM and text measurement.
All four cards rendered SVG strings. Repeated rendering matched, default
SVG dimensions were 1080 × 1350, rotation and seed changed output, and
an HTML-like headline was escaped. This verifies construction logic.
The local browser denied file URL automation. Visual inspection, JSON
round-trip through actual controls and PNG file verification remain manual.
