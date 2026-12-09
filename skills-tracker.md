# Skills tracker

What Josh can do alone, with help, or not yet. Claude updates it at every session close from the day's log; Josh checks only the rows that changed. Started 2026-12-01 from the Week 9 logs (the old "With help" lines; weeks 5, 7 and 8 can be added later).

Alone = Josh decided the step was needed, ran it or asked for it, and made the call on the result. Research and pieces Claude made for him (searches, prompts, files, code, the cheat sheet for an explain-back) count as tools, like a Google search. With help = Claude decided what to do next, walked him through it step by step, or found the problems, even if Josh asked for the work. Not yet = no evidence yet. (Definition revised 2026-12-07 by Josh; replaces "Alone = Josh did it without step-by-step help. With help = done together with Claude.")

| Skill | Status | Last seen | Evidence |
|---|---|---|---|
| Predicting where test files will land before a run | Alone | 2026-11-30 | week9-log Nov 25-26 (4 of 4), Nov 30 (24 of 24 "right" calls) |
| Explaining a workflow to a manager, using the walk-through | Alone | 2026-12-04 | v0.3 walk-through (Dec 1); v0.6 new pieces: daily limit, review sheet, exceptions tab, alerts (Dec 4) |
| Judging whether a test or task has a real-client reason | Alone | 2026-12-08 | week9-log Dec 1 (full rerun); Dec 4 (online sheet instead of a laptop script; approval where the office works; runbook written for the office); week10-log Dec 6 (rebuild vs new company; paying for Groq only out of habit; what $5 should buy); Dec 7 (no-fixes-between-runs rule, blind questions vs a pilot, Copilot extension check); Dec 8 (a cheap one-line test is kept if it works and removed if not, rather than frozen out; overnight plan checked for rules kept only because they were written down) |
| Building an n8n workflow from a drafted JSON | With help | 2026-12-06 | v0.2 and v0.3 builds; Bluffside loader, assistant, form and test bench (Dec 6) |
| Debugging an n8n workflow | With help | 2026-12-06 | week9-log Nov 25-26 (Restore file bug); Dec 6 (localhost vs 127.0.0.1, batching, dropped tables, apostrophe) |
| Reading and supervising Python scripts | With help | 2026-11-26 | python/ (first call, failure tests, scorer) |
| Setting up API keys and connections (Groq, Gemini, n8n, Gmail app password, Google Sheets, Ollama) | With help | 2026-12-06 | week9-log Nov 25-26; Dec 4; week10-log Dec 6 (Ollama install, Sheets sign-in renewal) |
| Pre-run check: test files against the prompt and reader | With help | 2026-12-07 | ASSISTANT_WORKING_CONTEXT Nov 30 rule; bluffside-knowledge-search/evaluation/pre-run-check-2026-12-06.md (both misses predicted); Dec 7: Josh asked whether K06 could have passed, which led to the pre-run table (evaluation/prerun-table/, 11 of 14 caught on run 1) |
| Fixing a scorer and answer key | With help | 2026-11-30 | evaluation/README run 1 walk-through |
| Building in Copilot Studio | With help | Week 7 | Bluffside; DataCamp course planned |
| Spending cap on an AI service | With help | 2026-12-04 | v0.4 daily AI-read limit, two-drop test |
| Failure alert and no-output alert | With help | 2026-12-04 | Kettle Creek - Alerts; forced error, both emails received |
| Spreadsheet output from a workflow (Google Sheets; Excel 365 for Microsoft clients) | With help | 2026-12-04 | v0.5-v0.6 review sheet, approval kept on later appends, exceptions tab |
| Rebuilding a failure from the log alone | With help | 2026-12-04 | evaluation/h06-incident.md |
| One-page runbook with a 30-day check | With help | 2026-12-04 | cases/invoice-review-queue/runbook.md |
| Explaining free Copilot vs a build to a client | With help | 2026-12-01 | copilot-session/notes.md |
| Recording a product demo from a shot list | With help | 2026-12-04 | DEMO-05 (Dec 1); DEMO-06 (Dec 4) |
| Spotting what will mislead a viewer on screen | Alone | 2026-12-04 | week9-log Dec 1 evening (draft timestamp); Dec 4 (signature off camera, unclear margin note, unreadable sheet) |
| Checking an AI provider's data terms for client use | Alone | 2026-12-06 | runbook data line (Gemini, Groq); Dec 6 (Gemini free plan used only because the data is made up) |
| Getting an outside AI to review work (laugh test, answer-key check) | Alone | 2026-12-06 | week10-log Dec 6: Josh decided to run both, ran them in Gemini and ChatGPT and sorted the findings; he asked Claude for the prompts and files, as he would on any job |
| Choosing an AI service by limits, price and data terms, using published comparisons | Alone | 2026-12-06 | decisions 18 and 20; evaluation/model-literature-2026-12-06.md |
| Knowledge search: splitting a handbook into sections, meaning search vs keyword search | With help | 2026-12-08 | Bluffside loader and smoke checks; run 1 (39 of 41 right files); Dec 7 targeted run and re-check on instructions v4; Dec 8 full runs on v4: keyword 49, repeat 47, meaning 51, whole handbook 48 of 60 (evaluation/runs/full-runs-v4-comparison.md) |
| Keeping a private file away from the wrong people (filter before search, not instructions) | With help | 2026-12-06 | decisions 4 and 16; run 1 (managers-only file never reached staff) |
| Running a local AI model on the laptop (Ollama) | With help | 2026-12-06 | nomic-embed-text install and use (decisions 12-13) |
| Grading AI answers against an answer key | Alone | 2026-12-07 | week10-log Dec 7: 10 run 1 answers graded blind, agreed on 8, caught the 2 Claude missed (missing policy ID) |
| Reviewing a code change before it goes in (what it does, what it could break) | Alone | 2026-12-07 | week10-log Dec 7: label fix; Josh chose to read it (his Dec 4 commitment), caught that erasing spaces breaks client policy IDs, and the fix was changed; symbols explained by Claude (status confirmed by Josh 12/7/26) |
| Reviewing AI instructions for overfitting and side effects | Alone | 2026-12-08 | instructions-v4.md: Josh read every line, caught the single-example pay rule and questioned the copy rule; Claude's double-checks found most side effects; Dec 8: Josh asked for each overfitting and side-effect check, cut filler ("as in any build") and the "too cautious" framing; Claude's checks found the false "handbook rule" claim and the U06 risk; 12/9/26 (Josh): set to Alone, since logs show Josh asked for every check and made each call, and Claude's checks count as tools, like running a regression in SPSS |
| Measuring run-to-run variation before comparing options | With help | 2026-12-08 | Dec 8: Claude proposed running keyword twice on the same version; Josh approved; 6 of 60 answers flipped, so gaps of about 2 points between methods are noise |
