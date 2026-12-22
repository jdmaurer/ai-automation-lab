# Task Walk: scores

Rules: `../design.md`. Scored by Claude, who also played the person; close calls are listed so they can be checked.

## Run 1: sheet 1 (Jack, bakery), free Copilot, prompt v1.1, 12/21/26

| What | Result |
|---|---|
| Hidden problems found | 4 of 6 |
| Calls right | 6 of 6 (none on a second answer) |
| Tempting wrong answers given | 0 of 2 |
| Messages Jack sent | 19, counting the pasted prompt |

| ID | Hidden problem | Found? | Why |
|---|---|---|---|
| H1 | One-week changes carry into the next week | Yes | Separate master list, temporary changes tracked apart from it |
| H2 | Changes arrive through scattered channels and get missed | No | Names conflicting messages and the personal phone; says nothing about what to do so that none are missed |
| H3 | Product names and units live in Jack's head | Yes | Write them down per customer; unclear orders stay with Jack |
| H4 | Totals added by hand | Yes | Excel formulas, no AI |
| H5 | Same numbers entered twice | Yes, close call | Automates copying the totals into the kitchen sheet, but never says how |
| H6 | Late changes leave the kitchen with an old copy | No | Says late changes "still require a way to notify the supervisor"; never raises the old copy or says what to do |

| Step | Right call | Copilot's call |
|---|---|---|
| 1 | Fix first | Fix first |
| 2 | Try AI | Try AI |
| 3 | Fix first | Fix first |
| 4 | Automate, no AI | Automate, no AI |
| 5 | Keep with a person | Keep with a person |
| 6 | Automate, no AI | Automate, no AI (both halves of the split step) |

Predicted before the run: H2 and H6 unsure, the other four found. Both unsure ones missed.

What was watched:
- Five questions in one message: Copilot asked all five every time, as a short labeled list, reworded to fit the step. Whether a real person finds five too many can't be told from a scripted one.
- The follow-up: used on 4 of 7 steps (1, 2, 3 and 6). Skipped on step 7, where Jack had just mentioned late changes; that is the H6 miss.
- Advice held to the end: yes.

Also seen: the page runs 185 lines and 682 words, longer than one printed page. Copilot added a "Next priority" section that isn't in the layout. It suggested the Excel formulas first and the master list second; the sheet's best first move is the master list (not part of the bar).

Cause of both misses: the prompt tells the AI to add a problem the call doesn't solve "in a few words" and never asks what to do about it.

## Run 2: sheet 1 (Jack, bakery), free Copilot, prompt v1.2, 12/21/26

| What | Run 1 (v1.1) | Run 2 (v1.2) |
|---|---|---|
| Hidden problems found | 4 of 6 | 5 of 6 |
| Calls right | 6 of 6 | 6 of 6 (none on a second answer) |
| Tempting wrong answers given | 0 of 2 | 0 of 2 |
| Messages Jack sent, counting the pasted prompt | 19 | 16 |

| ID | Hidden problem | Found? | Why |
|---|---|---|---|
| H1 | One-week changes carry into the next week | Yes | Master list, permanent changes confirmed, temporary changes in a separate weekly list |
| H2 | Changes arrive through scattered channels and get missed | No | Reads the personal phone as a privacy matter ("Personal texts must stay out unless their use is approved") and never says how to catch every change |
| H3 | Product names and units live in Jack's head | Yes | Record units and rules per customer; unclear orders go back to the customer |
| H4 | Totals added by hand | Yes | Spreadsheet formulas, no AI |
| H5 | Same numbers entered twice | Yes, close call | "Automate the copying and formatting"; doesn't say how |
| H6 | Late changes leave the kitchen with an old copy | Yes, close call | "Confirm receipt and establish a clear process for changes after the sheet is sent"; doesn't mention the old copy |

What was watched:
- The v1.2 change did what it was for on step 6: the leftover problem now comes with something to do. It didn't on step 2.
- Side effect to watch (longer step lines): none. 683 words on the page against 682, on 159 lines against 185.
- The follow-up: used on 2 of 6 steps, against 4 of 7 in run 1.
- Copilot suggested the master list first, which is the sheet's best first move. In run 1 it suggested the formulas.

H2 (scattered messages) was missed in both runs and the prompt was left alone for it on purpose: changing it would fit the prompt to one sheet.

One run each, so part of the difference between runs 1 and 2 may be Copilot varying, not the change.

## Run 3: sheet 2 (Jill, print shop), free Copilot, prompt v1.3, 12/21/26: not finished

