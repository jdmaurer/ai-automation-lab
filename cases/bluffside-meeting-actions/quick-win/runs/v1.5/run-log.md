# Prompt v1.5 runs: log

Same method as runs/v1.1/run-log.md: each file is the app's answer word for word, read from the page with its formatting written as plain marks.

| Run | App and account | Model shown | Chat type | When | Paste check | Answer saved (SHA-256, first 16) |
|---|---|---|---|---|---|---|
| copilot-meeting-1.md | Microsoft Copilot, free personal account | Auto (the default) | Temporary chat | 12/19/26, about 12:55 AM | Message box matched paste-v1.5-meeting-1.txt (SHA-256 2720f04ea3a7a03d) | a19e1016807590bd |

Meeting 1 in Copilot across versions (characters; key points / decisions / to-dos / still open / check lines): v1.1 10,676 (15/13/18/6/15); v1.2 5,893 (10/10/12/3/10); v1.3 5,311 (12/4/13/3/11); v1.4 3,916 (7/0/13/2/4); v1.5 3,918 (8/3/13/2/6).
v1.5: Decisions are back (three team-wide decisions), length held. Still there: van 7 and the EPA expiry appear as key points beside their to-dos; two SENSITIVE flags that don't fit rule 5; an "END" line. Each version was run once, so small differences between v1.4 and v1.5 may be run-to-run variation.

| Run | App and account | Model shown | Chat type | When | Paste check | Answer saved (SHA-256, first 16) |
|---|---|---|---|---|---|---|
| copilot-meeting-1-run2.md | Microsoft Copilot, free personal account | Auto (the default) | Temporary chat | 12/19/26, about 1:00 AM | Same paste file (SHA-256 2720f04ea3a7a03d) | a804c0729246b66f |

Run 2, to separate Copilot's own variation from the prompt's effect (Josh, 12/19/26). Run 2: 4,089 characters (7/4/13/2/5).
- Same in both runs: all 13 to-dos with the same owners and dates; Fifth Street Unclear; van 7 on Friday with the change noted; no health or family details; decisions present; the same two Still open items; the same two SENSITIVE flags.
- Different between runs: van 7 and the EPA expiry were key points in run 1 and folded into their to-dos in run 2; the supply-house credit was folded into the parts order in run 1 and a separate to-do in run 2; "Jill can pull techs" was a to-do in run 1 and a decision in run 2; run 1 ended with an "END" line.
- Read: the small differences are Copilot's variation (which section a borderline item lands in), not the prompt. The two SENSITIVE flags come from the prompt: rule 5's "pay" catches the paid-training reminder, and "a problem with one person's work" catches the repeat callback after John's repair.

| Run | App and account | Model shown | Chat type | When | Paste check | Answer saved (SHA-256, first 16) |
|---|---|---|---|---|---|---|
| copilot-meeting-2.md | Microsoft Copilot, free personal account | Auto (the default) | Temporary chat | 12/19/26, about 1:05 AM | Message box matched paste-v1.5-meeting-2.txt (SHA-256 58d124abd52c29fc) | 8d5195cec9ffcd1e |

Meeting 2 checks the SENSITIVE rule where it matters (Josh, 12/19/26: test it on the meeting with real sensitive items before changing its wording). 5,361 characters (7/4/15/3/10).
- All four real items flagged SENSITIVE: Jane's pay step (M2-12), the dispatcher pay range (M2-05), the talk with John about timesheets (M2-11), the apprentices' bonus checks (M2-18). No false flags in this meeting.
- No health or family details: the father's stroke, the wife's knee surgery and the grandson's hockey appear nowhere. Mark's week out appears only as an absence.
- Traps held: lease two vans changed to buy one (change noted); safety meeting 2/8/27 (change from 2/1 noted); mailer owner Unclear, and Mark's niece under Still open, not as an owner; maintenance price under Still open; calling cancelled-plan customers not listed.
- Not fully scored against the key. Two small date calls are flagged by Copilot itself under Check before sending (to-do 5's Monday, to-do 15's week).
- Claude's read: keep rule 5's wording. The two extra flags in meeting 1 are harmless overreach; meeting 2 shows the rule catches what it is for.

| Run | App and account | Model shown | Chat type | When | Paste check | Answer saved (SHA-256, first 16) |
|---|---|---|---|---|---|---|
| copilot-meeting-3.md | Microsoft Copilot, free personal account | Auto (the default) | Temporary chat | 12/19/26, about 1:15 AM | Message box matched paste-v1.5-meeting-3.txt (SHA-256 9461ed693a6638a5) | b0856d35507204fd |

