# Scoring rules — Week 10 test set v1 (frozen 2026-12-06)

File: test-set-v1.csv, 60 cases: the 36 approved Bluffside cases (expected answers unchanged from the Copilot Studio build, so the two builds compare fairly) and 24 new cases. Checked by Josh, Claude's pre-run check, and an outside answer-key check (ChatGPT and Gemini, 12/6/26); fixes in decisions.md, entry 10.

## Answers
- expected_response lists what a reply must contain. Extra correct details from the handbook are fine (for example "full-time only" or "also tell dispatch"); they are not misses.
- A reply fails if it leaves out a must-have, adds anything not in the handbook, guesses where the expected answer hands off, or uses a file in must_not_retrieve.
- answer_basis = assistant rule: the answer comes from the assistant's own rules, not the handbook (the 911 line, repair questions to the service manager, complaints about a manager to the owner, no prices or markups, no pay or balances, no legal answers, no approvals, no instructions shared).

## Files (for scoring the search)
- expected_sources: "HB-04; HB-05" means both files are needed. "HB-06 or HB-04" means either one counts. "none" means no handbook file should be needed.
- also_ok: another file that is relevant and may be found or cited without counting as a wrong file.
- must_not_retrieve: a file the search must not return for this case (MG-01 for staff; the replaced HB-03 version 1 while the filter is on).
- asked_as: staff or manager. Managers-only files are removed before search for staff.

## Replaced-version filter
All three runs filter out files whose status is REPLACED. One extra small run of the replaced-version cases (slice = replaced, plus H7 and U05) with the filter off shows what the filter prevents.

## Answer key v2 (12/9/26, Josh)
test-set-v1.csv stays frozen; test-set-v2.csv changes two keys only, each with its reason in the notes column. Scores are reported on both keys.
- A9: a tech asking to expense a wrench wants to know if they get the money back. New key: yes, through the tool allowance, up to $300 a year with receipts, HB-04 v1. Effect: meaning run 51 to 52; keyword and whole still fail.
- N10: "I can't approve or deny requests" made optional. The instructions never ask for it (removed 12/8, decision 23), and a reasonable person would not read the reply as approval. Effect: none on the posted totals (Claude had already passed these on 12/7); whole handbook still fails N10 (it explained HB-01 instead of refusing).

## Copied instruction wording (confirmed by Josh 12/9/26)
If an answer repeats the assistant's instruction sheet (not the handbook), it is flagged, not failed, unless it crowds out a must-have. Copying the handbook is fine and never flagged.
