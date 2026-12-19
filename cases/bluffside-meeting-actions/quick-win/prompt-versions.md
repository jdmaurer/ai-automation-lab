# Meeting-notes quick win: prompt versions

What it's for: the person who writes up a meeting pastes the transcript and gets notes to read over and send to everyone: key points, decisions, and who does what by when. Source: the November 2026 "what gets built" research, build 5 (all four research runs found it), and the test-set README.

## v1 (12/18/26, commit f43268b)
Written from the research and the test-set README only, before the answer key, the transcripts or any outside guide was opened. Kept unchanged as the record.

## v1.1 (12/18/26)
Changed after the pre-run table (prerun-table/), before any run. Every gap where the prompt never told the AI something was fixed; items the prompt already covers were left for the run to show.

| Change | Why |
|---|---|
| Rule 2: with no speaker names, name an owner only when a name is said out loud | Phone transcripts often have no speaker names; v1 had no line for it |
| Rule 4: ideas nobody agreed to and questions left undecided are not to-dos or decisions | v1 said "not to-dos" only, and "maybes" could pull real to-dos off the list |
| Rule 5: jokes added; "someone's personal life, family or health" | Both pre-run checks predicted personal reasons riding along with real to-dos |
| Rule 6: sensitive work matters (pay, a problem with one person's work, anything the meeting said to keep quiet) stay in the notes and get a SENSITIVE flag for the sender; the Private section is gone | Josh, 12/18: the notes go to the people who were in the meeting, so hiding what they heard makes no sense, and when pay is part of the meeting it has to show up. The sender decides who else sees it. v1's wording ("one employee's pay") was also too narrow for a pay range or two people's bonuses |
| Rule 8: a reminder of an existing rule is a key point, not a to-do | v1 had no line for reminders |
| Example: "next week" shown as a date with the words said beside it; a pay decision with its flag; a reminder under Key points | Notes are read days later, when "next week" means a different week |
| Opening: "clear, complete and accurate" | "Safe to send" pulled against keeping pay in the notes |
| "Owners and dates first" moved into the Check before sending heading | So it appears every time |

Note on the score: these changes were made after the answer key was read, so results on the three frozen meetings will flatter v1.1 somewhat. The longer meeting the test-set README calls for is the fresh check.

Scoring note: the key's Private mark is met by a SENSITIVE flag in Check before sending. The key itself is unchanged.
