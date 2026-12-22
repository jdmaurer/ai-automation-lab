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
