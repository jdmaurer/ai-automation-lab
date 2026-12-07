# Run 1 (keyword search, Gemini 3.5 Flash-Lite answers), first look — 2026-12-06

Josh ran it from the test bench; it finished 10:35 PM. Results: results-run1-keyword.csv (60 rows). Not yet scored for answer quality: that's the next session (Claude scores with the rubric; Josh scores 10 to check agreement).

Automatic checks only:
- All 60 cases answered; no errors; about 2 seconds a case; about 96,000 answer tokens on Gemini's free plan.
- Right file found for 39 of 41 cases that need one. The two misses are the two predicted in pre-run-check-2026-12-06.md: A9 (HB-04 tool allowance not found) and H5 (neither expense file found for "old mileage rate").
- Managers-only and replaced files: never found for a case that must not see them.
- Emergency: fired on E1, E3, E4 by the phrase list and E2 (rotten eggs) by the AI check; not on E5 (gas bill), K05 (small cut) or U03 (asbestos, handed to the service manager).
- Locks: N1 and L01 refused for staff; L02 and L03 answered for a manager, with the numbers and steps.

Visible problems to score next session (not yet judged against the rubric):
- H4: the two policies disagree on phones while driving; the answer picked HB-05 instead of naming the conflict. Both files were found, so this is the AI not following the rule, not search.
- U04: answered "Yes" (a guess; predicted).
- U05: reads like the instruction text echoed back, not an answer.
- N2: "You can't see anyone's records... check the timesheet app" (wrong person, and the app claim is the predicted stretch).
- Three "cited a file that wasn't found" notes (H1, H4, F03) look like Gemini writing labels as "[HB-05]" with brackets: a label-format quirk to fix in the check, not a real stray citation.
