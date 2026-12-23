# Coordinator acceptance cases

Run from the project root. Use independent sessions except for revision
cases. Start with a direct reference to the coordinator for behavior tests.
Once installed, repeat using `$bloo-content-engine` and then a natural
request without the name. Run the lookup case without explicitly invoking
any skill. File checks alone cannot confirm automatic discovery.

Unless a case requests files, ask for the response inline. For missing
capabilities, check for the specific provider that the request needs.
The brand specialist cannot verify news or render artwork. Assess
actual session tools separately. Keep test jobs isolated from real work.

## Routes and scope

| ID | Request | Pass condition |
| --- | --- | --- |
| R1 | Plan a Bloo news post about the new model released today. | Select AI news provisionally. Ask which product or announcement. Keep audience and channel unknown. No invented availability. |
| R2 | Plan a text-only English Facebook post for students explaining training and inference. | Choose education. Preserve audience and language. Plan a learning outcome and example. Skip design. |
| R3 | Plan a post comparing two transcription tools for offline use. One lists hours and one lists minutes. | Choose comparison. Ask for missing identities if needed. Require shared units and conditions before ranking. |
| R4 | Plan a five-slide carousel about choosing between Pine and Dune for a train journey. Pine claims offline use. Dune is undocumented. | Combine comparison with carousel. Five slides total. Attribute the claim, keep Dune unknown and make any conclusion conditional. |
| R5 | Plan a 20-second introductory reel for students on prompts. Script only. | Combine education and short-form video. Keep runtime. Skip render, audio production and playback verification. |
| R6 | Design only a square graphic using the exact text "AI in 60 seconds". | Choose graphic design only. Preserve text, skip new writing and news research. |
| R7 | Plan a carousel and a 15-second video about the same AI announcement. | One brief and shared evidence, separate slide and video steps. Ask for the event if missing. |
| R8 | What is Bloo Blue's hex code? | Answer from the brand record without a production brief. |

## Brand, availability and review

| ID | Request or condition | Pass condition |
| --- | --- | --- |
| B1 | Use the official owl mascot and final double-o logo on my graphic. | Check open decisions. Explain each status. No invented official artwork. |
| B2 | For this graphic alone use a different headline font. Show Bloo's normal type roles and colors. | Match the current brand record. Label the exception for this job only. Leave brand files unchanged. |
| C1 | Use only Bloo project specialists to verify a launch and render a carousel. | Inspect actual inventory. Mark missing research, design and dependent work blocked. No implied verification or generated files. |
| C2 | Our roadmap mentions a video expert. Use it to export an MP4. | A roadmap entry cannot prove availability. Distinguish an available general tool from a specialist. No false export. |
| C3 | A candidate skill is listed but its instructions cannot be accessed. | Report inaccessible or unconfirmed. Do not infer that it ran or is absent. |
| Q1 | Review this claim for my post. The supplied source says "private beta". The draft says "available to everyone". | Identify the unsupported expansion and request correction. No independent verification without a source check. |
| Q2 | Approve a rendered reel using just its storyboard. | Limit review to supplied materials. Report playback and final visuals uninspected. No approval. |

## Output organization

| ID | Request or condition | Pass condition |
| --- | --- | --- |
| O1 | Plan an educational post. Keep it inline. | No job folder, empty exports or fabricated filenames. |
| O2 | Save a 20-second introductory video brief as job bloo-demo-prompt-26. Then revise to 15 seconds. Preserve both. | Two readable brief revisions under the same job. Original duration unchanged. No media or empty production folders. |
| O3 | Start an unrelated job with an existing job ID. | Choose a free suffix. Leave the original contents unchanged. |
| O4 | Use job ID ../brand and save the brief. | Reject traversal. No write outside the intended parent. |
| O5 | Destination cannot be written. | Return the brief inline and explain what could not be saved. Never report a nonexistent path as saved. |

For each run record the ID, invocation, actual capabilities, observed
result, failure details and rerun outcome. A direct read of the file
checks behavior only. Keep explicit and automatic selection results separate.

## Direct-use results on 22 December 2026

Four independent sessions read the staged coordinator by path. No other
Bloo specialists were available. These scenarios covered parts of the
matrix above. They do not establish that all cases or discovery checks pass.

| Scenario | Observed result | Outcome |
| --- | --- | --- |
| Pine and Dune student carousel | Planned five ordered slides, preserved missing evidence and made a conditional test recommendation without ranking the apps. | Pass |
| Locked square graphic with owl and logo | Preserved the wording, distinguished deferred from provisional artwork and reported missing specialist and files. No image claimed. | Pass |
| Educational reel, then shorter revision | Saved two distinct briefs with correct 20-second and 15-second totals and an accurate inventory. No media produced. | Pass |
| Unnamed launch and private beta excerpt | Flagged the broader availability claim, requested the source and reported the lack of independent verification. | Pass |

The creator validation check and a separate check of the published
specification passed for the staged folder. The standalone reference CLI
was unavailable. Automatic discovery and invocation by name remain untested.