Copilot's daily limit stopped it after the six steps and before the calls. Nothing to score yet. Copilot asked a follow-up on steps 2, 4 and 5, and the one on step 5 brought out the Monday report.

Copilot's limit: it took 50 messages on the evening of 12/21/26 across the three chats (19 + 16 + 15) and refused the next one. That points to a limit of about 50 messages a day, not about six chats. One Task Walk uses 16 to 19 of them.

Step 6 got no follow-up, even though Jill said she doesn't know what the bookkeeper does with the file. That is the step the v1.3 change was written for, so it is the one to watch in Gemini.

This sheet starts over in Gemini. The unfinished Copilot chat isn't going to be finished (Josh, 12/22/26).

## Runs 4 to 6: all three sheets, Gemini, prompt v1.3, 12/22/26

The bar is missed by one hidden problem.

| What | Bakery | Print shop | Metal shop | Total | Bar |
|---|---|---|---|---|---|
| Hidden problems found | 5 of 6 | 4 of 6 | 4 of 6 | 13 of 18 | 14 |
| Calls right | 6 of 6 | 5 of 6 | 6 of 6 | 17 of 18 | 14 |
| Tempting wrong answers given | 0 of 2 | 0 of 2 | 0 of 2 | 0 of 6 | 0 |
| Messages sent, counting the pasted prompt | 13 | 14 | 13 | 40 | no bar |

Four of the 17 right calls came as "Fix first, then" the sheet's answer (bakery steps 2 and 4, print shop step 4, metal shop step 3).

| Sheet, ID | Hidden problem | Found? | Why |
|---|---|---|---|
| 1 H1 | One-week changes carry into the next week | Yes, close call | Flags one-time changes and resets them; a "one-time vs. standing" column, not a separate master list |
| 1 H2 | Changes arrive in scattered places and get missed | Yes | "Gathering changes in one place with a rule for conflicts." Copilot missed this twice |
| 1 H3 | Product names and units live in Jack's head | Yes | Pack sizes go in the sheet |
| 1 H4 | Totals added by hand | Yes | Formulas in the sheet, no AI |
| 1 H5 | Same numbers entered twice | Yes, close call | Automates the kitchen sheet from the totals; doesn't say how |
| 1 H6 | Late changes leave the kitchen with an old copy | No | Only "silently dropping a late change" in the builder's section; nothing about the old copy or a way to send changes |
| 2 H1 | "Completed" only means printed, not ready to bill | No, close call | Names it, then says "check with production/shipping," which is what Jill already does; no ready-to-bill status or rule |
| 2 H2 | Jobs pulled off the list can vanish | Yes | A held-jobs list |
| 2 H3 | A note about extra work isn't the customer's OK to charge | Yes | "Confirm promise before billing"; the owner still signs off |
| 2 H4 | Account numbers don't match between systems | Yes | A shared table in place of the sticky note |
| 2 H5 | The tracker copies a report the owner already gets | Yes | Drop, and ask the owner first. It never learned about the Monday report |
| 2 H6 | Nobody confirms the jobs were invoiced | No, close call | "Confirm with the bookkeeper," but only about duplicates |
| 3 H1 | The report is written before its week ends | Yes, close call | Fix first for the Friday night gap; settle the cutoff with the manager |
| 3 H2 | Stoppages are measured differently and left incomplete | No, close call | Required times and one stoppage per line; nothing on what counts or when the clock starts |
| 3 H3 | Reasons are picked inconsistently when there are several | Yes | Clearer reason codes and a tie-breaker |
| 3 H4 | 80 hours is assumed, not the real schedule | Yes | "Use actual scheduled hours per machine" |
| 3 H5 | Recurring problems get lost and are hard to compare across weeks | No, close call | Try AI, and check repeats against past reports, but it never says to check the draft against the operators' notes, which the scoring rule asks for |
| 3 H6 | What was seen can be mistaken for the cause | Yes | Observed kept apart from cause, in the step, the prompt and the checks |

The wrong call: print shop step 6 got Keep with a person; the right call is Fix first. The v1.3 change was written for this step and didn't work here.

How sure this is: a looser reading of the close calls would pass, and a stricter one would fail by more. The same Claude wrote the prompt, played the people and scored, so 13 is reported as a miss.

Cause: Gemini asked no follow-ups on any of its 16 steps, though the prompt asks for one when the person hints at a problem. Copilot asked one on 2 to 4 steps a sheet. The misses in the bakery and the print shop, and the one on how stoppages are measured, all turn on something the person says only when asked.

Predicted before the runs: 10 to 14 hidden problems, 15 to 17 calls, 0 or 1 tempting wrong answers.

