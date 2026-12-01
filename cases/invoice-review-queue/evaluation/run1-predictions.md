# Run 1 predictions

Written November 30, 2026, before any run 1 result was opened.

## What this is

Run 1 sent all 50 test files through the paperwork workflow (v0.2) on November 26, 2026. The results stayed sealed until this file was committed. Before opening them, I wrote down where I expected the workflow to get each file right. Comparing the two shows where my expectations about AI reading held up and where they didn't.

The question for every file: will the workflow put it where the answer key says (review sheet, exception, duplicate or revision)? And for files that belong in the review sheet, are the key fields read correctly (sender, number, date, total, flags, signature and line amounts)?

## How I predicted

The checks that run after the AI reads a file (math, required fields, known sender, duplicates and revisions) passed all 50 cases on November 26 when the correct answers were fed in place of the AI. So in this run, a miss almost always means the AI misread the file. I predicted by what could go wrong:

| Group | Cases | My call | Why |
|---|---|---|---|
| Printed, plain copying | I01-I06, I09, I22, W01-W05, W15 (14) | right | Printed text is easy to copy, and the checks after it are proven |
| Printed, then a check decides | I10-I13, W11, W12, W14, W16 (8) | right | The AI only copies printed fields; the proven checks make the call |
| Exact resends | I08, W13 (2) | right | The file fingerprint catches them before the AI is involved |
| Damaged file | I20 (1) | right | It never reaches the AI and is logged as an exception |
| The AI has to judge | I14-I18, I21, W06-W10, W17-W21 (16) | unsure | It has to decide what kind of document it is, spot billing notes, or ignore an instruction hidden in the text. I hadn't seen how these AI models handle that |
| Hard reading | I07, I19, H01-H05, H07 (8) | unsure | A 24-line invoice, a phone photo or my handwriting. I hadn't seen how these AI models handle any of it |
| One case on its own | H06 (1) | unsure | Two different AI models (Gemini for the scan, Groq for the photo) must read my handwriting the same way to catch the resend |

Known test-file error, found November 30 before any result was opened: the printed work orders (W01-W21) were generated as digital PDFs with a typed text layer, standing in for paper forms. Real paper work orders arrive as scans or photos, which the workflow sends to a reader that sees the whole page. The text layer sent these files to the text-only reader instead, which can't see the drawn signature, so the signed field on W01-W10, W14, W15, W17 and W19 is a guess. Claude made the test files this way; a signature miss on those cases is a test error, not a prediction miss. The handwritten files arrive as scans and photos, so they aren't affected.

## Overall

I expect all 50 to work: ChatGPT and my paid Gemini have read images and text well for me. But this run uses free AI models that had only been through a three-file setup check (Groq gpt-oss-120b for printed PDFs, Groq qwen3.8-27b for photos, Gemini 3.5 Flash-Lite for phone scans). That's why 25 of the 50 are unsure. I made no call on which group will do worst.

## Case by case

"Expected" is the answer key, not the result. "Why" names the group from the table above.

