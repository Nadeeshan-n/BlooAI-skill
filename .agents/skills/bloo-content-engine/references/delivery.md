# Organize one job

Use this when saving, resuming or handing off files. For a short inline plan,
return the brief directly and create nothing. Honor an explicit destination
and any read-only instruction.

## Choose a location

1. Resolve the project root from the skill directory. Default to
   `outputs/<job-id>/`. Use a short, non-sensitive lowercase slug with
   letters, digits and single hyphens. Reject path components, absolute IDs
   and traversal. Verify the resolved job folder stays under the intended
   parent, including through links.
2. Check existing jobs. Resume a matching ID only when asked to continue
   that job. For a different job with the same slug use a free suffix such
   as `-02`. Keep a stable job ID through related formats and revisions.
3. Inspect the existing brief and files on resume. Preserve prior work.
   Choose the next unused revision, such as `brief-v02.md`. Never overwrite
   an unrelated file. Create only the folders needed for actual artifacts.

## Name the files

| Material available | Suggested path inside the job |
| --- | --- |
| Saved handoff and inventory | `brief-v01.md` |
| Research with claim IDs and source links | `evidence/claims-v01.md` |
| Editable copy or storyboard | `drafts/video-script-v01.md` |
| Slide or frame for inspection | `previews/slide-01-v01.png` |
| Rendered deliverable | `exports/short-v01.mp4` |
| Findings tied to artifact revisions | `review/findings-v01.md` |

Use format-specific names for multiple deliverables. Number ordered items
with leading zeros. Store only authorized material. Keep private inputs
out of version control and shared asset folders.

## Verify the handoff

Use the latest brief as the inventory. For each actual file record its
relative path, role, revision and review state. Keep proposed files in
the plan, separate from this inventory. Confirm every reported path exists,
is readable and nonempty. Check ordering, count, dimensions or runtime as
applicable. Record inspection limits and any partial write failure.
If saving fails, preserve successful files and return the missing brief
inline. Report what was actually saved and where.
