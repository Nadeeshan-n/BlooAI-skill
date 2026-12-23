# Brand handoff

Extend the [existing brief](README.md) in place. Use this exchange from
any Bloo workflow. For a direct question return only relevant fields.
No new job, registry service or separate file is required.

## Request to bloo-brand-system

| Brief field | Supply when relevant |
| --- | --- |
| Job | Existing ID, revision and whether guidance, asset selection or review is needed |
| Objective and deliverable | Reader, intent, channel, language, format and scope of checks |
| Inputs | Text, source values, target size, preview, asset paths and versions, linked claim IDs |
| Decisions | Locked material, requirements, job exceptions and unresolved questions |

An absent input is a gap only if the requested check depends on it.
For example, a text-only voice review needs no logo. The caller can
request several checks in one pass.

## Response to the caller

| Brief field | Return |
| --- | --- |
| Job | Same ID, revision, scope and artifact identifiers |
| Decisions | Item, decision status, source file and section, approved value or proposal and its scope |
| Inputs and inventory | Selected asset paths, versions and permitted uses, or a precise missing resource. List no hypothetical file as available. |
| Review | One row per relevant finding using the table below. Include the overall result and evidence limits. |
| Progress | Actual provider, method of access, shared stage state and downstream stages affected |
| Next step | Correction or missing input, responsible stage and what must be rechecked |

| Location or item | Evidence and source | Result | Correction or next check |
| --- | --- | --- | --- |
| Example, slide 2 heading | Declared special family differs from the approved typography role | Needs revision | Restore the recorded family or document a one-off exception, then check the export |

## How to interpret results

Use the four decision labels in the [brand record](../brand/README.md)
for the **authority of a choice**. Use the results below for **what was
checked**. Keep both separate from the [stage state](README.md).

- **Consistent** — The inspected evidence meets the applicable recorded
  decision or explicit job constraint. State the scope.
- **Needs revision** — An observed mismatch, unsupported claim of approval
  or concrete usability problem needs correction. State the basis.
- **Uninspected** — A required rule, source, asset or preview is missing
  or inconclusive. Record exactly what is needed.
- **Out of scope** — The check does not apply to this deliverable. Usually omit it.

Overall, retain every finding. If any applicable check is Uninspected,
report **Blocked** for the affected conclusion and list known revisions.
Otherwise report **Needs revision** for any mismatch, or **Consistent within
scope** only when at least one applicable check passed and all applicable
checks were completed. With no applicable checks, report **Out of scope**.
A completed review may expose a blocked production step. Never grant owner
approval, independent verification or publishing permission.
