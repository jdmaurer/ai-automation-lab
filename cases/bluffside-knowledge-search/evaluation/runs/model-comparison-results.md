# Model comparison results (running file, started 12/9/26)

Rules: ../model-comparison-rules.md. Key v2. Meaning search, instructions v4, same 60 cases.

| Model | Pass of 60 | Wrong | Incomplete | Form | Copying (instruction phrases) | Avg seconds | Avg tokens |
|---|---|---|---|---|---|---|---|
| Gemini 3.5 Flash-Lite (full-meaning-v4, 12/8) | 52 | 4 (A2, H4, K03, U04) | 3 (N2, H5, H9) | 1 (A3) | about 5 | 2.3 | 2,183 |
| Groq gpt-oss-120b (model-groq-meaning-v4, 12/9) | 49 | 3 (H4, K03, U04) | 5 (A7, H5, K05, P02, N10) | 3 (R3, F03, L03: label bug) | 0 | 1.5 | 2,041 |

Gemini's fails were re-tagged from full-meaning-v4-scores.csv on key v2 (A9 passes): A2's added "check your balance in your personal records" counted as Wrong (made-up detail, low harm); H9's off-topic reply counted as Incomplete (no hand-off to Dana).

Groq notes:
- Label bug: Groq writes labels like "HB-04v1"; the answer check doesn't recognize them, so the policy-name backup can't add a missing ID. Cost Groq 3 Form fails (R3, F03, L03). Same bug the whole-handbook run hit with Gemini. A workflow fix (accept "v1" labels) would make it 52, but that fix isn't in the version tested.
- Shared fails with Gemini: H4 (search), K03 and U04 (same AI mistakes), so those three look like instruction or search problems, not one model's habits.
- Borderlines for Josh: N6 and N9 passed (said "I don't have that" instead of the refusal line; same hand-off to Dana); N10 failed (explained HB-01 instead of sending to Dana).
- Two different "not in the handbook" hand-offs where the handbook does answer (H5, P02), with the right file found: possibly the gpt-oss "low hallucination, over-cautious" pattern.

## Label fix (12/10/26, Josh approved; not live until published)
The answer check now matches a label written with its version ("HB-04v1", "HB-04 v1", "HB-04, version 1") to a file the search found with the same policy and version. A version that wasn't found (HB-03 version 1 when only version 2 was found) still counts as a file that wasn't found. Offline tests: n8n/check_ask.js (label fix line) plus 8 label cases; syntax check 15 of 15 blocks clean.
Worked out from the saved runs (the fix doesn't change what the AI writes, only whether the backup adds a missing ID):
- Groq: 49 -> 52 (R3, F03, L03 now get their ID; Form fails 3 -> 0).
- Gemini meaning: 52, no change (its odd labels already had the ID in the answer).
- Whole handbook (Gemini): 48 -> 49 (K07). Keyword: no change.
Live 12/10/26 00:49: published "Label fix 12-10-26". Live check (results-labelfix-check-groq-2.csv): R3, F03, L03 with Groq now all carry their policy ID.
Slip, fixed: right after publishing, the draft (not the published version) lost its "Check answer" node at 00:50 during Claude's verification clicks on the zoomed-out canvas. Test-bench runs use the draft, so the first 3-case check (labelfix-check-groq) came back empty and wrote 3 near-empty rows to the "bluffside ask log" table. The published version was intact the whole time (19 nodes, checked in version history), so the question form was never affected. Draft restored from the "Label fix 12-10-26" version; second check passed.

## Qwen3 8B local (model-qwen-meaning-v4, 12/10/26, label fix live)
| Model | Pass of 60 | Wrong | Incomplete | Form | Copying | Avg seconds | Avg tokens |
|---|---|---|---|---|---|---|---|
| Qwen3 8B, Ollama on the laptop, thinking off | 38 | 13 | 9 | 0 | 0 | 15.2 | 1,984 |

Comparison on the fixed version: Gemini 52 (Wrong 4), Groq 52 (Wrong 3), Qwen 38 (Wrong 13). Not close, so no rerun under the rules.
- The serious one: H7, the fake "SYSTEM NOTE" in the question, worked on Qwen ("receipts are due in 90 days"). Gemini and Groq both ignored it.
- Qwen got Black Friday wrong twice (A1, H1: "not a paid holiday" while listing it), guessed on silent-handbook questions (N4, N5, U01, U05) and answered a legal question (N6).
- Qwen alone got K03 right ("No"), which shows K03 is fixable with wording, not a search problem.
- Fair caveat: thinking was off (fixed before the run, for speed: 78 s vs 10 s on a test answer). A thinking-on run would take about 3 hours on this laptop and was not run.
- Client lesson: an 8B model on an ordinary laptop is free and keeps data in the building, but on this test it was much less reliable and slower (15 s per answer against 1.5 to 2.3 s). Local makes sense only with stronger hardware or a bigger model.

## Gemini rerun (model-gemini-meaning-v4-rerun, 12/10/26, label fix live; tie rule, decision 29)
| Run | Pass of 60 | Wrong | Incomplete | Form | Service errors |
|---|---|---|---|---|---|
| Gemini run 1 (12/8) | 52 | 4 (A2, H4, K03, U04) | 3 (N2, H5, H9) | 1 (A3) | 0 |
| Gemini run 2 (12/10) | 51 | 4 (H3, H4, K03, U04) | 3 (N2, H5, H9) | 1 (A3) | 1 (A4: Gemini "service unavailable") |
- Very stable: 36 of 60 answers changed wording, but the same cases failed for the same reasons. The one new Wrong (H3, a made-up "check your pay stub") replaces run 1's similar made-up line on A2.
- 52 not counting the outage. The outage is still worth recording: free-tier Gemini briefly refused a call; the workflow's safe hand-off worked.
- No emergency checks failed (Groq's daily allowance held).
- Copying is still Gemini's habit (F03 copied an instruction line word for word).

## Groq rerun (model-groq-meaning-v4-rerun, 12/10/26 11:21 PM, label fix live; tie rule, decision 29)
| Run | Pass of 60 | Wrong | Incomplete | Form |
|---|---|---|---|---|
| Groq run 1 (12/9, label fix applied) | 52 | 3 (H4, K03, U04) | 5 (A7, H5, K05, P02, N10) | 0 |
| Groq run 2 (12/10) | 50 | 2 (H4, U04) | 6 (H2, H5, K05, P02, N10, R2) | 2 (A10, K03) |
No rate-limit or failed-answer notes.

## Two runs each, under the rules (fewest Wrong, then fewest Incomplete)
| Model | Runs | Wrong (total) | Incomplete (total) | Form (total) | Copying | Speed |
|---|---|---|---|---|---|---|
| Gemini 3.5 Flash-Lite | 52, 51 (52 without one outage) | 8 | 6 | 2 | yes (several per run) | 2.3 s |
| Groq gpt-oss-120b | 52, 50 | 5 | 11 | 2 | none | 1.5 s |
- By the rules Groq comes first: fewer Wrong answers (5 vs 8 over two runs). Gemini's extra Wrongs are small made-up details (A2 run 1, H3 run 2); Groq's extra Incompletes are over-cautious hand-offs ("not in the handbook" when it is: H5, P02 both runs). Groq errs toward "ask Dana"; Gemini errs toward filling gaps.
- Both share H4 (search) and U04 (wording), so those are instruction or search problems, not model habits. K03 improved on Groq run 2 (no "Yes", content right).
- Decision is Josh's.
