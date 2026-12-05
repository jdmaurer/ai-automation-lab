# Paperwork intake workflow v0.6: what each block does

The n8n workflow "Kettle Creek - Paperwork Intake v0.6" ([paperwork-intake-v0.6.json](paperwork-intake-v0.6.json), changes at the end) takes one supplier invoice or technician work order at a time, as a PDF or a photo. AI reads the needed fields, fixed rules check them, and the document waits on a Google review sheet for a person to approve. A second workflow, "Kettle Creek - Alerts," emails when something goes wrong. Nothing reaches the books. All data is synthetic, from a fictitious company, Kettle Creek Heating & Plumbing.

The design in one line: AI reads, rules check and decide, a person approves.

## Plain-English walk-through

For managers and owners. Follow along on the canvas: the block names match the screen. The detailed tables further down are for whoever builds or fixes the workflow.

### Front door

| Block on screen | What happens |
|---|---|
| Paperwork drop form | A worker drops one file into a simple online form, like putting a letter in a mailbox. It takes a PDF, JPG or PNG. |
| Prepare file | The system puts a tracking sticker on it, a number plus the time it arrived, so we can always find it later. |
| Fingerprint file | It takes the file's fingerprint. Every file has a unique one, and an exact copy has the exact same fingerprint. |
| Same file seen before, Mark: same file again | It checks the fingerprint against everything it has seen before. If it's an exact copy, it marks it "duplicate," writes that in the log, and stops. No AI, no cost, no double entry. |
| New file | If the file is new, it moves on. |
| Get file log, Count today's AI reads, Under daily limit? | Before paying the AI to read it, the system counts how many files the AI has already read today. Under the limit (200 a day), it carries on. |
| Mark: daily limit reached | Over the limit, the file isn't read. It's marked "held," goes to the exceptions tab, and no money is spent. Sent again the next day, it's read normally. |
| Restore file | The file moves on to be read. |

Why it's first: it's the cheapest check there is. It stops repeat files before we pay AI to read them, and before they can be entered twice. The daily limit is a spending cap: if something goes wrong, like a flood of files or a loop, the bill stops at a number the owner chose.

### Reading

| Block on screen | What happens |
|---|---|
| Route by file type, Mark: unsupported type | First fork. The system checks what kind of file it is. A PDF goes down the PDF path. A photo goes straight to the Gemini reader (skip to the Gemini row below). Anything else gets marked "can't take this file type" in the log. |
| Read PDF text, Mark: file won't open | If a PDF won't open, it gets marked "damaged file" in the log. Every file still gets a status. |
| PDF has text? | Second fork. The system asks: does this PDF have typed text inside it? Yes means it's a printed PDF, and it goes to Groq (next row). No means it's a phone scan, really just a picture saved as a PDF, and it goes to Gemini (the row after). |
| Build text request, Read text (Groq) | Yes path: the system pulls out the typed text and sends it to one AI reader, Groq. That reader only sees text, not pictures, so it answers "unknown" for the signature. |
| Restore file for scan, Build Gemini request, Read scan or photo (Gemini) | No path, plus all photos: a phone scan or a photo is just a picture. It goes to the second AI reader, Gemini, which looks at the whole page. |
| Build text request, Build Gemini request | Both readers get the same list of questions: what kind of document it is, who sent it, the number, the date, the totals, whether it's signed, any notes like "no charge," and every line. They also get the company's shorthand list, so they know "N/C" means no charge. |
| Mark: reading failed | If a reader fails three times, the file gets marked "AI reading failed" and goes to a person. |

Why: each kind of file gets the reader that can see it, and nothing disappears.

### Rules

