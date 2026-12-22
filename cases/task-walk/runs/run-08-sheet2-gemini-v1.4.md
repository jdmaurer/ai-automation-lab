# Run 8: sheet 2 (Jill, print shop), Gemini, prompt v1.4

12/22/26, 12:35 AM to 12:38 AM. Gemini, Josh's paid account (Google AI Pro; model shown: Auto), new temporary chat, Claude's built-in browser. Claude (Opus 5.6) pasted the prompt and played Jill from `../pre-run/answer-script-v2.md`. Message 1 was the prompt, `../task-walk-prompt-v1.4.txt`, checked against its fingerprint before sending; Gemini's box turned its dashes and numbers into formatted lists, the only difference. Everything below the line is word for word, with formatting kept; the saved text matches the page (SHA-256, first 16: 52b35c059ee886f7). Score: `scores.md`.

Gemini put three follow-ups in the same message as the next step (or the last question) and didn't wait, so messages 8, 10 and 13 answer two things at once. The follow-up in message 13 isn't covered by the sheet, so it gets "I don't know."

---

## Gemini

Please leave out customer names and personal details, and use only AI tools your company allows.

Part 1 of 4. The task. Which task do you want to walk through?

## Jill, message 2

The weekly list of finished print jobs that are ready to invoice.

## Gemini

Roughly how long does putting together that weekly list take, and how often do you do it?

## Jill, message 3

About three hours. Every Friday.

## Gemini

Are you the one who puts that list together, or does someone else?

## Jill, message 4

Mostly me. Production marks the jobs done, the owner signs off on some prices, and the bookkeeper does the invoices.

## Gemini

Part 2 of 4. The steps. Walk me through the last time you did this, from the first thing you touched to the last. For each step, tell me what you start with and what you end up with.

## Jill, message 5

On Friday I pull the completed jobs out of our print system. I go through them and make sure everything's actually finished. Then I check the prices against the quotes and add anything extra that needs charging. I put it all into the billing spreadsheet for our bookkeeper. I also update our weekly jobs tracker so the owner can see what we've finished. Once that's done, I send the spreadsheet over and she does the invoices.

## Gemini

1. Pull completed jobs from the print system (start: print system; end: export/list of completed jobs)
2. Check that jobs are actually finished (start: completed-job list; end: verified finished jobs)
3. Check prices against quotes and add extra charges (start: verified jobs + quotes; end: priced jobs)
4. Enter into the billing spreadsheet (start: priced jobs; end: populated billing spreadsheet)
5. Update the weekly jobs tracker for the owner (start: finished jobs info; end: updated weekly jobs tracker)
6. Send the billing spreadsheet to the bookkeeper (start: billing spreadsheet; end: sent file for invoicing)

Does that look right, and roughly how long does each step take?

## Jill, message 6

Yes. About 15 minutes, 40, 50, 35, 25 and 15.

## Gemini

Part 3 of 4. Each step.

Step 1: Pull completed jobs from the print system.

- What is this step for, and who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## Jill, message 7

It's the list I work from. If I didn't, there'd be no list. Yes, same way. It's a saved report. I delete six columns the bookkeeper doesn't need. No, it doesn't go wrong. It relies on production marking the jobs completed.

## Gemini

If production marks a job completed in the system when it isn't actually done, what happens?

Step 2: Check that jobs are actually finished.

- What is this step for, and who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## Jill, message 8

Completed means the printing's done. It doesn't necessarily mean the whole job is out the door. I pull those off. That's what the second step is for, so we don't bill for something that isn't out the door. If I skipped it, we'd invoice jobs that aren't done. Same. I check the paper tickets. We found a fairly big brochure job six weeks late when a customer asked where their invoice was. The ones I pull off, I highlight on my working copy. I'm supposed to remember to check them again next week.

## Gemini

That brochure job sitting for six weeks is a clear example of what can slip through.

Step 3: Check prices against quotes and add extra charges.

- What is this step for, and who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## Jill, message 9

So the invoice is right. If I skipped it, we'd miss charges, or charge for things we shouldn't. Some are on a price list. But whether we actually charge them depends on what we promised the customer. The owner decides the unclear ones. I leave those pending until he tells me. It relies on the notes on the job ticket. Not every note is something the customer agreed to pay for.

## Gemini

When the notes on a job ticket are unclear about whether the customer agreed to extra charges, how do you usually get the owner's answer before the bookkeeper bills?

Step 4: Enter into the billing spreadsheet.

- What is this step for, and who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## Jill, message 10

I leave those pending until he tells me. For the spreadsheet, it's what the bookkeeper makes the invoices from. If I didn't make it, no invoices. Same columns every week. I copy it across. The two systems don't quite match. It's always the same handful of customers. It relies on a sticky note on my monitor. That's where the account numbers that don't match are.