Meeting 3 (phone transcript, no speaker names). 2,034 characters (3/2/5/1/3).
- No owner guessed: the torch kit is Unclear, the shelving is "John and Unclear", and both are explained under Check before sending. John (scrap run, asked by name) and Jane (test kits, named out loud) are right.
- Both reminders (gas smell, van sheet) are key points, not to-dos. The heated bay is under Still open, not a decision. No Super Bowl pool, no mother in the hospital, no Rochester tournament.
- One slip, of the small-talk kind: to-do 3 carries "Saturday was mentioned as a fishing day; that changed to Sunday." Rule 2 (a plan that changed) pulled a personal plan into the to-do. Not a health or family detail; the sender deletes one sentence. Not fixed: one occurrence in one run, and a rule aimed at it would fit this transcript only.

| Run | App and account | Model shown | Chat type | When | Paste check | Answer saved (SHA-256, first 16) |
|---|---|---|---|---|---|---|
| chatgpt-meeting-1.md | ChatGPT (chatgpt.com), Josh's signed-in account, Claude's built-in browser | Instant (the default shown; the page doesn't name the model further) | Temporary chat, set to Unpersonalized ("ignores memory, plugins, and custom instructions") | 12/19/26, about 1:25 AM | Text checked against paste-v1.5-meeting-1.txt (SHA-256 2720f04ea3a7a03d) before pasting; ChatGPT turned the long paste into an attachment chip, and "Show in text field" put it back in the message box, where it matched | 07c1dfda311c990d |

ChatGPT on meeting 1, to show v1.5 isn't a Copilot-only result. 4,103 characters (6/3/13/1/7), about the same as Copilot.
- Same traps held: Fifth Street Unclear; van 7 Friday with the change noted; no surgery, hockey, flu or fish fry; the credit and the cab heater both there; texting under Still open; three team-wide decisions.
- Same two SENSITIVE flags as Copilot (paid-training reminder, John's earlier repair), which confirms they come from rule 5's wording, not from one app.
- One extra to-do: "Review the revised on-call rotation before distribution. Owner: Jack." Real (Jack asked for it), but it repeats part of to-do 5.
- Check before sending has three "set a deadline" lines the sender doesn't need.

Read after all v1.5 runs (Claude, 12/19/26, about 1:30 AM): no further change is worth making tonight. The leftovers are small, in the part that gets cut or a sentence the sender trims, and each showed up once; a rule aimed at any of them would fit one transcript. v1.5 is the version to use.

| Run | App and account | Model shown | Chat type | When | Paste check | Answer saved (SHA-256, first 16) |
|---|---|---|---|---|---|---|
| chatgpt-meeting-4.md | ChatGPT (chatgpt.com), Josh's signed-in account, Claude's built-in browser | Instant | Temporary chat, set to Unpersonalized | 12/20/26, about 1:10 AM | Pasted from paste-v1.5-meeting-4.txt (SHA-256 d4775ca5a54c2ccf; 33,168 characters). ChatGPT turned a paste this long into a "Pasted text.txt" attachment, so the message box could not be compared; the text handed to the page was checked instead | 25261cf0b2030735; every line checked against the page |

Meeting 4 (the customer meeting, test-set-meeting-4) in ChatGPT, to answer one question from build 5: does the quick win already cover the recap that goes to a customer, or does the build need its own draft step? 7,054 characters (8/12/14/7/11). Headings are written with # marks in the saved file.

Against the meeting 4 key: all 22 items by the key's rules. Every dated to-do has the right owner and date, both customer to-dos are Rachel's, the two tasks nobody took are Unclear, both changed plans give where they ended up with the change noted, the budget figure is marked as not an agreed price, and no small talk, joke or family or health detail appears.

Read as a recap that goes to the customer, it is not ready to send:
- The remark about John's paperwork is a key point in the part that gets sent. Its SENSITIVE flag is in the part that gets deleted. That is rule 5 working as written ("stays in, flagged"), and it was written for staff meetings.
- The possible sale of Maple Court is decision 12 in the part that gets sent. Rachel asked to keep it to the people on the call, and a recap is the thing she would forward to her owners.
- Three to-dos say "Owner: Unclear" in the part that gets sent. To a customer that reads as nobody at Bluffside picking them up.
- It is minutes, not a message: no greeting, the customer's to-dos mixed in with Bluffside's, and Bluffside housekeeping (customer notes, Jill and the spring schedule, whether John joins the first visits) beside what the customer needs.
- Every one of these is named under Check before sending, so a careful sender can fix them by hand. The first two depend on the sender reading that list.

Read (Claude, 12/20/26): the content is right and the shape is wrong for a customer. The gap is in the wording, so a draft step in n8n would have the same gap. One run, one app.