| Block on screen | What happens |
|---|---|
| Parse reading | Groq and Gemini write their answers in different layouts. This step rewrites both into the same layout, so the checks that come next can read either one. |
| Check fields | The AI's answers get cleaned up: one date format, one set of flag words, and sender names matched to the approved supplier list. Then plain rules check the AI's work, with no AI involved. Are the required fields there? Is the sender known? Do the lines add up? Does the total add up? Are there more than 12 hours on one visit? Is it a kind of document we enter? |
| Passed checks? | If anything fails, the file goes to the exception list, with every reason written down for a person. |
| Find same sender and number, Decide new, resend or revision | If it passes, the system checks whether we've seen this document before, by the same sender and number. New: it goes to the review sheet. Same facts: it's a duplicate and isn't added again. Changed facts: it's a revision, both versions are kept, and the change is flagged. |
| Decide new, resend or revision | Receipts, and notes like "warranty" or "bill landlord," get flagged with a reason, because a person decides the billing. |
| Add to review sheet? | Fork. Duplicates skip the writing and go straight to the log. New documents and revisions go to the review sheet. |
| Write document, Add document to review sheet | Saves the document, then adds one row at the bottom of the review sheet's documents tab: who sent it, the number, the date, the totals, and any flags. Two columns are left blank for the person who checks it: approved_by and approved_on. |
| Split line items | An invoice or work order lists several things, like each part and each block of labor. This step takes that list apart so each item gets its own row. |
| Write line items, Add lines to review sheet | Saves those lines and adds them to the review sheet's line items tab, each linked back to its document. |
| Mark: added | Notes "review" or "revision" so the log shows what happened. |
| Write file log | Every file, whatever happened to it, ends here with one line in the log: its status and the reason. Nothing disappears. |
| Needs a person?, Add to exceptions tab | If the file's status is "exception," it also gets a row on the review sheet's exceptions tab, with the reason, so the person who works the sheet sees it. Two columns are left blank for them: handled_by and handled_on. |

Why: AI reads the paper and plain rules check its work, but the workflow never enters anything into the accounting software. It stops at a review sheet, and a person checks each row before anything is paid or billed. The sheet only ever gets new rows at the bottom, so a person's approvals are never overwritten. Dates on the sheet read like 12/4/26.

### Alerts (a second workflow)

| Block on screen | What happens |
|---|---|
| Paperwork workflow crashed, Write crash alert, Email crash alert | If the paperwork workflow ever stops partway, n8n starts this one right away. It emails the alerts inbox: which run, where it stopped, and the error. |
| Weekdays at 5 PM, Get file log, Check today, Email daily alert | Every weekday at 5 PM it reads the day's log. It emails only if something's wrong: no files came in at all, the AI service failed, or files were held by the daily limit. A normal day sends nothing. |

Why: nobody watches the log. Most problems don't crash anything; they're logged quietly. The daily check catches those, and the crash alarm catches the rest.

Every file ends with one of four statuses:

| Status | Meaning | Where it goes |
|---|---|---|
| review | New document, all checks passed | Review sheet, documents tab, waiting for a person to approve |
| revision | Same sender and number as an earlier document, but the content changed | Review sheet, documents tab; both versions kept and the change flagged |
| duplicate | Already received | File log only; no new row |
| exception | Something needs a person: a check failed, the AI couldn't read it, the file won't open, or the daily limit held it | File log with the reason, and a row on the review sheet's exceptions tab |

Behind the sheet, the workflow also keeps three n8n tables (the sheet is what people use; the tables are what the checks use):
- kc file log: one row for every file received, with its status and reason. No file disappears without a trace.
- kc documents: one row per document that lands in review or revision.
- kc line items: one row per part or labor line, linked to its document.

## The path at a glance

1. A file arrives through the form and gets a fingerprint.
2. If that exact file was seen before, it's logged as a duplicate and stops. No AI is used. If the AI has already read 200 files today, the file is held for a person instead.
3. Otherwise it goes to one of two AI readers: Groq for printed PDFs, Gemini for phone scans and photos.
4. Fixed rules check what the AI read. Any problem means exception.
5. A second check compares the facts with earlier documents: new, resend or revision.
6. The document and its lines are added to the review sheet, every path ends in the file log, and every exception also lands on the sheet's exceptions tab.

The tables below follow the canvas from left to right. "n8n block" is the name to search for when adding the block in n8n.

## 1. Front door

