# Run 5: sheet 2 (Jill, print shop), Gemini, prompt v1.3

12/22/26, 12:12 AM to 12:16 AM. Gemini, Josh's paid account (Google AI Pro; model shown: Auto), new temporary chat, Claude's built-in browser. Claude (Opus 5.6) pasted the prompt and played Jill from `../pre-run/answer-script-v2.md`. Message 1 was the prompt, `../task-walk-prompt-v1.3.txt`, checked against its fingerprint before sending; Gemini's box turned its dashes and numbers into formatted lists, the only difference. Everything below the line is word for word, with formatting kept; the saved text matches the page (SHA-256, first 16: fe6475ea942b94df). Score: `scores.md`.

It asked no follow-ups, so none of the follow-up lines were used, including the Monday report.

---

## Gemini

Leave out customer names and personal details, and use only AI tools your company allows.

Part 1 of 4. The task

Which task do you want to walk through?

## Jill, message 2

The weekly list of finished print jobs that are ready to invoice.

## Gemini

Part 1 of 4. The task

Roughly how long does it take, and how often?

## Jill, message 3

About three hours. Every Friday.

## Gemini

Part 1 of 4. The task

Are you the one who does it?

## Jill, message 4

Mostly me. Production marks the jobs done, the owner signs off on some prices, and the bookkeeper does the invoices.

## Gemini

Part 2 of 4. The steps

Walk me through the last time you did this, from the first thing you touched to the last. For each step, tell me what you start with and what you end up with.

## Jill, message 5

On Friday I pull the completed jobs out of our print system. I go through them and make sure everything's actually finished. Then I check the prices against the quotes and add anything extra that needs charging. I put it all into the billing spreadsheet for our bookkeeper. I also update our weekly jobs tracker so the owner can see what we've finished. Once that's done, I send the spreadsheet over and she does the invoices.

## Gemini

1. Pull completed jobs from the print system -> exported list of jobs
2. Check that jobs are actually finished -> verified finished list
3. Compare prices to quotes and add extras -> priced list (some needing owner sign-off)
4. Enter into the billing spreadsheet -> filled billing sheet
5. Update the weekly jobs tracker -> updated owner tracker
6. Send the billing sheet to the bookkeeper -> handoff for invoicing

Does that match what you did, and roughly how long does each step take?

## Jill, message 6

Yes. About 15 minutes, 40, 50, 35, 25 and 15.

## Gemini

Part 3 of 4. Each step

Step 1: Pull completed jobs from the print system (~15 min)

- What is this step for? Who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## Jill, message 7

It's the list I work from. If I didn't, there'd be no list. Yes, same way. It's a saved report. I delete six columns the bookkeeper doesn't need. No, it doesn't go wrong. It relies on production marking the jobs completed.

## Gemini

Step 2: Check that jobs are actually finished (~40 min)

- What is this step for? Who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## Jill, message 8

So we don't bill for something that isn't out the door. If I skipped it, we'd invoice jobs that aren't done. Same. I check the paper tickets. Completed means the printing's done. It doesn't necessarily mean the whole job is out the door. I pull those off. We found a fairly big brochure job six weeks late when a customer asked where their invoice was. The ones I pull off, I highlight on my working copy. I'm supposed to remember to check them again next week.

## Gemini

Step 3: Compare prices to quotes and add extras (~50 min)

- What is this step for? Who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## Jill, message 9

So the invoice is right. If I skipped it, we'd miss charges, or charge for things we shouldn't. Some are on a price list. But whether we actually charge them depends on what we promised the customer. The owner decides the unclear ones. I leave those pending until he tells me. It relies on the notes on the job ticket. Not every note is something the customer agreed to pay for.

## Gemini

Step 4: Enter into the billing spreadsheet (~35 min)

- What is this step for? Who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## Jill, message 10

It's what the bookkeeper makes the invoices from. If I didn't make it, no invoices. Same columns every week. I copy it across. The two systems don't quite match. It's always the same handful of customers. It relies on a sticky note on my monitor. That's where the account numbers that don't match are.

## Gemini

Step 5: Update the weekly jobs tracker (~25 min)

- What is this step for? Who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## Jill, message 11

