# Run 6: sheet 3 (John, metal shop), Gemini, prompt v1.3

12/22/26, 12:17 AM to 12:21 AM. Gemini, Josh's paid account (Google AI Pro; model shown: Auto), new temporary chat, Claude's built-in browser. Claude (Opus 5.6) pasted the prompt and played John from `../pre-run/answer-script-v2.md`. Message 1 was the prompt, `../task-walk-prompt-v1.3.txt`, checked against its fingerprint before sending; Gemini's box turned its dashes and numbers into formatted lists, the only difference. Everything below the line is word for word, with formatting kept; the saved text matches the page (SHA-256, first 16: e2d2c1334bd3e8fb). Score: `scores.md`.

A first try stopped on John's second message with a Gemini error ("I seem to be encountering an error"), before any of the steps, so the sheet was started over in a new chat. Gemini put the sheet's steps 2 and 3 (type it in, sort by reason) into one step, so John gave both answers in message 8 and one time for both (100 minutes). It asked no follow-ups. Small additions to the script's wording, to make the answers read as sentences: "where it goes wrong" in message 7, "Just those go wrong" in message 8, and "The hard part is" in message 10.

---

## Gemini

Part 1 of 4: The Task.

Privacy check: leave out customer names and personal details, and use only AI tools your company allows.

Which task do you want to walk through?

## John, message 2

The weekly downtime report.

## Gemini

Part 1 of 4: The Task.

Roughly how long does it take to put together, and how often do you do it?

## John, message 3

About three and a half hours. Every week.

## Gemini

Part 1 of 4: The Task.

Are you the one who puts it together?

## John, message 4

The report's mine. The operators write down the stoppages.

## Gemini

Part 2 of 4: The Steps.

Walk me through the last time you did this, from the first thing you touched to the last. For each step, tell me what you start with and what you end up with.

## John, message 5

We write down anything that stops a machine for more than a few minutes. On Friday I collect the sheets from both shifts. I put the downtime into Excel and sort it into the different reasons we use. Then I work out which machines lost the most time. I write a few paragraphs about what kept happening and what might need looking at. I send it to the production manager before I leave. It's mostly just getting everything off paper and making it readable.

## Gemini

1. Collect paper stoppage sheets from both shifts (start: blank/filled shift sheets -> end: full stack of sheets).
2. Enter downtime into Excel and sort by reason code (start: paper sheets -> end: sorted Excel table).
3. Calculate which machines lost the most time (start: sorted Excel table -> end: machine totals/ranking).
4. Write short paragraphs on repeat issues and possible causes (start: totals and notes -> end: draft summary).
5. Send the report to the production manager (start: draft summary -> end: sent report).

Does this list match what you do, and roughly how long does each step take?

## John, message 6

Yes. About 20 minutes, 100, 25, 50 and 15.

## Gemini

Part 3 of 4: Each Step.

Step 1: Collect paper stoppage sheets from both shifts (~20 minutes).

- What is this step for, and who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## John, message 7

Gets the week's stoppages in one place. For the report. If I skipped it, no report. Same. Friday afternoon. Friday night's where it goes wrong. I'm usually gone before second shift starts on Friday. Anything that happens after that is supposed to go into the next one. It counts on the operators writing them down.

## Gemini

Step 2: Enter downtime into Excel and sort by reason code (~100 minutes).

- What is this step for, and who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## John, message 8

Gets it off paper so I can add it up. If I skipped it, can't do the totals. Yeah. I type them in. Some guys leave the time off, or put a few things on one line. It counts on what the operators wrote, and they don't all write it the same way. If I saw it happen I fill the time in. Otherwise I ask or leave it blank. Then the reasons. So we can total by reason. The manager looks at that. If I skipped it, no totals by reason. Most of the time it's clear. There are ones where you could put it under two or three different things. I pick the closest one. Just those go wrong. It counts on me picking. When it could be two things I go with whichever seems biggest.

## Gemini

Step 3: Calculate which machines lost the most time (~25 minutes).

- What is this step for, and who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## John, message 9

Shows where the time went. For the manager. If I skipped it, he wouldn't know where to look. Same. Filters, copy the sums into the summary, then the percent of scheduled hours. No, it doesn't go wrong. I just use 80. That's a normal week. There are machines that don't run every shift, though.

## Gemini

Step 4: Write short paragraphs on repeat issues and possible causes (~50 minutes).

- What is this step for, and who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## John, message 10