| Block | n8n block | What it does |
|---|---|---|
| Paperwork drop form | Form Trigger (On form submission) | Takes one file per submission: PDF, JPG or PNG. The form answers only when the workflow finishes |
| Prepare file | Code | Names the file "data", stamps a tracking ID (kc- plus the run number) and the time received, and holds the client settings in one place: the two AI model names and the glossary of how each flag is written on this client's paper (for example, N/C means no charge) |
| Fingerprint file | Crypto | Makes a SHA-256 fingerprint of the file's bytes. An identical file always gets an identical fingerprint |
| Same file seen before | Data table (row exists) | Looks the fingerprint up in the file log. Found means this exact file came in before |
| Mark: same file again | Edit Fields (Set) | Sets status duplicate, reason "Same file already received", and sends it to the file log. No AI is used |
| New file | Data table (row does not exist) | The other side of the same check: the fingerprint isn't in the log, so the file carries on |
| Get file log | Data table (get) | Reads the whole file log, to count today's AI reads |
| Count today's AI reads | Code | Counts today's log rows (client's time zone, set in Prepare file) that went to an AI reader. Exact resends, wrong file types, files that won't open and held files don't count |
| Under daily limit? | If | Under the daily limit (200, set in Prepare file) carries on; at or over it goes to Mark: daily limit reached |
| Mark: daily limit reached | Edit Fields (Set) | Status exception, reason "Daily reading limit reached; no AI used, a person decides". Logs the fingerprint as "held-" plus the fingerprint, so the same file sent again is read, not treated as a resend |
| Restore file | Code | Fixes an n8n quirk: the table lookup drops the attached file, so this puts it back from Prepare file |

## 2. Reading

| Block | n8n block | What it does |
|---|---|---|
| Route by file type | Switch | PDF one way, JPG or PNG photo straight to Gemini, anything else to Mark: unsupported type |
| Mark: unsupported type | Edit Fields (Set) | Status exception, reason "Unsupported file type: only PDF, JPG and PNG" |
| Read PDF text | Extract From File | Pulls the text layer out of a PDF. If the file won't open, it takes the error path |
| Mark: file won't open | Edit Fields (Set) | Status exception, reason "Unreadable file: it would not open". A damaged file still gets a status |
| PDF has text? | If | More than 30 characters of text means a printed PDF, which goes to the text reader. Less means a phone scan (a picture inside a PDF), which goes to Gemini |
| Build text request | Code | Wraps the PDF's text in the shared prompt and the glossary for Groq. Because it only gets text, it is told to answer signed = "unknown" |
| Read text (Groq) | HTTP Request | Groq gpt-oss-120b reads the text and answers in JSON |
| Restore file for scan | Code | Puts the file back again (Extract From File also drops it) |
| Build Gemini request | Code | Wraps the whole scan PDF or photo in the shared prompt and the glossary for Gemini |
| Read scan or photo (Gemini) | HTTP Request | Gemini 3.5 Flash-Lite reads the page and answers in JSON |
| Mark: reading failed | Code | If a reader still fails after 3 tries (rate limit, bad key, timeout or service down): status exception, reason "AI reading failed" plus the error |

The shared prompt asks every reader for the same fields: document type (invoice, credit memo, statement, packing slip, receipt, work order or other), sender, number, date, job number, customer, technician, subtotal, tax, total, signed (yes if anything is written on the form's signature line, no if it is blank), flags (no charge, warranty, callback, bill landlord, paid cash), any problem (more than one document, continued on the back, back of a form, unreadable), and the lines. The glossary from Prepare file is added to it.

## 3. Rules (no AI)

| Block | n8n block | What it does |
|---|---|---|
| Parse reading | Code | Turns Groq's and Gemini's different answer formats into the same fields. An answer that isn't readable JSON becomes a problem, not a crash |
| Check fields | Code | Cleans formats first (dates to YYYY-MM-DD, flag words to the fixed list, sender names matched to the approved list). Then checks for a reading problem, a document type that isn't entered (statement, packing slip, other; receipts are entered), a missing required field, an unknown sender, line math, total math, and more than 12 labor hours on one visit. Also builds the document key (sender + number) and a content fingerprint of the facts |
| Passed checks? | If | Any problem means status exception, straight to the file log with every reason listed. No problems means it carries on |
| Find same sender and number | Data table (get) | Looks the document key up in kc documents |
| Decide new, resend or revision | Code | No match: review. A match with the same content fingerprint: duplicate. A match with different content: revision, all versions kept. Receipts get the reason "Receipt: already paid; a person decides reimbursement or card match". Any flags are added to the reason, because a person decides billing |
| Add to review sheet? | If | Duplicates skip writing and go to the file log. Everything else carries on |
| Write document | Data table (insert) | One row in kc documents |
| Add document to review sheet | Google Sheets (Append Row) | One row at the bottom of the documents tab. Dates written as 12/4/26. approved_by and approved_on are left blank for a person. Never updates an existing row |
| Split line items | Code | Turns the document's lines into one item per part or labor line, linked by file fingerprint and document key |
| Write line items | Data table (insert) | One row per line in kc line items |
| Add lines to review sheet | Google Sheets (Append Row) | One row per line on the line items tab |
| Mark: added | Edit Fields (Set) | Carries the final status and reason (review or revision) to the log |
| Write file log | Data table (insert) | Every path ends here: one row per file with its status and reason |
| Needs a person? | If | Status exception carries on; anything else stops here |
| Add to exceptions tab | Google Sheets (Append Row) | One row on the exceptions tab: date, file, reason, type, sender, number, tracking ID. handled_by and handled_on are left blank for a person |

## 4. Alerts (workflow "Kettle Creek - Alerts")

| Block | n8n block | What it does |
|---|---|---|
| Paperwork workflow crashed | Error Trigger | Starts when Paperwork Intake crashes. Paperwork Intake names this workflow as its Error Workflow (in its settings). Fires only for published runs |
| Write crash alert | Code | Writes the email: which run, where it stopped, the error, and a link to the run |
| Email crash alert | Send Email (SMTP) | Sends it from and to the alerts Gmail |
| Weekdays at 5 PM | Schedule Trigger | Monday to Friday at 5 PM Central |
| Get file log | Data table (get) | Reads the file log |
| Check today | Code | Today's rows only. Emails if there were no files, any "AI reading failed," or any held files; otherwise sends nothing |
| Email daily alert | Send Email (SMTP) | Sends the daily email |

## Two duplicate checks

- The byte check (Same file seen before) runs first, before any AI. It catches an exact resend of the same file, even if the first copy failed to read.
- The facts check (Decide new, resend or revision) runs last. It compares the content fingerprint: document type, sender, number, date, total, flags and line amounts. Wording and spelling don't count. The same paper sent as a scan and then as a photo is a different file, so only this check can catch it, and only if the AI reads both copies the same way.

## Settings

- Readers: temperature 0. Groq answers in JSON mode with low reasoning effort, and Gemini answers as JSON.
- Each reader makes up to 3 tries, 5 seconds apart, with a 120-second timeout, then goes to Mark: reading failed.
- Keys live in n8n's credential store, not in the workflow file: Groq, Google Gemini, Gmail SMTP - alerts (an app password), and Google Sheets - Kettle Creek Lab. On the free tiers, use synthetic data only; the runbook says what a real client needs.
- Client settings in Prepare file: the two model names, the flag glossary, the daily AI-read limit (200), and the time zone.
- The tracking ID (kc- plus the run number) is in every log row, so a file can be traced to its run.

## Known limitation

The printed-PDF path reads only the text layer. Anything drawn on the page, such as a signature on a digitally signed PDF, is invisible to it. Paper forms arrive as scans or photos and go to readers that see the whole page, so this matters only if a client sends digitally signed PDFs. Found November 30, 2026; see [run1-predictions.md](../evaluation/run1-predictions.md).

## Changes from v0.2 (November 30, 2026, after the run 1 walk-through)

- Flag glossary added as client settings, so "N/C" is read as no charge (missed in run 1 on W06 and W19).
- New document type "receipt": already paid, captured and flagged for a person, not treated as a bill owed.
- Signed now means anything written on the signature line; the text reader answers "unknown" because it can't see the page.
- Photos are read by Gemini instead of Groq vision, which misread one sheet as two in run 1. "Build photo request" and "Read photo (Groq vision)" were removed; the Gemini blocks were renamed.
- Result: run 2 passed 50 of 50 on answer key v2 (see [evaluation/README.md](../evaluation/README.md)).

## Changes from v0.3 (December 4, 2026)

- v0.4: daily limit on AI reads (a spending cap inside the workflow). Held files are logged as "held-" plus the fingerprint, so a resend is read. A "Not Equals" filter was tried first; the n8n editor drops that setting when it runs, so it was replaced.
- Alerts workflow added: crash alarm and a weekday 5 PM check.
- v0.5: new documents and lines are appended to a Google review sheet, with approval columns for a person. Sheet dates read like 12/4/26.
- v0.6: every exception also gets a row on the sheet's exceptions tab, so the person who works the sheet sees it.
