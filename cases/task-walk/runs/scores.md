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