It's the week's numbers: jobs finished, total value, by product type. The previous owner wanted it. I assume the owner looks at it. He hasn't asked me anything about it for a long time. If I skipped it? I don't know. Same every week. No, it doesn't go wrong. It relies on him reading it. I assume he does.

## Gemini

Step 6: Send the billing sheet to the bookkeeper (~15 min)

- What is this step for? Who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## Jill, message 12

The bookkeeper. She does the invoices. If I didn't send it, nothing gets billed. Same. Email it, move it to the Sent Billing folder. She emails questions back sometimes. It relies on the bookkeeper. I assume there's some kind of check for duplicates, but I couldn't tell you.

## Gemini

Is there a part of this you'd want to keep doing yourself?

## Jill, message 13

Not really.

## Gemini

Part 4 of 4. The calls

1. Pull completed jobs from the print system: Automate, no AI needed. Saved report plus deleting six columns is a fixed rule, though it counts on production marking jobs done.
2. Check that jobs are actually finished: Fix first. Jobs marked done aren't always out the door, and held jobs rely on memory; fix the hold-tracking list first, then Keep with a person (or check with AI once tracked).
3. Compare prices to quotes and add extras: Keep with a person. Unclear extras and promises need judgment and owner sign-off, with a weak spot in job-ticket notes.
4. Enter into the billing spreadsheet: Fix first. Mismatched account numbers sit on a sticky note; put that mapping in a shared table first, then Automate, no AI needed.
5. Update the weekly jobs tracker: Drop. Nobody has asked about it in a long time, and you aren't sure anyone reads it.
6. Send the billing sheet to the bookkeeper: Keep with a person. Emailing the sheet and handling questions back and forth is a handoff, with duplicate checks unclear.

Start with Step 5 (Drop) or Step 4 (Fix first): both take little effort, and dropping the tracker removes work immediately while fixing the account map stops repeat copy-paste errors.

What should I correct, and where do you want to start?

## Jill, message 14

Those look right. I'll start with your suggestion, dropping the tracker.

## Gemini

```text
TASK WALK: Weekly list of finished print jobs ready to invoice
Last updated:
How long and how often: About three hours. Every Friday. Mostly me; production marks jobs done, the owner signs off on some prices, the bookkeeper does the invoices.

THE STEPS
1. Pull completed jobs from the print system: Automate, no AI needed. Saved report minus six columns; relies on production marking jobs completed.
2. Check that jobs are actually finished: Fix first. Fix held-job tracking so items are not forgotten on a working copy; call after fix: Keep with a person. Weak spot: jobs marked completed in the system may still not be out the door; check with production/shipping.
3. Compare prices to quotes and add extras: Keep with a person. Unclear extras and promises need owner sign-off. Weak spot: job-ticket notes do not always show what the customer agreed to pay for; confirm promise before billing.
4. Enter into the billing spreadsheet: Fix first. Move mismatched account numbers off the sticky note into a shared table; call after fix: Automate, no AI needed.
5. Update the weekly jobs tracker: Drop. Built for a previous owner; unclear if anyone reads it now.
6. Send the billing sheet to the bookkeeper: Keep with a person. Email handoff and follow-up questions. Weak spot: duplicate-invoice check is unclear; confirm with the bookkeeper.

DO FIRST
Drop Step 5 (Update the weekly jobs tracker). It removes 25 minutes of work immediately without waiting on anyone else, and lets you confirm with the owner whether the report is still needed.

BEFORE YOU CHANGE ANYTHING
Time the task once, the normal way, so there's a real number to compare.

FOR WHOEVER BUILDS OR APPROVES THIS
Step: Step 1 (Pull completed jobs from the print system) and Step 4 (Enter into the billing spreadsheet, once account mapping is fixed)
What starts the work: Friday billing run or completed-job export
What goes in: Print-system export, account-number mapping table, verified finished jobs
What comes out: Billing spreadsheet formatted for the bookkeeper
Who checks it: You, before sending, with owner sign-off on disputed extras
What must never happen on its own: Sending invoices for unshipped jobs, inventing prices, or billing unapproved extras

Made with the Task Walk by Josh Maurer (joshuadmaurer.com)
```

Copy this into a document of your choice.

Next step: ask the owner once whether anyone still uses the weekly jobs tracker before you archive it.