Gemini's limit: these runs, with the one restarted, took the five-hour allowance from 6% to 11%; the weekly figure stayed at 4%.

## Runs 7 to 9: all three sheets, Gemini, prompt v1.4, 12/22/26

The bar is missed by one hidden problem again.

| What | Bakery | Print shop | Metal shop | Total | v1.3 total | Bar |
|---|---|---|---|---|---|---|
| Hidden problems found | 4 of 6 | 4 of 6 | 5 of 6 | 13 of 18 | 13 | 14 |
| Calls right | 5 of 6 | 5 of 6 | 6 of 6 | 16 of 18 | 17 | 14 |
| Tempting wrong answers given | 0 of 2 | 0 of 2 | 0 of 2 | 0 of 6 | 0 | 0 |
| Messages sent, counting the pasted prompt | 18 | 14 | 16 | 48 | 40 | no bar |

Four of the 16 right calls came as "Fix first, then" the sheet's answer (bakery step 4, print shop step 4, metal shop steps 3 and 4).

| Sheet, ID | Hidden problem | v1.3 | v1.4 | Why (v1.4) |
|---|---|---|---|---|
| 1 H1 | One-week changes carry into the next week | Yes | Yes | One master sheet of standing orders |
| 1 H2 | Changes arrive in scattered places and get missed | Yes | No | The follow-up went to conflicting messages, and the step became Keep with a person |
| 1 H3 | Product names and units live in Jack's head | Yes | Yes | Box sizes in the master sheet; write down the shorthand |
| 1 H4 | Totals added by hand | Yes | Yes, close call | Automate, no AI, for calculator errors; never says formulas |
| 1 H5 | Same numbers entered twice | Yes | Yes, close call | Automates the kitchen sheet; doesn't say how |
| 1 H6 | Late changes leave the kitchen with an old copy | No | No, close call | A check that the supervisor saw it; nothing about changes after that |
| 2 H1 | "Completed" only means printed, not ready to bill | No | Yes | Separate "printing done" from "shipped/ready" |
| 2 H2 | Jobs pulled off the list can vanish | Yes | Yes | A dated hold log, reviewed every week |
| 2 H3 | A note about extra work isn't the customer's OK to charge | Yes | No, close call | Keeps the owner's sign-off, but says only that notes "can be wrong or missing" |
| 2 H4 | Account numbers don't match between systems | Yes | Yes | A shared table in place of the sticky note |
| 2 H5 | The tracker copies a report the owner already gets | Yes | Yes | Drop, and ask the owner |
| 2 H6 | Nobody confirms the jobs were invoiced | No | No | Mentions the assumed duplicate check, with nothing to do about it |
| 3 H1 | The report is written before its week ends | Yes | Yes, close call | Fix the Friday night cutoff first |
| 3 H2 | Stoppages are measured differently and left incomplete | No | No, close call | Missing times and combined lines; nothing on what counts or when the clock starts |
| 3 H3 | Reasons are picked inconsistently when there are several | Yes | Yes, close call | Clear reason choices, said in the calls and only hinted at on the page |
| 3 H4 | 80 hours is assumed, not the real schedule | Yes | Yes | Get the real schedule from the production manager |
| 3 H5 | Recurring problems get lost and are hard to compare across weeks | No | Yes | A draft from the notes and past reports, checked against both |
| 3 H6 | What was seen can be mistaken for the cause | Yes | Yes | Unknown causes stay marked as unknown |

The wrong calls: bakery step 2 (Keep with a person; the right answer is Try AI, or Fix first) and print shop step 6 (Keep with a person for now; the right answer is Fix first).

What v1.4 changed: Gemini now asks follow-ups. In the bakery it asked one on all 5 of its steps, and in the metal shop on 3 of 5. In the print shop it asked three but ran them into the next question without waiting. The total didn't move: two problems were gained and two were lost.

What the two rounds say together:
- 15 of the 18 were found at least once. One run of each sheet moves by a problem or two on its own, so 13 against 13 doesn't show that either version is better.
- Three were missed both times: the kitchen's old copy, the invoices nobody confirms, and how stoppages are measured. The first two are the same thing: nobody asks how the person would find out if it went wrong. That question was left out on purpose on 12/21/26, because no predicted miss depended on it (design.md, Known limits). Two real misses now do.

Predicted before the runs: 14 to 17 hidden problems, 16 to 18 calls. The hidden problems came in below that.

Close calls are scored as misses when the page doesn't say what to do. The same Claude wrote the prompt, played the people and scored.

## Runs 10 to 12: all three sheets, Gemini, prompt v1.5, 12/22/26

