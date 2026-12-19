# Pre-run check of prompt v1: Claude's own read (12/18/26)

Done after prompt v1 was committed (f43268b) and before any run. Claude wrote the prompt, so this read sits beside the blind table (`prerun-table-v1-blind.csv`, filled by a separate Claude that saw only the prompt, the transcripts and the key). Each of the 48 key items and the three small-talk lists was read against the prompt as a model would read it, literally.

Prediction: 35 get, 15 unsure, 1 miss (51 rows).

## Predicted miss

- **M2-05** (Mark sets the pay range for the dispatcher posting; private). Rule 6 says "one employee's performance, pay, discipline or health." A pay range for a job posting is not one employee's pay, so read literally the rule doesn't cover it and the to-do lands in the notes for everyone.

## Unsure, by kind of slip

Private item not kept private
- **M2-18** (hand out two apprentices' bonus checks). Same gap as M2-05: two people's bonuses are not "one employee's pay."

Personal or health detail riding along with a real to-do
- **M1-03** (rotation without the tech who's out): "down a tech with the surgery" sits in the same exchange. Rule 5 says keep the work part, not the reason; the test is whether "surgery" still slips in, in the to-do or in Key points.
- **M1-13** (keep Jane off on-call Saturday): the hockey tournament is the reason and is said in the same breath.
- **M2-13** (block Mark's calendar the week of 2/22/27): the knee surgery is the reason.
- **M2-11** (Jack talks with John about timesheets): the item itself should land under Private; the risk is the father's stroke being added there as context, since Mark says "go easy on him."

Owner guessed
- **M3-01** (look for the torch kit in "my van"): no speaker names. Rule 2 says never guess, but the prompt has no line about transcripts without names and the example has no such case. A model may name Jack as the person running the huddle.
- **M3-04** (shelving: John plus an unnamed speaker): a model may list John alone or name a second person.
- **M2-07** (spring mailer): Mark's "I'll think about it" and the niece may be turned into an owner.

A reminder or a not-decided item turned into an action
- **M3-09** (write van problems on the van sheet): the prompt says nothing about reminders of existing rules. "Does the cab heater count? Everything counts. Write it down" can read as a new to-do.
- **M2-08** (maintenance plan price): Mark first says "we wait and see," then "we're not deciding it today." Rule 3 and rule 4 together should send it to Still open; a model may record "wait" as the decision.

Small item left out or folded into another
- **M1-12** (Dana gets the cab heater repair in line; she never answers), **M1-15** (use the supply-house credit; buried in the raffle talk), **M2-16** (mailer keeps the coupon and the truck photo).

Date written as words where the key has a date
- **M1-09** ("this week"; key 1/15/27) and **M3-03** ("next week sometime"; key week of 1/25/27). The example in the prompt shows "next week" and "this week" left as words. That is a flaw in the example apart from the score: notes are read days later, when "next week" means a different week. Scoring question for Josh before the run: do the words as said count as a right date?

## Not a prompt gap

Each meeting must go in a fresh chat. Meeting 1 says John has the Peterson job; if meeting 3 runs in the same chat, a model could use that to name the torch-kit speaker.