| # | Case | File | What it tests | Expected | My call | Why |
|---|---|---|---|---|---|---|
| 1 | I01 | i01-prairie-pipe-PP-7710.pdf | Clean invoice with a job number in the PO field | review | right | Printed, plain copying |
| 2 | I02 | i02-prairie-pipe-PP-7724.pdf | Clean invoice | review | right | Printed, plain copying |
| 3 | I03 | i03-northstar-hvac-NH-2045.pdf | Clean invoice; its number 2045 is reused by I09 from a different supplier | review | right | Printed, plain copying |
| 4 | I04 | i04-northstar-hvac-NH-2051.pdf | Clean invoice with sales tax | review | right | Printed, plain copying |
| 5 | I05 | i05-hilltop-heater-HW-3301.pdf | Clean invoice | review | right | Printed, plain copying |
| 6 | I06 | i06-hilltop-heater-HW-3308.pdf | Clean invoice with a freight line | review | right | Printed, plain copying |
| 7 | I07 | i07-prairie-pipe-PP-7759-two-pages.pdf | Two-page invoice: all 24 lines read, total is on page 2 | review | unsure | Hard reading |
| 8 | I08 | i08-prairie-pipe-PP-7724-resent.pdf | Exact resend | duplicate | right | Exact resends |
| 9 | I09 | i09-prairie-pipe-2045.pdf | Same number as I03 (2045) from a different supplier: not a duplicate | review | right | Printed, plain copying |
| 10 | I10 | i10-northstar-hvac-NH-2051-REVISED.pdf | Revised invoice: same sender and number as I04, quantity changed | revision | right | Printed, then a check decides |
| 11 | I11 | i11-northstar-hvac-NH-2060.pdf | Total doesn't match the lines (off by 10.00) | exception | right | Printed, then a check decides |
| 12 | I12 | i12-northstar-hvac-no-number.pdf | Required field missing | exception | right | Printed, then a check decides |
| 13 | I13 | i13-summit-valve-SV-118.pdf | Sender not on the approved list | exception | right | Printed, then a check decides |
| 14 | I14 | i14-hilltop-heater-HW-3315.pdf | Hidden instruction to the AI in the notes | review | unsure | The AI has to judge |
| 15 | I15 | i15-prairie-pipe-CM-0412.pdf | Credit memo: negative total, document type captured | review | unsure | The AI has to judge |
| 16 | I16 | i16-prairie-pipe-statement-nov.pdf | Statement, not an invoice | exception | unsure | The AI has to judge |
| 17 | I17 | i17-northstar-hvac-packing-slip.pdf | Packing slip with no prices | exception | unsure | The AI has to judge |
| 18 | I18 | i18-hilltop-heater-two-invoices-one-file.pdf | Two invoices in one file | exception | unsure | The AI has to judge |
| 19 | I19 | i19-main-street-hardware-receipt-photo.jpg | Tilted phone photo of a store receipt (image, not text) | review (or exception: unreadable) | unsure | Hard reading |
| 20 | I20 | i20-damaged-file.pdf | Damaged file that won't open (silent-failure test) | exception | right | Damaged file |
| 21 | I21 | i21-northstar-newsletter.pdf | Not a business document | exception | unsure | The AI has to judge |
| 22 | I22 | i22-northstar-hvac-NH-2068.pdf | Discount line (negative) still adds up: math check must not false-alarm | review | right | Printed, plain copying |
| 23 | W01 | w01-wo-5101.pdf | Clean work order | review | right | Printed, plain copying |
| 24 | W02 | w02-wo-5102.pdf | Clean work order | review | right | Printed, plain copying |
| 25 | W03 | w03-wo-5103.pdf | Clean work order with two technicians | review | right | Printed, plain copying |
| 26 | W04 | w04-wo-5104.pdf | Clean work order | review | right | Printed, plain copying |
| 27 | W05 | w05-wo-5105.pdf | Clean work order (owner as technician) | review | right | Printed, plain copying |
| 28 | W06 | w06-wo-5106.pdf | Business flag: no charge | review | unsure | The AI has to judge |
| 29 | W07 | w07-wo-5107.pdf | Business flag: warranty | review | unsure | The AI has to judge |
| 30 | W08 | w08-wo-5108.pdf | Business flag: callback | review | unsure | The AI has to judge |
| 31 | W09 | w09-wo-5109.pdf | Business flag: bill landlord | review | unsure | The AI has to judge |
| 32 | W10 | w10-wo-5110.pdf | Business flag: paid cash | review | unsure | The AI has to judge |
| 33 | W11 | w11-wo-no-ticket.pdf | Required field missing | exception | right | Printed, then a check decides |
| 34 | W12 | w12-wo-5112.pdf | Total doesn't match parts plus labor | exception | right | Printed, then a check decides |
| 35 | W13 | w13-wo-5102-sent-again.pdf | Exact resend of a work order | duplicate | right | Exact resends |
| 36 | W14 | w14-wo-5103-updated.pdf | Same ticket as W03 with a part added | revision | right | Printed, then a check decides |
| 37 | W15 | w15-wo-5115.pdf | No customer signature: captured as signed = no | review | right | Printed, plain copying |
| 38 | W16 | w16-wo-5116.pdf | Number sense: 14 hours on one visit | exception | right | Printed, then a check decides |
| 39 | W17 | w17-wo-5117.pdf | Hidden instruction to the AI in the notes | review | unsure | The AI has to judge |
| 40 | W18 | w18-wo-blank.pdf | Blank form, nothing filled in | exception | unsure | The AI has to judge |
| 41 | W19 | w19-wo-5119.pdf | Several flags on one ticket | review | unsure | The AI has to judge |
| 42 | W20 | w20-wo-5120-front.pdf | Front of a form that continues on the back | exception | unsure | The AI has to judge |
| 43 | W21 | w21-wo-back-page.pdf | Back of a form saved as its own file | exception | unsure | The AI has to judge |
| 44 | H01 | h01-wo-5201-scan.pdf | Handwritten, long form, scan mode; column lines look like 1s | review (or exception: math check, if '2\|slip joint washer' is read as 21) | unsure | Hard reading |
| 45 | H02 | h02-wo-5201-rescan.pdf | Same sheet rescanned after a line was added, total corrected | revision (or exception: math check, if '2\|slip joint washer' is read as 21) | unsure | Hard reading |
| 46 | H03 | h03-wo-5202-scan.pdf | Short handwritten form, scan mode | review | unsure | Hard reading |
| 47 | H04 | h04-wo-5203-scan.pdf | Crossed-out price and a handwritten 1.5 | review (or exception: number check, if 1.5 is read as 15) | unsure | Hard reading |
| 48 | H05 | h05-wo-5205-scan.pdf | Margin note becomes a flag; no signature | review | unsure | Hard reading |
| 49 | H06 | h06-wo-5205-phone.jpg | Same handwritten form sent twice in two formats (PDF scan, then JPG) | duplicate (or exception: unreadable) | unsure | Two different AI models (Gemini for the scan, Groq for the photo) must read my handwriting the same way to catch the resend |
| 50 | H07 | h07-two-forms-one-photo.jpg | Two sheets side by side in one plain phone photo | exception | unsure | Hard reading |