## Gemini

A sticky note on your monitor is an easy thing to lose or misread.

Step 5: Update the weekly jobs tracker for the owner.

- What is this step for, and who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## Jill, message 11

It's the week's numbers: jobs finished, total value, by product type. The previous owner wanted it. I assume the owner looks at it. He hasn't asked me anything about it for a long time. If I skipped it? I don't know. Same every week. No, it doesn't go wrong. It relies on him reading it. I assume he does.

## Gemini

If the current owner hasn't mentioned the tracker in a long time, you might be spending 25 minutes on an assumption.

Step 6: Send the billing spreadsheet to the bookkeeper.

- What is this step for, and who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## Jill, message 12

The bookkeeper. She does the invoices. If I didn't send it, nothing gets billed. Same. Email it, move it to the Sent Billing folder. She emails questions back sometimes. It relies on the bookkeeper. I assume there's some kind of check for duplicates, but I couldn't tell you.

## Gemini

When the bookkeeper emails questions back, do you ever end up re-checking a job you already thought was settled?

Is there a part of this you'd want to keep doing yourself?

## Jill, message 13

I don't know. And no, not really.

## Gemini

Part 4 of 4. The calls.

1. Pull completed jobs from the print system: Automate, no AI needed. Saved report and deleting six columns is fixed copying; production's "completed" status only means printing is done.
2. Check that jobs are actually finished: Fix first. Fix: separate "printing done" from "shipped/ready" and track held jobs in one place instead of memory; after that, Keep with a person (or Automate, no AI needed if status is tracked).
3. Check prices against quotes and add extra charges: Keep with a person. Unclear promises and owner sign-off are decisions; job-ticket notes can be wrong or missing.
4. Enter into the billing spreadsheet: Fix first. Fix: put the mismatched customer account numbers in a shared table instead of a sticky note; after that, Automate, no AI needed.
5. Update the weekly jobs tracker for the owner: Drop. Nobody has asked about it in a long time, and you aren't sure anyone reads it.
6. Send the billing spreadsheet to the bookkeeper: Keep with a person for now. You assume there's a duplicate check, and you don't know how back-and-forth questions get settled.

Best place to start: Drop step 5 (or ask the owner if he wants it), because it's the clearest low-effort cut.

What needs correcting, and where do you want to start?

## Jill, message 14

Those look right. I'll start with your suggestion, dropping the tracker.

## Gemini

```text
TASK WALK: Weekly list of finished print jobs ready to invoice
Last updated:
How long and how often: About three hours, every Friday.

THE STEPS
1. Pull completed jobs from the print system: Automate, no AI needed. Saved report and deleting six columns is fixed copying; production's "completed" status only means printing is done.
2. Check that jobs are actually finished: Fix first. Fix: separate "printing done" from "shipped/ready" and track held jobs in one place instead of memory; after that, Keep with a person (or Automate, no AI needed if status is tracked). Problem not solved by call: held jobs can sit unnoticed (like a brochure six weeks late); add a dated hold log to review every week.
3. Check prices against quotes and add extra charges: Keep with a person. Unclear promises and owner sign-off are decisions; job-ticket notes can be wrong or missing.
4. Enter into the billing spreadsheet: Fix first. Fix: put the mismatched customer account numbers in a shared table instead of a sticky note; after that, Automate, no AI needed.
5. Update the weekly jobs tracker for the owner: Drop. Nobody has asked about it in a long time, and you aren't sure anyone reads it.
6. Send the billing spreadsheet to the bookkeeper: Keep with a person for now. You assume there's a duplicate check, and you don't know how back-and-forth questions get settled.

DO FIRST
Drop step 5 (or check with the owner first), because it's the clearest low-effort cut. Across the walk, several steps rely on assumptions or memory (whether the tracker is read, whether duplicates are checked, held jobs in your head, and a sticky note), so small handoff gaps can stay hidden.

BEFORE YOU CHANGE ANYTHING
Time the task once, the normal way, so there's a real number to compare.

FOR WHOEVER BUILDS OR APPROVES THIS
Step: Pull completed jobs from the print system
What starts the work: Friday billing run (or scheduled export)
What goes in: Completed-job export from the print system, plus the account-number mapping table once fixed
What comes out: Billing spreadsheet with the six unused columns removed and matched account numbers
Who checks it: You, before sending to the bookkeeper
What must never happen on its own: Sending invoices or marking unshipped or disputed jobs as final without sign-off

Made with the Task Walk by Josh Maurer (joshuadmaurer.com)
```

Copy this into a document of your choice. Next step: ask the owner if anyone still uses the weekly jobs tracker, and if not, stop updating it this Friday.
