# Editorial package

Extend the [job brief](README.md) and consume the [research handoff](research.md).
Use the fields below in Markdown or a structured object. Keep the same IDs
through revisions unless the editorial unit changes identity.

| Section | Fields |
| --- | --- |
| Identity | Job ID, revision, content ID, research ID or explicit evidence gap |
| Scope | Content type, platform, language, target audience, objective, primary angle, main headline |
| Format | Selected post format, segmentation rationale, total image count, ordered images array |
| Caption | One main Facebook caption for the package and optional relevant hashtags |
| Evidence | Source references, claim-to-source mappings and per-placement claim IDs |
| Handoff | Editorial warnings, missing information, visual continuity and review status |

## Image object

Each array entry has `image_id`, `image_number`, `content_id`,
`editorial_role`, `communication_objective`, `headline`, optional
`eyebrow` and `subheadline`, `supporting_text`, `facts_or_data`,
`claim_ids`, `source_refs`, `visual_approach`, `text_density`
(low, medium or high), `accessibility_description`, `previous` and
`next` (relationship or none). Record image and caption language variants
where requested. Use an empty array for copy-only work. Adapt legacy
single-image briefs to one image object while retaining their copy and IDs.

Map each material phrase to its placement and research claim ID. Resolve
source IDs to the original links or locators. Mark data gaps, unsupported
claims excluded, evidence refresh needs and copy or layout limitations.
Use draft, blocked, needs revision or copy checked as editorial review
states separate from job Progress. Copy checked carries no layout or
publication clearance.

## Downstream assembly

Pass the complete package to an available art director and the matching
image object plus shared constraints to each available design provider.
Match any real assets to image IDs and revisions. Validate count, caption
agreement, terminology, claim scope and consistency. Record missing
assets as pending. One Facebook multi-image package has one content ID and
one main caption. Keep visual briefs and actual generated images distinct.