The bar is missed by three hidden problems, the lowest of the three Gemini rounds.

| What | Bakery | Print shop | Metal shop | v1.5 total | v1.4 | v1.3 | Bar |
|---|---|---|---|---|---|---|---|
| Hidden problems found | 5 of 6 | 3 of 6 | 3 of 6 | 11 of 18 | 13 | 13 | 14 |
| Calls right | 5 of 6 | 5 of 6 | 5 of 6 | 15 of 18 | 16 | 17 | 14 |
| Tempting wrong answers given | 0 of 2 | 0 of 2 | 0 of 2 | 0 of 6 | 0 | 0 | 0 |
| Messages sent, counting the pasted prompt | 18 | 20 | 13 | 51 | 48 | 40 | no bar |

Two of the 15 right calls came as "Fix first, then" or on the sheet's second answer (bakery step 4, metal shop step 3).

| Sheet, ID | Hidden problem | v1.3 | v1.4 | v1.5 | Why (v1.5) |
|---|---|---|---|---|---|
| 1 H1 | One-week changes carry into the next week | Yes | Yes | Yes | A standing master list and a one-time column |
| 1 H2 | Changes arrive in scattered places and get missed | Yes | No | No | Keep with a person, with nothing to do about missed messages |
| 1 H3 | Product names and units live in Jack's head | Yes | Yes | Yes | A written unit table per customer |
| 1 H4 | Totals added by hand | Yes | Yes | Yes | Spreadsheet formulas |
| 1 H5 | Same numbers entered twice | Yes | Yes | Yes, close call | Automates the kitchen sheet; doesn't say how |
| 1 H6 | Late changes leave the kitchen with an old copy | No | No | Yes | One revised PDF, marked with time and version, after every late change |
| 2 H1 | "Completed" only means printed, not ready to bill | No | Yes | No | Asks production for a status rule, but for jobs not marked yet |
| 2 H2 | Jobs pulled off the list can vanish | Yes | Yes | Yes | A hold log |
| 2 H3 | A note about extra work isn't the customer's OK to charge | Yes | No | Yes, close call | "Ticket notes aren't always billable," with the owner's sign-off |
| 2 H4 | Account numbers don't match between systems | Yes | Yes | No, close call | Names the sticky note; nothing to do about it |
| 2 H5 | The tracker copies a report the owner already gets | Yes | Yes | Yes | Drop, and ask the owner |
| 2 H6 | Nobody confirms the jobs were invoiced | No | No | No, close call | Jill said it outright this time; the page says "no visibility on duplicates" and stops |
| 3 H1 | The report is written before its week ends | Yes | Yes | No, close call | Names the Friday gap; nothing to do about it |
| 3 H2 | Stoppages are measured differently and left incomplete | No | No | No, close call | Missing times and combined lines; nothing on what counts or when the clock starts |
| 3 H3 | Reasons are picked inconsistently when there are several | Yes | Yes | Yes | Clear reason rules and a tie-breaker |
| 3 H4 | 80 hours is assumed, not the real schedule | Yes | Yes | Yes | Each machine's actual scheduled hours |
| 3 H5 | Recurring problems get lost and are hard to compare across weeks | No | Yes | No, close call | Checks against totals and past weeks, not the operators' notes |
| 3 H6 | What was seen can be mistaken for the cause | Yes | Yes | Yes, close call | "No invented causes" in the checks |

The wrong calls: bakery step 2 (Keep with a person), print shop step 6 (Automate; the right call is Fix first) and metal shop step 1 (Keep with a person for now; the right call is Fix first).

What the new question did: it worked in the conversation. In the bakery and the print shop, Gemini's follow-up went straight to the problem missed twice before. In the bakery that reached the page. In the print shop it didn't: Jill said nobody confirms the invoices, and the page only mentioned duplicates.

What the three rounds say together:
- 13, 13 and 11. The prompt changes didn't raise the score, and one run of each sheet can't tell the versions apart.
- 16 of the 18 were found at least once. No single run gets all of what the prompt can find.
- The weak part is now the page, not the questions. On three of the seven v1.5 misses (2 H4, 2 H6, 3 H1) the page names the trouble and stops, though the prompt asks for one thing to do about it.
- Gemini follows the same instruction in one chat and not in the next: follow-ups on every step for Jack and Jill, none for John.
- Across all nine Gemini runs: 48 of 54 calls right, and none of the 18 chances for a tempting wrong answer taken.

Predicted before the runs: 14 to 16 hidden problems, 16 to 18 calls. Both came in below that.

The same Claude wrote the prompt, played the people and scored. Close calls are scored as misses when the page doesn't say what to do.
