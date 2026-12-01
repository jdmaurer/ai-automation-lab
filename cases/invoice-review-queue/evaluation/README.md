# Evaluation runs: paperwork review queue

## Run 1 (2026-11-26, 01:24 to 01:49 Central) — RESULTS SEALED

| | |
|---|---|
| Test set | week9-testset-v1 (50 cases, frozen 2026-11-26). All 50 laptop copies verified against the frozen SHA-256 fingerprints before the run |
| Workflow | Kettle Creek - Paperwork Intake v0.2, published as "v0.2 real AI reading" |
| Readers | Groq `openai/gpt-oss-120b` (text PDFs, reasoning effort low), Groq `qwen/qwen3.8-27b` (photos), Gemini `gemini-3.5-flash-lite` (phone-scan PDFs). Temperature 0. Free tiers only |
| Driver | n8n workflow "Kettle Creek - Test bench": cleared the three tables, sent the files in key run order through the production form (one at a time; the form answers when the workflow finishes), 25 s wait between files, then exported the tables to CSV |
| Run health | Completed. 50 file-log rows, one per file |
| Scoring | `python/score.py --from-dir` on the exported CSVs. Status per case, plus header fields and line amounts for review/revision cases; chained pairs reported as BLOCKED when the first copy didn't land |
| Before the run | Plumbing smoke test on 3 synthetic files NOT in the test set (text, photo, scan). No prompt or rule was changed after seeing any test file |
| Where the results are | `C:\Users\joshu\.n8n-files\kc-test\results\` (CSV exports and `SEALED-run1-score.txt`). Not in this repo until predictions are in |

Protocol (agreed with Josh): fill in `run1-predictions.md` and commit it before opening the tables, the n8n Executions tab, or the SEALED file. Then open the score together.

Predictions committed 2026-11-30 21:37 (commit 33c2a1a); the score was opened after. Files: [run1/](run1/).

### Run 1 walk-through (2026-11-30, with Josh)

Original score 46/50. With the scorer fixed (a fallback answer now needs the matching reason), the honest score is 45/50.

| Case | What went wrong | Kind of problem |
|---|---|---|
| W06, W19 | "N/C" (no charge) not flagged | The prompt gave the flag codes but never said how they are written on paper |
| I19 | Store receipt sent to exceptions as "other" | Answer key was wrong: a receipt is already paid, not a bill owed. No "receipt" type existed |
| W15 | Signed read as yes on an unsigned printed form | Test-file error: the printed work orders carry a text layer, so they go to the text reader, which can't see a drawn signature |
| H04 | Signed read as no on a signed sheet | The sheet instructions said only "Signature: scribble", so each sheet carries the technician's name, while the prompt asked for a customer signature; Gemini answered yes, yes, no on the same situation |
| H06 | One sheet read as "multiple documents" (passed on a wrong reason) | Groq vision misread; scorer accepted any exception as the fallback |

Josh's predictions: 24 of 24 "right" calls held (W15 set aside as the test-file error); the 3 real misses were all among his "unsure" calls.

## Run 2 (2026-11-30: targeted 22:49 to 22:55, full run finished 23:19 Central)

| | |
|---|---|
| Workflow | Kettle Creek - Paperwork Intake v0.3 (published "v0.3 run 1 fixes"): flag glossary as client settings in Prepare file, "receipt" document type, signed = anything written on the signature line, the text reader answers signed = "unknown", photos read by Gemini (Groq vision removed) |
| Key | Answer key v2 (only I19 changes, to receipt) |
| Scorer | Fixed: fallback needs the matching reason; job number and document type scored; signature not scored on printed work orders |
| Targeted run | 11 cases (W01, W06, W15, W19, I19, H01, H03, H04, H05, H06, H07): 11/11. [run2-targeted/](run2-targeted/) |
| Full run | 50/50, every case on its main expected answer, no fallbacks. [run2-full/](run2-full/) |

What 50/50 does and doesn't show:
- The fixes in v0.3 came from run 1's misses: company shorthand the prompt didn't know, a missing document type, an unclear signature question, and a photo reader that misread one sheet as two. None is tied to a particular file: three are general rules, and the fourth moved photos to the reader already used for scans. The answer key changed for one case, I19: the old key treated a store receipt as an invoice, but a receipt shows a payment already made, while an invoice is a bill still owed. With a real client, the next step is a pilot on a batch of their real paperwork, fixing whatever their documents teach us.
- Consistency: run 1 showed the AI can answer the same borderline question differently (H04: yes, yes, no on three sheets in the same situation). The fix was a clearer question, not more runs.
- Signature on the printed work orders is not tested (test-file error above). A digitally signed PDF would lose its signature on the text path; logged as a limitation.
- Small note: W21 (back page alone) lands correctly but is labeled "continued_on_back" rather than "back_of_form".
