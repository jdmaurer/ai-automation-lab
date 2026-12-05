# DEMO-06: A handwritten work order becomes a checked spreadsheet row, and nothing is entered twice

| | |
|---|---|
| Build | [Kettle Creek paperwork intake](../cases/invoice-review-queue/): n8n (v0.6) + Groq and Gemini readers + Google Sheets |
| Recorded | 2026-12-04, about 10:25 to 10:55 PM, all seven steps |
| Raw file | On Josh's computer, outside the repo: `Videos\Demos\DEMO-06_raw_2026-12-04.mp4` |
| Status | Recorded. Edit not started. Notes for the edit below |

A demo built on sample data, modeled on a common request. Nothing here is scored; the 50-file test runs are the evidence.

## The business problem

At a small heating and plumbing company, technicians hand in handwritten work orders and suppliers send invoices as PDFs and photos. Someone in the office types every one into a spreadsheet by hand, and resends and unknown suppliers slip through. Kettle Creek Heating & Plumbing is a made-up company; all data is synthetic.

## What it proves

1. A handwritten work order, sent as a scan, becomes a spreadsheet row and its line items, without anyone typing it.
2. The same file sent twice by accident is entered once.
3. An invoice from a supplier who isn't on the approved list goes to the exceptions tab for a person, not into the books.
4. A person signs off on each row (initials and date) before anything is paid.

## Shot list (as recorded)

| # | On screen | Proof to see |
|---|---|---|
| 1 | The n8n workflow, Kettle Creek - Paperwork Intake v0.6 | What runs behind the form (3 s, no clicking) |
| 2 | The blacked-out display copy of h01 (Jane's work order, ticket 5201) | The handwriting: customer, address, work done, parts, labor, total 116.00 |
| 3 | The paperwork form: send h01-wo-5201-scan.pdf | Form submitted |
| 4 | Review sheet, documents tab, then line items tab | Row 2: Jane, 5201, total 116.00. Line items: P-trap kit, slip joint washers, Jane's labor |
| 5 | The form: send h01-wo-5201-scan.pdf again; then the sheet | Still one row for 5201 (the log says "Same file already received") |
| 6 | The form: send i13-summit-valve-SV-118.pdf; then the exceptions tab | "Unknown sender: Summit Valve Direct" |
| 7 | Documents tab, row 2 | Typed JS in approved_by and 12/4/26 in approved_on |

What happened in the run (file log): h01 review, h01 again duplicate, i13 exception. All three match the answer key and the Dec 1 full run.

## Must never appear

- Any handwritten signature, even on the sample forms (it's Josh's own handwriting). Show only the blacked-out copies in `cases/invoice-review-queue/test-data-draft/display/`.
- The Google account picture menu at the top right of the sheet (it shows a personal email address).
- n8n's Credentials page, and any API key.
- Acrobat's side panel ("Hi, Joshua") if a PDF opens there.

## Claim check

Say only what's on screen. Don't say it pays or enters anything into accounting software (it stops at the review sheet, and a person signs off); don't say it's live for a real company (it's a lab prototype on sample data); don't say it never misreads (it was tested on 50 files, and a person checks every row).

## Script (first-draft voice-over)

1. "Lots of small businesses still run on paper: handwritten work orders, invoices, forms. And someone in the office types every one into a spreadsheet. Here's one example, a plumbing company."
2. "Here's one of Jane's work orders. Customer, address, the work, the parts, the labor, the total."
3. "Instead of typing it, the office just drops the scan into a form."
4. "A few seconds later, it's a row on the review sheet, with each part and the labor on its own line."
5. "Someone sends the same file again by accident. It's caught, and nothing is entered twice."
6. "This invoice comes from a supplier the company has never approved. It doesn't get entered. It goes to the exceptions tab for a person."
7. "And nothing gets paid until a person checks the row and signs off with their initials and the date."

## Notes for the edit (2026-12-04)

- About 15 minutes of raw footage for a film of about a minute. Josh paused OBS between takes and reshot shots once the sheet was zoomed in so the numbers read. For each shot, use the last take (the zoomed one); the earlier, unreadable takes come first.
- Before step 5, the form was refreshed and the file folder found again on camera. Trim it.
- The resend in step 5 shows only as "no new row." If you want it stated on screen, add a caption: "Sent twice: entered once."

## Before recording (what was done, for a re-shoot)

1. The three n8n tables (file log, documents, line items) and the sheet's test rows were emptied, so the files were new to the system. Earlier results are saved in `cases/invoice-review-queue/evaluation/`.
2. Tabs, in shot order: the n8n workflow, the display copy of h01, the paperwork form, the review sheet.
3. The form's file window opens at `C:\Users\joshu\.n8n-files\kc-test`. Refresh the form (F5) before each new file.
4. Each file takes 10 to 30 seconds. Pause OBS while it runs.

## Evidence

[Evaluation results](../cases/invoice-review-queue/evaluation/README.md) (run 2: 50 of 50 on answer key v2), [runbook](../cases/invoice-review-queue/runbook.md), [what each block does](../cases/invoice-review-queue/n8n/paperwork-intake-v0.3-blocks.md).
