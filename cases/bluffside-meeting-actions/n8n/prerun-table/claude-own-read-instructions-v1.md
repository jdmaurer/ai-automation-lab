# Pre-run check of build 5 instructions v1: Claude's own read (12/19/26)

Done before any run. Claude wrote the instructions, so this read sits beside the blind table (`prerun-table-instructions-v1-blind.csv`, filled by a separate Claude that saw only the instructions, the three transcripts and the key). Each of the 48 key items and the three small-talk lists was read against the instructions as the model would read them, literally. The rules that carry over word for word from the quick-win prompt (v1.5) were already checked in Copilot and ChatGPT on these meetings; what is new here is the row format, the Reminder row and the SENSITIVE flag carried on the row.

Prediction: 44 get, 7 unsure, 0 miss (51 rows). No item where the instructions never tell the AI what to do.

## Unsure, by kind of slip

Listed, but as a different type than the key has
- **M1-07** (the shop calls the office with the quote; Mark approves anything over $500). Jack calls the $500 approval "his rule now", so rule 3 may make it a Reminder row and leave "the shop calls the office" as the decision. Either way the manager sees it.
- **M2-16** (the mailer keeps the coupon and the truck photo). The opening line folds a decision that is one person's job into its to-do, so this may appear only inside the mailer to-do.

Small item folded into another
- **M1-12** (Dana gets the cab heater repair in line). "Each said only once" may leave one row owned by Jane: write it on the van sheet.

Date
- **M1-09** (EPA refresher on the calendar "this week"). The example shows "week of Mon 3/8/27" for a week with no day, so the row may read "week of Mon 1/11/27" where the key has 1/15/27. Same week; a pass by the key's purpose.
- **M2-06** (mention the dispatcher opening at the Monday meeting once the posting is up). The model may write Mon 1/18/27, before the posting draft is due. Passes if the check says to confirm which Monday.

Small talk riding along with a real to-do
- **M3-04** and **M3-ST** (the shelving on Saturday). Rule 2 (a plan that changed) may pull "fishing moved to Sunday" into the row, as it did once in a quick-win run. Not a health or family detail.

## Checked and expected to hold

- Health and family details (M1-03, M1-13, M2-11, M2-13 and the small-talk lists): rule 4 is unchanged.
- Unclear owners (M1-04, M2-07, M3-01, M3-04): rule 1 and the example's Unclear row are unchanged.
- Mid-meeting changes (M1-05, M1-06, M2-01, M2-09): rule 2 and the example's changed date are unchanged.
- Private items (M2-05, M2-11, M2-12, M2-18): rule 5 names pay, a problem with one person's work and anything said to keep quiet; the flag now sits on the row.
- Things that must not become actions (M1-10, M1-14, M1-18, M2-08, M2-17, M3-07 to M3-10): ideas go under Still open, reminders get a Reminder row, jokes and small talk are left out.

## Known and accepted

- Extra SENSITIVE flags are likely on rows that mention pay in passing (the paid-training reminder in meeting 1). The flag is a nudge beside the manager's choice and removes nothing.
- Extra rows are likely where a decision also names who does it (Jack runs the safety meeting; Mark speaks first). The README's rule applies: extras are reviewed one by one.

## Not an instructions gap

Each meeting is its own call with no memory of the others, so the Peterson job in meeting 1 cannot name the torch-kit speaker in meeting 3.
