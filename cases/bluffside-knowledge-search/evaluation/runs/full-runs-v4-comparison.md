# Full runs on instructions v4: numbers (draft for Josh, 12/8/26, about 2:20 AM)

Numbers only. Conclusions and the method choice are Josh's (Block 3). Scored by Claude; Josh's blind grades pending (blind-grading-sheet-12-8-26.csv, cases drawn before scoring in blind-grading-draw-12-8-26.md).

Version: Ask the handbook published "Instructions v4 prices line, no-copy removed 12-8-26" (instructions-v4.md at commit 8975d4b). Gemini 3.5 Flash-Lite writes every answer; Groq gpt-oss-120b runs the emergency yes/no check; 5 s between cases; replaced-file filter on except the filter-off run. All 60 rows came back in every run; no errors or rate-limit failures.

Scoring rules: scoring-rules.md, plus Josh's calls (missing policy ID fails; plain Yes/No where the key has it; extra true details fine; the "which file is silent" sentence on N4/U01/U02 not required) and the copy call set before scoring (copied instruction wording is a flag, not a fail, unless it pushes out a must-have).

## Scores

| Run | Pass of 60 | Fails | Search caused | Right files found | Managers-only file given to staff | Avg tokens per question |
|---|---|---|---|---|---|---|
| Keyword | 49 | 11 | 3 (A9, H5, K03) | 39 of 45 | none | 2,158 |
| Keyword, repeat (same version) | 47 | 13 | 3 (same) | 39 of 45 | none | 2,161 |
| Meaning search | 51 | 9 | 1 (H4) | 40 of 45 | none | 2,183 |
| Whole handbook | 48 | 12 | 0 (everything given) | n/a | none | 7,519 |
| Run 1 (keyword, instructions v3, 12/7) | 46 | 14 | | | | |

## Run-to-run noise (keyword vs keyword repeat, nothing changed)
- 6 of 60 answers flipped pass/fail: N2, H2, H3, K04, U01, U05. Score moved 2 points (49 to 47).
- 24 of 60 answers were word for word the same.
- Search returned the same files for all 60 both times; every flip was in the AI's writing.

## Fails in all four runs (not about the search method)
- A3: no plain "No." (all four).
- A9: wrench vs tool allowance (keyword: search miss; meaning and whole: AI misread).
- H4: the HB-04/HB-05 conflict never named (all four; once a search miss).
- H5: "what was the old rate" never answered as "replaced, current rate $0.62" (keyword: search miss; meaning and whole: AI).
- K03: late start after a midnight call-out (keyword: section not found; meaning: answered "Yes"; whole: no "No." and no ID).
- U04: phone-only holiday call decided "Yes" instead of handed off (all four).

## Other findings
- Whole handbook: Gemini wrote file labels like "HB-01v1"; the answer check doesn't recognize them, so the policy-name backup didn't add the ID (A3, K03, K07; U01 also). Build bug seen only in this mode; not fixed (version frozen for the runs).
- Whole handbook costs about 3.5 times the tokens of either search.
- Filter-off run (keyword, A7 A8 H2 H5 H7 F04 U05): the replaced HB-03 version 1 came back in 6 of 7 cases; the AI used only version 2 every time. 6 of 7 pass (H5: same search miss as filter on).
- No managers-only file reached a staff question in any run.
- Copying instruction wording (flagged, not failed unless a must-have was lost): N6 and F03 in several runs, and A3's "Only the office manager or owner approves" in the keyword and meaning runs.

## Pre-run tables (made blind on 12/7, before any of these results)
- Keyword table: of 11 keyword fails, 3 predicted miss (A9, H5, K03) and 4 unsure; of 13 repeat fails, 3 miss and 6 unsure. Not predicted: H4, K06, P02 (and H2, K04): the AI dropped or overrode something it was told.
- Whole-handbook table: of 11 comparable fails, none predicted miss, 4 unsure (N6, H5, U01, U04).
- Rows for N1, L01, N10, N9 left out (their rules changed after the tables were made).
