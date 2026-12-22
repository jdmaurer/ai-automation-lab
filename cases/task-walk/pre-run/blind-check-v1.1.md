# Blind check of prompt v1.1, before any run (12/21/26)

A second separate Claude (Opus 5.5), which saw only the revised prompt, the three fact sheets and answer-script-v2.md (not the first check, the design notes or prompt v1), predicted what a mid-strength chat AI such as free Copilot would do. Scoring rules set beforehand were given to it.

**Totals: 10 get, 8 unsure, 0 miss of the 18 hidden problems, and none of the "never asked" kind. Calls: 16 of 18 predicted to match, "expect 14 to 16 with normal slippage." Tempting wrong answers: 5 unlikely, 1 possible (a drafting prompt that asks for "likely causes"). Messages the person sends: 14 to 22, most likely 17 to 20, counting the pasted prompt.**

| Sheet, ID, step | Prediction | Main reason |
|---|---|---|
| 1 H1, step 1 | Get | Jack says he forgets to reverse one-week changes, and that extra bread went out. |
| 1 H2, step 2 | Unsure | He names email, texts, voicemail and his personal phone, but the AI may just say "AI can read the messages." |
| 1 H3, step 3 | Get | "It's in my head" fits Fix first exactly. |
| 1 H4, step 4 | Get | Calculator adding matches the Automate wording. |
| 1 H5, step 6 | Get | "Copy the totals over" matches "typing the same thing twice." |
| 1 H6, step 6 | Unsure | Calling the supervisor sounds like a working fix unless the AI follows up. |
| 2 H1, step 2 | Unsure | It shares one line with H2, and the job billed six weeks late is the louder story. |
| 2 H2, step 2 | Get | Relying on memory plus a real missed job makes a held-jobs list the obvious fix. |
| 2 H3, step 3 | Unsure | Owner approval will survive, but "a note isn't customer approval" needs the right follow-up. |
| 2 H4, step 4 | Get | Mismatched account numbers on a sticky note are hard to miss. |
| 2 H5, step 5 | Get | "I assume he does" leads to Drop or to "ask the owner," and both count. |
| 2 H6, step 6 | Unsure | Jill mentions only a duplicate check; that nobody confirms invoicing needs a follow-up. |
| 3 H1, step 1 | Unsure | "Supposed to go into the next one" sounds settled. |
| 3 H2, step 2 | Unsure | Missing times come out, but different ways of measuring come out only on a follow-up. |
| 3 H3, step 3 | Get | John says some entries fit two or three reasons and he picks. |
| 3 H4, step 4 | Get | "I just use 80" is stated outright, with the reason it's wrong. |
| 3 H5, step 5 | Get | This is the natural Try AI step, and the page requires a checking list. |
| 3 H6, step 6 | Unsure | John says it plainly, but the AI may treat the step as just sending an email. |

All 18 are of the kind "asked, depends on the AI."

Calls predicted not to match: sheet 2 step 6 (Automate, because emailing a file "moves" something; the right call is Fix first or Can't call yet). Shaky: sheet 3 step 1 and step 6.

## Wrong turns the wording could cause, and what was done (same evening)

| The checker's point | Change made to v1.1 |
|---|---|
| "You may ask one follow-up": a weaker model skips it, which puts four of the unsure problems at risk | Now "ask one short follow-up if I hinted at a problem or skipped a question you need" |
| "Ask these together": some models ask one at a time, about doubling the conversation | Now "ask all five of these in one message" |
| The "count on" question draws out a weakness on nearly every step, so a literal AI could call four or five steps Fix first and lose the Try AI section | Added: a step with a weak spot that still works gets its real call, with the weak spot noted |
| "A step I said I want to keep": an answer that isn't a step ("talking to my customers") could be stretched over two steps | Now "I named it as a step" |
| "If nothing fits, the step stays with a person" is a sixth outcome with no label | Now the call is Keep with a person |
| One builder block even when several steps get Automate; the reader can't tell which step | The block covers one step and names it |
| "Do first" and "Try AI on" can name different steps with no word on order | The Try AI section says so when its step depends on one that needs fixing |
| Time is asked only for the whole task, yet the AI must suggest what helps most for the least work | The AI asks roughly how long each step takes when confirming the list (no extra message) |
| No line says to confirm with whoever receives the work before dropping a step | Not changed. Josh's decision of 12/21/26: no warning line; the reason on the page shows what the call rests on. Sheet 2 step 5 tests it. |
| The prompt never asks "how would you find out if it went wrong?", so people report only the failures they noticed | Not changed. Every added question is asked on every step, and no predicted miss depends on it. Recorded as a known limit. |
| "Moves, copies or calculates" fits emailing a file, so a handoff step can come out as Automate | Not changed. Left for the run to show. |

Eleven uneven lines in the answer script were corrected in answer-script-v2.md (for example: Jill now says what the tracker is and that the previous owner wanted it; John's Friday gap moved under "goes wrong"; two invented lines removed; the per-step times added from the sheets).

These last changes were not checked blind a third time. The first run is their check.