Tells the manager what kept happening. He picks Monday's topics from it. If I skipped it, he'd just have numbers. Same routine. I read the notes and the summary and write three to five paragraphs. The hard part is trying to turn fifty little notes into something that makes sense. And remembering whether we've seen the same thing before. It counts on my memory of the old reports.

## Gemini

Step 5: Send the report to the production manager (~15 minutes).

- What is this step for, and who uses what it produces?
- What would happen if you skipped it?
- Do you do it the same way every time? Is that written down, or is it in your head?
- Where does it go wrong, or wait on someone?
- What does this step count on that might be wrong: what you're handed, a guess, a rule of thumb, or someone's memory?

## John, message 11

The manager. Monday meeting, and whether maintenance looks at a machine. If I skipped it, he wouldn't get it. Same. Read it over, email it. He asks me what's causing something sometimes. I know what we saw. Not always why. What does it count on? Nothing. It's what we saw happen. Sometimes we know why, sometimes maintenance has to figure that out.

## Gemini

Is there a part of this you'd want to keep doing yourself?

## John, message 12

No.

## Gemini

Part 4 of 4: The Calls.

1. Collect paper stoppage sheets: Fix first (inconsistent operator notes and Friday night cutoff). Once fixed: Keep with a person (or Automate, no AI needed).
2. Enter downtime into Excel and sort by reason code: Fix first (missing times, multi-issue lines, and reason-code guessing). Once fixed: Try AI (or Automate, no AI needed).
3. Calculate which machines lost the most time: Automate, no AI needed (fixed math from Excel totals; weak spot: 80-hour rule doesn't fit part-time machines).
4. Write short paragraphs on repeat issues and possible causes: Try AI (summarizing notes into a draft; depends on Step 2 being fixed first).
5. Send the report to the production manager: Keep with a person (human review before it goes out).

Start with Step 2 (fix the reason-code/entry mess) or Step 3 (use actual scheduled hours per machine instead of 80)—they clear up the biggest headaches with the least setup.

Anything here you want to correct, and where do you want to start?

## John, message 13

Those look right. I'll start with your suggestion, fixing the reason codes and entries in Step 2.

## Gemini

```text
TASK WALK: Weekly downtime report
Last updated:
How long and how often: About 3.5 hours, every week

THE STEPS
1. Collect paper stoppage sheets: Fix first. Operators write notes differently and Friday night stops happen after you leave; once fixed, Keep with a person. Weak spot on handoff: missing Friday night entries; check the cutoff rule with the manager.
2. Enter downtime into Excel and sort by reason code: Fix first. Missing times, multiple issues on one line, and guessing reason codes; once fixed, Try AI (or a plain rule).
3. Calculate which machines lost the most time: Automate, no AI needed. Fixed math from Excel totals; weak spot: 80-hour rule doesn't fit part-time machines; use actual scheduled hours per machine.
4. Write short paragraphs on repeat issues and possible causes: Try AI. Summarizing notes into a draft; depends on Step 2 being fixed first.
5. Send the report to the production manager: Keep with a person. Review the report and email it so you can flag what's observed vs. what needs maintenance.

DO FIRST
Fix Step 2 (clearer reason codes, one issue per line, and required times) so you stop guessing and give the next steps clean input.

TRY AI ON: Write short paragraphs on repeat issues and possible causes
Kind: a prompt to try today
First prompt: Here are this week's downtime totals and stoppage notes: [paste cleaned table and notes]. Draft 3 to 5 short paragraphs grouping repeat issues and listing what is observed versus what is unknown. Do not invent causes or numbers that are not in my notes.
Check before you use what it writes: numbers match your Excel totals, repeat claims match past reports, and unknown causes are not stated as facts.

BEFORE YOU CHANGE ANYTHING
Time the task once, the normal way, so there's a real number to compare.

FOR WHOEVER BUILDS OR APPROVES THIS
Step: Calculate which machines lost the most time
What starts the work: Finished weekly Excel totals by machine
What goes in: Stoppage minutes per machine and each machine's scheduled hours
What comes out: Machine totals, rankings, and percent of scheduled hours
Who checks it: You, before sending the report
What must never happen on its own: Sending the report or filling in missing root causes without your review

Made with the Task Walk by Josh Maurer (joshuadmaurer.com)
```

Copy that block into a document of your choice.

Next step: pick one two-issue rule to test on this Friday's sheets (for example, one stoppage per line and a short tie-breaker for split reason codes) and share it with the shifts.
