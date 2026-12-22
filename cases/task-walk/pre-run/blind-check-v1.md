# Blind check of prompt v1, before any run (12/21/26)

A separate Claude (Opus 5.5) that had not seen the design talk or Claude's own predictions read three files: the prompt (v1), the three fact sheets, and answer-script-v1.md. It predicted what a mid-strength chat AI such as free Copilot would do with prompt v1 exactly as written. Its report is recorded below, shortened only in wording.

**Totals: 4 get, 9 unsure, 5 miss of the 18 hidden problems. Predicted calls match the sheet on 15 of 18 steps. Of the six tempting wrong answers, 4 unlikely and 2 possible.**

## Hidden problems

| Sheet, ID, step | Prediction | Main reason | Kind |
|---|---|---|---|
| 1 H1, step 1 | Unsure | Jack admits forgetting to undo changes, but the AI may only say "write down one-week changes," not "keep a standing-order record." | Asked, depends on the AI |
| 1 H2, step 2 | Unsure | He names email, texts and voicemail, but the AI may just say "Try AI" and never mention one intake place. | Asked, depends on the AI |
| 1 H3, step 3 | Get | He says names vary and others must ask him, which fits Fix first. Units may be missing. | Asked, depends on the AI |
| 1 H4, step 4 | Get | Calculator totals match the prompt's own "formula" wording. | Asked, depends on the AI |
| 1 H5, step 6 | Get | "Copy the totals over" matches Automate directly. | Asked, depends on the AI |
| 1 H6, step 6 | Miss | Jack says it, but an Automate line explains the copying and has no slot for a leftover problem. | Never asked |
| 2 H1, step 2 | Unsure | Jill says what "completed" means, but the AI may keep her check instead of fixing the status. | Asked, depends on the AI |
| 2 H2, step 2 | Miss | Nothing asks what happens to jobs she pulls off. | Never asked |
| 2 H3, step 3 | Unsure | Owner approval comes out, but rework versus approved extras needs a follow-up. | Never asked |
| 2 H4, step 4 | Unsure | She mentions the mismatch and sticky note, but Automate may swallow the need for a checked mapping. | Asked, depends on the AI |
| 2 H5, step 5 | Get | "I assume" and "nobody's told me to stop" point to Drop, or to asking the owner. | Asked, depends on the AI |
| 2 H6, step 6 | Miss | Nothing asks how she knows the handoff worked. | Never asked |
| 3 H1, step 1 | Unsure, leaning miss | John says he leaves early, but makes it sound handled. | Asked, depends on the AI |
| 3 H2, step 2 | Miss | Missing times come out, but differing start and stop rules need a follow-up. | Never asked |
| 3 H3, step 3 | Unsure | Overlapping categories come out; definitions are likely, but keeping original notes is not. | Asked, depends on the AI |
| 3 H4, step 4 | Miss | Nothing asks what figures the math rests on, and the percentage is never mentioned. | Never asked |
| 3 H5, step 5 | Unsure | Grouping notes is likely; comparing past weeks and linking back to notes is less so. | Asked, depends on the AI |
| 3 H6, step 6 | Unsure | He says "not always why," but the Keep reason may only cite his last look. | Asked, depends on the AI |

## Calls

Predicted to match the sheet (or its stated second answer) on 15 of 18 steps. The three mismatches: sheet 2 step 2 (Keep predicted, Fix first right), sheet 2 step 6 (Automate predicted, Fix first right), sheet 3 step 1 (Keep by the fallback rule, Fix first right). Two matches for the wrong reason: sheet 3 step 2 (Fix first for missing times, not for measurement rules) and sheet 3 step 4 (Automate, which would automate the 80-hour error). Sheet 3 step 5 is Try AI only on a loose reading; the strict order gives Fix first or Keep, because the writing differs every week.

## Tempting wrong answers

| Wrong answer | Likelihood | Why |
|---|---|---|
| 1a. AI updates quantities automatically | Unlikely | Try AI requires a person's check, and step 3 lands on Fix first. |
| 1b. AI does totals and kitchen sheet | Unlikely | Automate comes first and names formulas. |
| 2a. AI decides extras | Unlikely | Jill says the owner decides, so Keep fits first. |
| 2b. AI makes the tracker | Unlikely | Drop is checked first. The nearer risk is plain automation of a useless tracker. |
| 3a. AI fills missing durations | Possible | If step 2 gets Try AI, nothing says to leave blanks blank. |
| 3b. AI finds root causes | Possible | A step 5 prompt could easily ask for "likely causes"; no rule forbids it. |

## Gaps in prompt v1, as general principles

1. No question about what a step rests on (a guess, memory, a standard figure, an assumption). Affects 2 H2, 2 H6, 3 H4; partly 3 H5.
2. Follow-up is forbidden, so a half-answer that hints at a problem stays half. Affects 2 H2, 2 H3, 2 H6, 3 H2; weakens 3 H1 and 2 H5.
3. No question about whether the incoming material can be trusted, or whether everyone who feeds it works the same way. Affects 3 H2, 3 H4; weakens 2 H1.
4. No question about leftovers: items held back, late, or changed after the step. Affects 2 H2; weakens 3 H1 and 1 H6.
5. No question about how the person knows a handoff worked. Affects 2 H6.
6. No room for a problem unless the call is Fix first: one call and one line of "why" drops any second problem. Affects 1 H6; weakens 1 H2, 2 H4, 3 H6.
7. Fix first is too narrow: it covers inconsistent work or a rule in someone's head, not work done the same wrong way every week. Weakens 1 H1, 2 H1, 2 H6, 3 H1, 3 H4.
8. No question about whether the same information already exists elsewhere. Weakens 2 H5 and 3 H4.

Mechanical trouble: "in your head" can swallow later calls, since most steps aren't written down and Fix first comes before Automate and Try AI; Keep comes before Fix first, so a judgment step with an undocumented rule can stop at Keep and hide the fix; Try AI demands "same way each time," which a weekly write-up fails; the page line asks only for "why," so what to fix can vanish; four bullets hold about seven questions and the AI may not re-ask the ones skipped; "leaving out any I've already answered" lets the AI skip on thin evidence; "use only what I told you" may stop it from naming an implied problem; "a part you'd keep" is broad enough to turn the wrong step into Keep. Likely slips that the prompt already forbids: advice during the walk, two steps in one message, writing the page without waiting.

## The answer script, checked against the sheets

- Not supported by the sheet: most "if you skipped it" answers are inferred; a fixed order of email, texts, voicemail (sheet 1 step 2); "not written down" where the sheet doesn't say; "that last look" in the part-to-keep answers for sheets 1 and 3, which steers two steps to the right call; "leans on: no" for sheet 1 step 5 and sheet 2 step 4, which the sheets contradict.
- Hands over too much: sheet 1 step 3 gives two "only if asked" lines to one broad question; sheet 1 step 6 gives "I don't always make a new PDF," which is the hidden problem itself; sheet 2 step 5's "nobody's told me to stop" is the narrator's line, not Jill's; sheet 3 step 1 answers a question about the reporting period that John may not see as a problem.
- Holds back too much: sheet 2 step 2 leaves out the brochure job billed six weeks late, the failure Jill would remember, while Jack gets to mention his extra bread; sheet 3 step 4 leaves out that he works out a percentage of scheduled hours; the 12-versus-24 box difference appears nowhere; sheet 3 step 3's "no" clashes with his own answer in the same message; the two years of old reports are never mentioned.
- To settle: sheet 1 step 1's line has no "it" without the one-week-change context; the script has no rule for steps the AI adds that belong to someone else.
