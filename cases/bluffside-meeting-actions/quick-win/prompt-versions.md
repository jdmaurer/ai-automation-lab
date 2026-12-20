# Meeting-notes quick win: prompt versions

Use v1.5 (meeting-notes-prompt-v1.5.txt). Checked 12/19/26 in Copilot on all three meetings (meeting 1 twice) and in ChatGPT on meeting 1; see runs/v1.5/run-log.md. Earlier versions and their runs are kept for comparison.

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

## v1.2 (12/19/26)
Changed after one run (Copilot, meeting 1, v1.1): the notes were right on the traps but too long to send after one read. 13 decisions and 18 to-dos for a 15-minute meeting, seven decisions repeating to-dos, four SENSITIVE flags that didn't fit rule 6, and an extra summary paragraph after the layout. Instructions cut to about 200 words in the shape of the Blazing Zebra few-shot prompts (guide 3, read in full 12/19/26: a few lines plus "match the example"; his first pitfall is instructions over 200 words). The example is unchanged.

| Change | Why |
|---|---|
| "Include every decision and to-do, each said only once" replaces "complete" and "even small ones" | The repeats between Decisions, To-dos and Still open |
| "Flag nothing else" added to the SENSITIVE rule | Four flags in run 1, none fitting the rule |
| "End with Check before sending" | Run 1 added a summary paragraph after it |
| "Copy its layout and its short, plain style" | Let the example set the size; not "length," so a longer meeting doesn't drop to-dos |
| Other rules kept, shorter | Each guards a trap: unclear owner or date, a changed plan, personal and health details, pay and sensitive matters, dates |

Plan changed with Josh 12/19/26: the 12-run set was dropped as more testing than a meeting-notes prompt needs in real use. v1.2 is checked by a before-and-after on meeting 1 in Copilot, then one ChatGPT run.

## v1.3 (12/19/26)
One line added after the v1.2 run, as a cheap test (keep it if it works, take it out if not): "A decision someone has to act on goes only under To-dos." In the v1.2 run, four decisions repeated a to-do (van 7, the parts order, the credit, the EPA class) and Jane's Saturday appeared three times.

## v1.4 (12/19/26)
After the v1.3 run, 7 of 12 key points only gave the reason for a to-do (Fifth Street three times), Still open repeated two to-dos, and Check before sending restated "No date said" lines. Same cheap-test rule as v1.3.

| Change | Why |
|---|---|
| Added: "Key points and Still open hold only what has no to-do; give a to-do's reason inside it, in a few words." | Topic repeats between Key points, To-dos and Still open |
| Rule 1: "explain each under Check before sending" became "explain each Unclear" (v1.1's wording) | v1.2 widened it, which filled Check before sending with "No date said" restatements |
| Added rule 8: "Under Check before sending, list only what the sender must fix or confirm. Don't repeat what the notes already say." | Same |

## v1.5 (12/19/26)
The v1.4 run put "None" under Decisions: every decision moved into a to-do, so a team-wide decision (no-heat calls first) read as one person's job. One line changed, same cheap-test rule.

| Change | Why |
|---|---|
| "A decision someone has to act on goes only under To-dos" became "A decision that is just one person's job goes only under To-dos" | Every decision has someone acting on it, so the v1.3 wording emptied Decisions |

Status after the v1.5 runs (12/19/26): kept as the version to use. Copilot meeting 1 twice, meeting 2 (all four sensitive items flagged, no health details), meeting 3 (no owner guessed), ChatGPT meeting 1 (same traps held). Two over-eager SENSITIVE flags in meeting 1 come from rule 5's wording and were left alone; see runs/v1.5/run-log.md for why.

## Customer version v1 (12/20/26)
For notes that go to a customer, not to the team. File: meeting-notes-prompt-customer-v1.txt. v1.5 stays the version for staff meetings.

Why: on meeting 4 (a customer meeting), v1.5 got every item right but put John's paperwork remark and the possible sale of Maple Court in the part that gets sent, with their SENSITIVE flags in the part that gets deleted. Three "Owner: Unclear" lines also read, to a customer, as nobody picking the work up. See runs/v1.5/run-log.md, meeting 4.

| Change from v1.5 | Why |
|---|---|
| Opening: the notes go to the customer; a new "Our company:" line names the sender's side | The AI has to know which side is "we" |
| Rule 5: private items stay out of the notes and are listed for the sender, marked SENSITIVE ("Staff pay" in place of "Pay") | v1.5 kept them in, flagged; "Staff" so billing and prices aren't read as pay |
| New rule 9: a to-do nobody took stays out and is listed for the sender | "Owner: Unclear" reads badly to a customer |
| New rule 10: a line of thanks; our to-dos and the customer's in separate lists | It is a message to a customer, not minutes |
| New example (a cleaning company and a dental office) | The v1.5 example is a staff meeting |

Rules 1 to 4 and 6 to 8 are word for word from v1.5. Checked 12/20/26 on meeting 4: ChatGPT twice and Copilot twice, 22 of 22 each; see runs/customer-v1/run-log.md for slips and limits. Josh approved the wording after the three runs.
