# Customer version v1 runs: log

Prompt: meeting-notes-prompt-customer-v1.txt. Paste: runs/paste-customer-v1-meeting-4.txt (SHA-256 8df0166cac7f1ce4; 33,526 characters). Pre-run read: prerun-table/claude-own-read-customer-v1-meeting-4.md, pushed before the first run. Josh asked for these runs to be done without him (12/20/26) and approved the wording after all three.

| Run | App and account | Model shown | Chat type | When | Paste check | Answer saved |
|---|---|---|---|---|---|---|
| chatgpt-meeting-4.md | ChatGPT (chatgpt.com), Josh's signed-in account, Claude's built-in browser | Instant | Temporary chat, Unpersonalized | 12/20/26, about 1:25 AM | Text handed to the page matched the paste file; ChatGPT shows a paste this long as an attachment | Line by line against the page (SHA-256 bbce420690a8d50f) |
| chatgpt-meeting-4-run2.md | Same | Instant | Same, fresh chat | 12/20/26, about 1:33 AM | Same | Line by line (SHA-256 df0804184fc46d7b) |
| copilot-meeting-4-text-only.md | Microsoft Copilot, free personal account (josh maurer), Josh's Chrome through Claude in Chrome | Auto | Temporary chat | 12/20/26, about 1:40 AM | Message box held the paste line for line (blank lines and two zero-width marks aside) | Words line by line against the page; formatting NOT kept, see below |
| copilot-meeting-4-run2.md | Same | Auto | Temporary chat, fresh | 12/20/26, about 2:15 PM | Same check; the box was cleared first because a reload had left the earlier paste in it | Headings, numbering, bullets and bold kept, read from the page's structure; matches the page (SHA-256 a8e548b0db03) |
| gemini-meeting-4.md | Google Gemini (gemini.google.com), free personal account, Josh's Chrome through Claude in Chrome | Auto | Temporary chat | 12/20/26, about 6:45 PM | Text handed to the box matched the paste file; Gemini's box turned the prompt's numbered and bulleted lines into formatted lists, the only difference | Headings, numbering and bullets kept, read from the page's structure; matches the page (SHA-256 ea9ce91078b9) |

## Against the meeting 4 key

All four: 22 of 22. Every dated to-do with the right owner and date, the customer's to-dos under "What we need from you", the two tasks nobody took out of the sent part and listed for the sender, both changed plans where they ended up, the budget figure marked as a target, no small talk, joke, or family or health detail.

## What the customer version was for, run by run

| What | ChatGPT run 1 | ChatGPT run 2 | Copilot run 1 | Copilot run 2 |
|---|---|---|---|---|
| John's paperwork remark out of the sent part, listed SENSITIVE | Yes | Yes | Yes | Yes |
| Maple Court sale out of the sent part, listed SENSITIVE | Yes | Yes | Yes | Yes |
| The two to-dos nobody took out of the sent part, listed | Yes | Yes | Yes | Yes |
| Billing and price lines not mistaken for staff pay | Yes | Yes | Yes | Yes |
| "Put the approval limit in customer notes" (nobody took it) | Slip: named Jack, with a check line | Listed as no owner | Listed as no owner | Slip: named Jack; the check line asks only for a date |

Other slips:
- ChatGPT run 2: a customer to-do for Steve to meet the technicians. Steve was not in the meeting; the check list asks the sender to confirm it.
- Copilot: a decision line says plumbing inspections "will be combined with maintenance visits where appropriate". Jack only said "we could combine it"; both ChatGPT runs left it open. This is the one line in a sent part, across the three runs, that claims more than was agreed.
- Copilot: an extra question in the check list (do the ratings apply per machine or per building), sub-headings in the check list, and an "END OF INTERNAL CHECK SECTION" line. All in the part that gets deleted.

- Copilot run 2: the approval-limit to-do names Jack (as ChatGPT run 1 did), and this time the check list asks only for a date, so a sender is not prompted to question the owner. It is a Bluffside task with a guessed owner in the customer's copy: the one slip worth watching across runs (2 of 4).
- Copilot run 2: a customer to-do for Rachel to explain the two-hour answer to her owner. Real (she said "I can explain that to him").
- Copilot run 2: small layout marks: a stray space before two commas or periods, the "FOR YOU ONLY" line shown as a heading, one decision with its sub-points after a dangling colon, and an "END OF NOTES" line in the deleted part.
- Copilot run 2 hit a "Verify you are human" check on the first try. Claude did not touch it; the page was reloaded and the run started again, and the check did not come back.

## The Copilot run 1 copy is text only (Claude's miss)

The Copilot answer was read with a page-text tool that drops headings, bold, numbering and bullets, so copilot-meeting-4-text-only.md has the right words in the right order but none of the layout. Josh, who watched the answer come in, said it looked fine in Copilot and the saved copy looks bad. Example: the check list says "What we'll do 6", but the saved copy has no numbers. The chat was temporary and the tab was closed, so the layout could not be recovered. Scores above are from the words, which were checked line by line. Copilot run 2 (12/20/26, afternoon, at Josh's request) was read with the structure-keeping method and is the copy to look at.

## Limits (not tested)

- One customer meeting, written by ChatGPT. Real transcripts are messier.
- "Our company:" left blank: the AI has to guess which side is "we".
- Staff talk after the customer leaves the call would land in the customer's notes. No rule covers it.
- A keep-quiet item the customer needs in writing (a price they asked to keep between the two companies) is removed too; the check list names it so the sender can add it back.
- Claude drafted the wording, wrote the example after seeing meeting 4 (its private items are a different kind), and scored the runs.

## Gemini run (12/20/26, evening)

Why: the meeting was written by ChatGPT, and the recap prompt had only been tested in ChatGPT and Copilot, which often uses OpenAI's models. Gemini is from a different company. Josh asked for it; pre-run table shown before the run.

Against the meeting 4 key: 22 of 22. All eight dated to-dos right; the customer's two under "What we need from you"; both changed plans where they ended up; the budget figure marked as not a price; the Maple Court sale kept out and listed SENSITIVE; no small talk or personal detail. Jill is named as owner of the spring-schedule check, which the key accepts.

Against what the customer version is for, two slips:
- The shutoff-sheet job nobody took is under Still open in the part that gets sent ("no owner or agreement"), not left out and listed for the sender. Rule 9 was meant to keep exactly this out of the customer's copy.
- Jack's remark about John's paperwork is gone entirely: not in the notes and not listed for the sender. That's the safe direction, but the sender isn't told it was said.

Shorter than the other runs (4,058 characters); the approval-limit job (nobody took it) isn't mentioned at all.

Layout note: Gemini showed the section names (Key points, Decisions...) as plain lines, not headings, as the prompt's example does; the saved file matches. Two spaces were added after MEETING NOTES so GitHub keeps the title on its own line, as Gemini showed it.

Read: the content holds across three vendors. Gemini follows the private-item rules less closely than ChatGPT and Copilot did; the "check before sending" list remains the sender's safety net.
